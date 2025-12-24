# Diagrammes - E-Sales Predictor

Ce document contient tous les diagrammes du projet E-Sales Predictor.

---

## 1. Diagramme d'Architecture Globale

```
┌─────────────────────────────────────────────────────────────┐
│                      E-Sales Predictor                       │
│                                                              │
│  ┌─────────────────┐         ┌─────────────────┐           │
│  │    Frontend     │         │     Backend      │           │
│  │                 │         │                 │           │
│  │  React + MUI    │◄───────►│  FastAPI        │           │
│  │  Chart.js       │  REST   │  SQLAlchemy     │           │
│  │  Axios          │  API    │  JWT Auth       │           │
│  └─────────────────┘         └────────┬────────┘           │
│                                       │                     │
│                              ┌────────┴────────┐           │
│                              │                 │           │
│                              │  ML Engine      │           │
│                              │                 │           │
│                              │  Scikit-learn   │           │
│                              │  XGBoost        │           │
│                              │  ARIMA          │           │
│                              └────────┬────────┘           │
│                                       │                     │
│                              ┌────────┴────────┐           │
│                              │   Database      │           │
│                              │                 │           │
│                              │  SQLite/Postgres│           │
│                              └─────────────────┘           │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Diagramme de Séquence - Authentification

```
User          Frontend          Backend          Database
 │                │                 │                 │
 │───Login───────►│                 │                 │
 │                │───POST /token──►│                 │
 │                │                 │───Query User───►│
 │                │                 │◄───User────────│
 │                │                 │───Verify PWD    │
 │                │                 │───Generate JWT  │
 │                │◄───JWT Token────│                 │
 │◄───Token───────│                 │                 │
 │                │                 │                 │
 │───Request─────►│                 │                 │
 │                │───GET /api/...─►│                 │
 │                │  (Bearer Token) │───Verify JWT    │
 │                │                 │───Query Data───►│
 │                │                 │◄───Data────────│
 │                │◄───Response─────│                 │
 │◄───Data────────│                 │                 │
```

---

## 3. Diagramme de Séquence - Prédiction

```
User          Frontend          Backend          ML Engine      Database
 │                │                 │                 │              │
 │───Predict─────►│                 │                 │              │
 │                │───POST /predict►│                 │              │
 │                │                 │───Get Sales─────►│              │
 │                │                 │◄───Sales Data────│              │
 │                │                 │───Train Model───►│              │
 │                │                 │                 │───Process───►│
 │                │                 │                 │◄───Model─────│
 │                │                 │◄───Predictions──│              │
 │                │                 │───Save Predict──►│              │
 │                │                 │◄───Saved────────│              │
 │                │◄───Response─────│                 │              │
 │◄───Results─────│                 │                 │              │
```

---

## 4. Diagramme de Classes (Backend)

```
┌─────────────────┐
│      User       │
├─────────────────┤
│ +id: int        │
│ +email: str     │
│ +username: str  │
│ +password: str  │
│ +role: str      │
└────────┬────────┘
         │ 1
         │
         │ N
┌────────┴────────┐      ┌──────────────┐
│   SalesData     │      │  Prediction  │
├─────────────────┤      ├──────────────┤
│ +id: int        │      │ +id: int     │
│ +date: datetime │      │ +user_id: FK │
│ +product_id: str│      │ +model_type  │
│ +product_name   │      │ +forecast_days│
│ +category: str  │      │ +predictions │
│ +quantity: int  │      │ +metrics     │
│ +price: float   │      └──────────────┘
│ +revenue: float │
│ +user_id: FK    │
└─────────────────┘
```

---

## 5. Diagramme de Flux de Données - Pipeline ML

```
┌──────────────┐
│  Raw Data    │
│  (CSV/Excel) │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   Import     │
│   & Parse    │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   Clean      │
│   & Validate │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   Feature    │
│ Engineering  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   Train      │
│   Models     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Evaluate    │
│  (RMSE/MAE)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Predict     │
│  Future      │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Visualize    │
│  Results     │
└──────────────┘
```

---

## 6. Diagramme de Cas d'Utilisation

```
                    E-Sales Predictor
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
    ┌───▼───┐         ┌───▼───┐         ┌───▼───┐
    │ Admin │         │ User  │         │Guest  │
    └───┬───┘         └───┬───┘         └───┬───┘
        │                 │                  │
        │                 │                  │
    ┌───┴─────────────────┴──────────────────┴───┐
    │                                              │
    │  ┌──────────────────────────────────────┐  │
    │  │  Authentification                    │  │
    │  │  - Register                          │  │
    │  │  - Login                             │  │
    │  │  - Logout                            │  │
    │  └──────────────────────────────────────┘  │
    │                                              │
    │  ┌──────────────────────────────────────┐  │
    │  │  Gestion des données                 │  │
    │  │  - Import CSV                        │  │
    │  │  - View Sales                        │  │
    │  │  - Filter Sales                     │  │
    │  └──────────────────────────────────────┘  │
    │                                              │
    │  ┌──────────────────────────────────────┐  │
    │  │  Analyse                             │  │
    │  │  - View Statistics                   │  │
    │  │  - View Analytics                    │  │
    │  │  - View Dashboard                    │  │
    │  └──────────────────────────────────────┘  │
    │                                              │
    │  ┌──────────────────────────────────────┐  │
    │  │  Prédiction                          │  │
    │  │  - Generate Prediction               │  │
    │  │  - Compare Models                    │  │
    │  │  - View Predictions                  │  │
    │  └──────────────────────────────────────┘  │
    │                                              │
    └──────────────────────────────────────────────┘
