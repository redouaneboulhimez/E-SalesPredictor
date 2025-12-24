"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional, List, Dict, Any
from datetime import datetime

# ==================== User Schemas ====================

class UserBase(BaseModel):
    email: EmailStr
    username: str
    role: Optional[str] = "user"

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== Authentication Schemas ====================

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# ==================== Sales Data Schemas ====================

class SalesDataBase(BaseModel):
    date: datetime
    product_id: str
    product_name: str
    category: str
    quantity: int
    price: float

class SalesDataCreate(SalesDataBase):
    pass

class SalesDataResponse(SalesDataBase):
    id: int
    revenue: float
    user_id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# ==================== Prediction Schemas ====================

class PredictionRequest(BaseModel):
    model_type: str  # linear, random_forest, xgboost, arima
    forecast_days: int
    
    model_config = ConfigDict(protected_namespaces=())

class PredictionResponse(BaseModel):
    id: int
    model_type: str
    forecast_days: int
    predictions: List[Dict[str, Any]]
    metrics: Optional[Dict[str, Any]] = None
    created_at: datetime
    
    model_config = ConfigDict(protected_namespaces=(), from_attributes=True)

