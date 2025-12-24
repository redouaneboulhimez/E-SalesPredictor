# Guide d'Architecture Technique

**Projet : E-Sales Predictor**  
**Version : 1.0**

---

## 1. Vue d'ensemble

E-Sales Predictor suit une architecture en **3 couches** :

```
┌─────────────────────────┐
│        Frontend         │
│  React + Material-UI    │
│  Dashboards & Graphs    │
└───────────▲─────────────┘
            │ REST API (HTTP/JSON)
┌───────────┴─────────────┐
│        Backend          │
│  FastAPI + SQLAlchemy   │
│  Business Logic         │
└───────────▲─────────────┘
            │
┌───────────┴─────────────┐
│   Machine Learning      │
│  Scikit-learn/XGBoost   │
│  Modèles prédictifs     │
└───────────▲─────────────┘
            │
┌───────────┴─────────────┐
│    Base de données      │
│ SQLite / PostgreSQL     │
└─────────────────────────┘
```

---

## 2. Architecture Frontend

### 2.1 Structure

```
frontend/
├── src/
│   ├── components/      # Composants réutilisables
│   ├── pages/           # Pages de l'application
│   ├── contexts/        # Contextes React (Auth)
│   └── App.jsx          # Composant principal
├── package.json
└── vite.config.js
```

### 2.2 Technologies

- **React 18** : Framework UI
- **React Router** : Navigation
- **Material-UI** : Composants UI
- **Chart.js** : Graphiques
- **Axios** : Client HTTP

### 2.3 Flux de données

1. Utilisateur interagit avec l'UI
2. Composant fait appel à l'API via Axios
3. Réponse affichée dans l'interface
4. État géré via React Context (Auth)

---

## 3. Architecture Backend

### 3.1 Structure

```
backend/
├── main.py              # Point d'entrée FastAPI
├── database.py          # Configuration DB
├── models.py            # Modèles SQLAlchemy
├── schemas.py           # Schémas Pydantic
├── auth.py              # Authentification JWT
├── ml_service.py        # Service ML
└── requirements.txt
```

### 3.2 Technologies

- **FastAPI** : Framework web asynchrone
- **SQLAlchemy** : ORM
- **Pydantic** : Validation de données
- **JWT** : Authentification
- **Uvicorn** : Serveur ASGI

### 3.3 Endpoints API

#### Authentification
- `POST /api/auth/register` - Inscription
- `POST /api/auth/token` - Connexion
- `GET /api/auth/me` - Informations utilisateur

#### Données de ventes
- `POST /api/sales` - Créer une vente
- `GET /api/sales` - Lister les ventes (avec filtres)
- `GET /api/sales/statistics` - Statistiques

#### Prédictions
- `POST /api/predictions` - Générer une prédiction
- `GET /api/predictions` - Lister les prédictions
- `GET /api/models/compare` - Comparer les modèles

---

## 4. Architecture ML Engine

### 4.1 Structure

```
ml_engine/
├── train_models.py          # Script d'entraînement
├── generate_sample_data.py  # Génération de données de test
└── requirements.txt
```

### 4.2 Pipeline ML

```
1. Collecte des données
   ↓
2. Nettoyage & préparation
   ↓
3. Feature engineering
   ↓
4. Entraînement du modèle
   ↓
5. Évaluation (RMSE, MAE, R²)
   ↓
6. Prédiction
   ↓
7. Visualisation
```

### 4.3 Modèles disponibles

1. **Régression Linéaire**
   - Simple et rapide
   - Bon pour les tendances linéaires

2. **Random Forest**
   - Robuste aux outliers
   - Capture les interactions non-linéaires

3. **XGBoost**
   - Haute performance
   - Gère bien les patterns complexes

4. **ARIMA**
   - Spécialisé séries temporelles
   - Capture saisonnalité et tendances

### 4.4 Feature Engineering

**Features temporelles :**
- day_of_week, day_of_month, month, year, week_of_year

**Features de lag :**
- revenue_lag1, revenue_lag7, revenue_lag30

**Features de rolling :**
- revenue_rolling_mean_7, revenue_rolling_mean_30
- revenue_rolling_std_7

---

## 5. Base de données

### 5.1 Schéma

**Table: users**
```sql
id (PK)
email (UNIQUE)
username (UNIQUE)
hashed_password
role
created_at
```

**Table: sales_data**
```sql
id (PK)
date
product_id
product_name
category
quantity
price
revenue
user_id (FK -> users.id)
created_at
```

**Table: predictions**
```sql
id (PK)
user_id (FK -> users.id)
model_type
forecast_days
predictions (JSON)
metrics (JSON)
created_at
```

### 5.2 Relations

- User 1:N SalesData
- User 1:N Prediction

---

## 6. Sécurité

### 6.1 Authentification

- **JWT** : Tokens avec expiration (30 min)
- **Bcrypt** : Hashage des mots de passe
- **OAuth2** : Flow pour l'authentification

### 6.2 Autorisation

- Routes protégées par middleware
- Isolation des données par utilisateur
- Rôles utilisateurs (admin, user, commercial, marketing)

### 6.3 Validation

- Validation des entrées (Pydantic)
- Protection CSRF
- Sanitization des données

---

## 7. Déploiement

### 7.1 Développement local

**Backend :**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend :**
```bash
cd frontend
npm install
npm run dev
```

### 7.2 Production (recommandations)

- **Backend :** Gunicorn + Nginx
- **Frontend :** Build statique + Nginx
- **Base de données :** PostgreSQL
- **ML Models :** Cache des modèles entraînés

---

## 8. Performance

### 8.1 Optimisations

- **Cache :** Modèles ML en mémoire
- **Indexation :** Index sur date, category, user_id
- **Pagination :** Limite des résultats
- **Lazy loading :** Chargement à la demande

### 8.2 Métriques cibles

- Temps de réponse API < 1s
- Temps de prédiction < 30s
- Temps de chargement page < 3s

---

## 9. Extensibilité

### 9.1 Points d'extension

- **Nouveaux modèles ML :** Ajout dans `ml_service.py`
- **Nouvelles visualisations :** Composants React réutilisables
- **Intégrations externes :** API REST extensible
- **Nouveaux KPIs :** Calculs dans le backend

### 9.2 Architecture modulaire

Chaque couche est indépendante et peut être modifiée sans impact sur les autres.

---

**Document rédigé pour le projet académique E-Sales Predictor**