```

---

## 7. Diagramme de Déploiement

```
┌─────────────────────────────────────────┐
│         Machine Développement           │
│                                         │
│  ┌──────────────┐   ┌──────────────┐  │
│  │   Frontend   │   │    Backend   │  │
│  │              │   │              │  │
│  │  React Dev   │   │  FastAPI     │  │
│  │  Port 3000   │   │  Port 8000   │  │
│  └──────┬───────┘   └──────┬───────┘  │
│         │                  │           │
│         └──────────┬───────┘           │
│                    │                   │
│              ┌─────▼─────┐            │
│              │  SQLite   │            │
│              │  (Local)  │            │
│              └───────────┘            │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│         Machine Production              │
│                                         │
│  ┌──────────────┐   ┌──────────────┐  │
│  │   Nginx      │   │   Gunicorn    │  │
│  │              │   │              │  │
│  │  Static      │   │  FastAPI     │  │
│  │  Files       │   │  Workers     │  │
│  └──────┬───────┘   └──────┬───────┘  │
│         │                  │           │
│         └──────────┬───────┘           │
│                    │                   │
│              ┌─────▼─────┐            │
│              │ PostgreSQL│            │
│              │  (Remote) │            │
│              └───────────┘            │
└─────────────────────────────────────────┘
```

---

## 8. Diagramme d'État - Authentification

```
     [Start]
        │
        ▼
   ┌─────────┐
   │  Guest  │
   └────┬────┘
        │
        │ Register/Login
        ▼
   ┌─────────┐
   │ Logging │
   └────┬────┘
        │
        │ Success
        ▼
   ┌─────────┐
   │Logged In│
   └────┬────┘
        │
        │ Logout
        ▼
   ┌─────────┐
   │  Guest  │
   └─────────┘
```

---

## 9. Diagramme de Composants Frontend

```
┌─────────────────────────────────────┐
│           App.jsx                   │
│  ┌───────────────────────────────┐  │
│  │      AuthProvider             │  │
│  │  (Context)                    │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │      Router                   │  │
│  │  ┌─────────────────────────┐ │  │
│  │  │  Layout                 │ │  │
│  │  │  ┌───────────────────┐ │ │  │
│  │  │  │  Dashboard        │ │ │  │
│  │  │  │  SalesData        │ │ │  │
│  │  │  │  Predictions      │ │ │  │
│  │  │  │  Analytics         │ │ │  │
│  │  │  └───────────────────┘ │ │  │
│  │  └─────────────────────────┘ │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

---

## 10. Diagramme ER (Entity Relationship)

```
┌─────────────┐
│    User     │
│─────────────│
│ PK id       │
│    email    │
│    username │
│    password │
│    role     │
└──────┬──────┘
       │
       │ 1
       │
       │ N
┌──────┴──────┐
│  SalesData  │
│─────────────│
│ PK id       │
│    date     │
│    product  │
│    category │
│    quantity │
│    price    │
│    revenue  │
│ FK user_id  │
└──────┬──────┘
       │
       │ 1
       │
       │ N
┌──────┴──────┐
│ Prediction  │
│─────────────│
│ PK id       │
│ FK user_id  │
│    model    │
│    forecast │
│    results  │
│    metrics  │
└─────────────┘
```

---

**Tous les diagrammes sont au format texte (ASCII art) pour faciliter l'inclusion dans la documentation Markdown.**

