# E-Sales Predictor

Plateforme d'analyse prédictive des données de ventes e-commerce

## 📋 Description

E-Sales Predictor est une plateforme décisionnelle destinée aux entreprises e-commerce. Elle permet d'analyser les données de ventes historiques et de prédire les ventes futures afin d'aider les décideurs à optimiser les stocks, le marketing et la stratégie commerciale.

## 🏗️ Architecture

Le projet est organisé en 3 couches principales :
- **Frontend** : Interface utilisateur React avec tableaux de bord interactifs
- **Backend** : API FastAPI pour la logique métier
- **ML Engine** : Modèles de machine learning pour les prédictions

## 🚀 Installation rapide

### Prérequis
- Python 3.9+
- Node.js 16+
- PostgreSQL (optionnel, SQLite par défaut)

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm start
```

### ML Engine
```bash
cd ml_engine
pip install -r requirements.txt
python train_models.py
```

## 📚 Documentation

Consultez le dossier `docs/` pour la documentation complète :
- PRD (Product Requirements Document)
- SRS (Software Requirements Specification)
- Guide d'architecture
- Guide de démarrage
- Diagrammes UML

## 🧪 Tests

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## 📝 Licence

Projet académique - PFA/PFE

