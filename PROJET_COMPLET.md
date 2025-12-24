# 🎯 E-Sales Predictor - Projet Complet

## 📋 Résumé du projet

**E-Sales Predictor** est une plateforme complète d'analyse prédictive des ventes e-commerce développée dans le cadre d'un projet académique (PFA/PFE).

### Fonctionnalités principales

✅ **Authentification sécurisée** (JWT)  
✅ **Gestion des données de ventes** (Import CSV, filtres, statistiques)  
✅ **Analyse descriptive** (KPIs, graphiques interactifs)  
✅ **Prédiction des ventes** (4 modèles ML : Linear, Random Forest, XGBoost, ARIMA)  
✅ **Comparaison des modèles** (Métriques de performance)  
✅ **Tableaux de bord interactifs** (Chart.js, Material-UI)

---

## 📁 Structure du projet

```
E-SalesPredictor/
│
├── backend/                    # API FastAPI
│   ├── main.py                # Point d'entrée API
│   ├── database.py            # Configuration DB
│   ├── models.py              # Modèles SQLAlchemy
│   ├── schemas.py             # Schémas Pydantic
│   ├── auth.py                # Authentification JWT
│   ├── ml_service.py          # Service Machine Learning
│   ├── requirements.txt       # Dépendances Python
│   └── env.example            # Exemple de configuration
│
├── frontend/                   # Application React
│   ├── src/
│   │   ├── components/        # Composants réutilisables
│   │   │   ├── Layout.jsx
│   │   │   └── PrivateRoute.jsx
│   │   ├── pages/             # Pages de l'application
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── SalesData.jsx
│   │   │   ├── Predictions.jsx
│   │   │   └── Analytics.jsx
│   │   ├── contexts/          # Contextes React
│   │   │   └── AuthContext.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── ml_engine/                  # Scripts Machine Learning
│   ├── train_models.py        # Entraînement des modèles
│   ├── generate_sample_data.py # Génération de données de test
│   └── requirements.txt
│
├── docs/                       # Documentation complète
│   ├── README.md              # Index de la documentation
│   ├── PRD.md                 # Product Requirements Document
│   ├── SRS.md                 # Software Requirements Specification
│   ├── ARCHITECTURE.md        # Guide d'architecture
│   ├── GUIDE_DEMARRAGE.md     # Guide d'installation
│   ├── DIAGRAMMES.md          # Tous les diagrammes
│   └── LAB_STEPS.md           # Étapes détaillées du lab
│
├── README.md                   # README principal
├── LAB_GUIDE.md               # Guide du lab
├── PROJET_COMPLET.md          # Ce fichier
└── .gitignore
```

---

