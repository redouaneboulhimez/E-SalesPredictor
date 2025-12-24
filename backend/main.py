"""
E-Sales Predictor - Backend API
FastAPI application for sales prediction platform
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
import os
from dotenv import load_dotenv

from database import SessionLocal, engine, Base
from models import User, SalesData, Prediction
from schemas import (
    UserCreate, UserResponse, Token, SalesDataCreate, 
    SalesDataResponse, PredictionRequest, PredictionResponse
)
from auth import get_current_user, create_access_token, verify_password, get_password_hash
from ml_service import MLService

load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Sales Predictor API",
    description="API for sales prediction and analysis",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Initialize ML Service
ml_service = MLService()

# ==================== Authentication ====================

@app.post("/api/auth/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    # Check if user exists
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password,
        role=user.role or "user"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/api/auth/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login and get access token"""
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information"""
    return current_user

# ==================== Sales Data Management ====================

@app.post("/api/sales", response_model=SalesDataResponse, status_code=status.HTTP_201_CREATED)
async def create_sales_data(
    sales_data: SalesDataCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create new sales data entry"""
    db_sales = SalesData(
        date=sales_data.date,
        product_id=sales_data.product_id,
        product_name=sales_data.product_name,
        category=sales_data.category,
        quantity=sales_data.quantity,
        price=sales_data.price,
        revenue=sales_data.quantity * sales_data.price,
        user_id=current_user.id
    )
    db.add(db_sales)
    db.commit()
    db.refresh(db_sales)
    return db_sales

@app.get("/api/sales", response_model=List[SalesDataResponse])
async def get_sales_data(
    skip: int = 0,
    limit: int = 100,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get sales data with filters"""
    query = db.query(SalesData).filter(SalesData.user_id == current_user.id)
    
    if start_date:
        query = query.filter(SalesData.date >= datetime.fromisoformat(start_date))
    if end_date:
        query = query.filter(SalesData.date <= datetime.fromisoformat(end_date))
    if category:
        query = query.filter(SalesData.category == category)
    
    sales = query.offset(skip).limit(limit).all()
    return sales

@app.get("/api/sales/statistics")
async def get_sales_statistics(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get sales statistics"""
    query = db.query(SalesData).filter(SalesData.user_id == current_user.id)
    
    if start_date:
        query = query.filter(SalesData.date >= datetime.fromisoformat(start_date))
    if end_date:
        query = query.filter(SalesData.date <= datetime.fromisoformat(end_date))
    
    sales = query.all()
    
    if not sales:
        return {
            "total_revenue": 0,
            "total_quantity": 0,
            "average_price": 0,
            "total_transactions": 0
        }
    
    total_revenue = sum(s.revenue for s in sales)
    total_quantity = sum(s.quantity for s in sales)
    average_price = total_revenue / total_quantity if total_quantity > 0 else 0
    
    return {
        "total_revenue": total_revenue,
        "total_quantity": total_quantity,
        "average_price": average_price,
        "total_transactions": len(sales)
    }

# ==================== Predictions ====================

@app.post("/api/predictions", response_model=PredictionResponse)
async def create_prediction(
    prediction_request: PredictionRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate sales prediction"""
    # Get historical data
    sales_data = db.query(SalesData).filter(
        SalesData.user_id == current_user.id
    ).order_by(SalesData.date).all()
    
    if len(sales_data) < 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient data for prediction. Need at least 10 data points."
        )
    
    # Prepare data for ML
    import pandas as pd
    df = pd.DataFrame([{
        'date': s.date,
        'quantity': s.quantity,
        'price': s.price,
        'revenue': s.revenue
    } for s in sales_data])
    
    # Generate prediction
    prediction_result = ml_service.predict(
        df,
        model_type=prediction_request.model_type,
        forecast_days=prediction_request.forecast_days
    )
    
    # Save prediction to database
    db_prediction = Prediction(
        user_id=current_user.id,
        model_type=prediction_request.model_type,
        forecast_days=prediction_request.forecast_days,
        predictions=prediction_result['predictions'],
        metrics=prediction_result.get('metrics', {}),
        created_at=datetime.now()
    )
    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    
    return {
        "id": db_prediction.id,
        "model_type": db_prediction.model_type,
        "forecast_days": db_prediction.forecast_days,
        "predictions": db_prediction.predictions,
        "metrics": db_prediction.metrics,
        "created_at": db_prediction.created_at
    }

@app.get("/api/predictions", response_model=List[PredictionResponse])
async def get_predictions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all predictions for current user"""
    predictions = db.query(Prediction).filter(
        Prediction.user_id == current_user.id
    ).order_by(Prediction.created_at.desc()).all()
    return predictions

@app.get("/api/models/compare")
async def compare_models(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Compare performance of different ML models"""
    sales_data = db.query(SalesData).filter(
        SalesData.user_id == current_user.id
    ).order_by(SalesData.date).all()
    
    if len(sales_data) < 10:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Insufficient data for comparison"
        )
    
    import pandas as pd
    df = pd.DataFrame([{
        'date': s.date,
        'quantity': s.quantity,
        'price': s.price,
        'revenue': s.revenue
    } for s in sales_data])
    
    comparison = ml_service.compare_models(df)
    return comparison

# ==================== Health Check ====================

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "E-Sales Predictor API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