## 🚀 Démarrage rapide

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
uvicorn main:app --reload
```

**API disponible sur :** http://localhost:8000  
**Documentation Swagger :** http://localhost:8000/docs

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

**Application disponible sur :** http://localhost:3000

### 3. Génération de données de test

```bash
cd ml_engine
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python generate_sample_data.py
```

---

## 📚 Documentation

Toute la documentation est disponible dans le dossier `docs/` :

| Document | Description |
|----------|-------------|
| **PRD.md** | Product Requirements Document - Exigences produit |
| **SRS.md** | Software Requirements Specification - Exigences système |
| **ARCHITECTURE.md** | Guide d'architecture technique détaillé |
| **GUIDE_DEMARRAGE.md** | Guide pas à pas pour installer et lancer le projet |
| **DIAGRAMMES.md** | Tous les diagrammes UML et techniques |
| **LAB_STEPS.md** | Étapes détaillées pour réaliser le projet comme un lab |

---

## 🎓 Étapes du lab

Le projet peut être réalisé en **6 sessions** :

1. **Session 1 :** Configuration de l'environnement (1-2h)
2. **Session 2 :** Développement du Backend (4-6h)
3. **Session 3 :** Développement du Frontend (6-8h)
4. **Session 4 :** Intégration Machine Learning (6-8h)
5. **Session 5 :** Tests et Validation (3-4h)
6. **Session 6 :** Documentation et Présentation (4-6h)

**Durée totale :** 20-30 heures

Consultez `docs/LAB_STEPS.md` pour les détails de chaque session.

---

## 🛠️ Technologies utilisées

### Backend
- **FastAPI** - Framework web moderne et rapide
- **SQLAlchemy** - ORM pour la base de données
- **Pydantic** - Validation de données
- **JWT** - Authentification sécurisée
- **Uvicorn** - Serveur ASGI

### Frontend
- **React 18** - Bibliothèque UI
- **Material-UI** - Composants UI
- **Chart.js** - Graphiques interactifs
- **React Router** - Navigation
- **Axios** - Client HTTP
- **Vite** - Build tool moderne

### Machine Learning
- **Scikit-learn** - Modèles ML classiques
- **XGBoost** - Gradient boosting
- **Statsmodels** - ARIMA pour séries temporelles
- **Pandas** - Manipulation de données
- **NumPy** - Calculs numériques

### Base de données
- **SQLite** - Développement (par défaut)
- **PostgreSQL** - Production (optionnel)

---

## 📊 Fonctionnalités détaillées

### 1. Authentification
- Inscription avec email, username, password, rôle
- Connexion avec génération de token JWT
- Protection des routes par authentification
- Déconnexion

### 2. Gestion des données
- Import de fichiers CSV
- Validation et stockage des données
- Filtres par date, catégorie, produit
- Statistiques en temps réel

### 3. Analyse descriptive
- KPIs (Total Revenue, Total Quantity, Transactions, Average Price)
- Graphiques de tendances (ligne, barre, camembert)
- Analyse par période, catégorie, produit

### 4. Prédiction des ventes
- 4 modèles ML disponibles :
  - **Régression Linéaire** - Simple et rapide
  - **Random Forest** - Robuste aux outliers
  - **XGBoost** - Haute performance
  - **ARIMA** - Spécialisé séries temporelles
- Configuration du nombre de jours à prédire
- Métriques de performance (RMSE, MAE, R²)
- Visualisation des prédictions

### 5. Comparaison des modèles
- Entraînement de tous les modèles
- Comparaison des métriques
- Identification du meilleur modèle

---

## 🎯 Objectifs pédagogiques

Ce projet permet d'apprendre :

1. ✅ Développement d'API REST avec FastAPI
2. ✅ Développement d'applications React modernes
3. ✅ Intégration de modèles de machine learning
4. ✅ Gestion de l'authentification et de la sécurité
5. ✅ Création de visualisations de données
6. ✅ Documentation complète d'un projet

---

## 📝 Format des données

### Import CSV

Le fichier CSV doit contenir les colonnes suivantes :

```csv
date,product_id,product_name,category,quantity,price
2023-01-01,P001,Laptop Pro,Electronics,2,899.99
2023-01-02,P002,Wireless Headphones,Electronics,5,79.99
```

**Colonnes requises :**
- `date` : Format YYYY-MM-DD
- `product_id` : Identifiant du produit
- `product_name` : Nom du produit
- `category` : Catégorie
- `quantity` : Quantité (entier)
- `price` : Prix unitaire (décimal)

---

## 🔒 Sécurité

- Authentification JWT avec expiration (30 min)
- Hashage des mots de passe (bcrypt)
- Validation des entrées (Pydantic)
- Isolation des données par utilisateur
- Protection CORS configurée

---

## 📈 Performance

- Temps de réponse API < 1 seconde
- Temps de génération de prédiction < 30 secondes
- Temps de chargement de page < 3 secondes
- Support de 10 000+ enregistrements

---

## 🐛 Dépannage

### Problèmes courants

1. **Port déjà utilisé**
   - Changer le port dans la configuration
   - Arrêter le processus qui utilise le port

2. **Module not found**
   - Vérifier l'installation des dépendances
   - Réinstaller avec `pip install -r requirements.txt`

3. **Erreur CORS**
   - Vérifier la configuration dans `main.py`
   - Vérifier que le frontend pointe vers le bon port

4. **Database locked (SQLite)**
   - Fermer toutes les connexions
   - Redémarrer le backend

Consultez `docs/GUIDE_DEMARRAGE.md` pour plus de détails.

---

## 📞 Support

- Consultez la documentation dans `docs/`
- Vérifiez les logs d'erreur
- Consultez la documentation officielle des technologies utilisées

---

## ✅ Checklist de validation

Avant de soumettre votre projet :

- [ ] Code fonctionnel et testé
- [ ] Documentation complète dans `docs/`
- [ ] Tous les diagrammes présents
- [ ] Guide d'installation fonctionnel
- [ ] Données de test générées
- [ ] Présentation préparée
- [ ] Démo testée

---

## 🎉 Conclusion

Ce projet est une solution complète et professionnelle pour l'analyse prédictive des ventes e-commerce. Il combine les meilleures pratiques de développement web moderne avec des techniques avancées de machine learning.

**Bon travail et bonne chance pour votre présentation ! 🚀**

---

**Projet développé pour un cadre académique (PFA/PFE)**

