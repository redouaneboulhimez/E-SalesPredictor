# Guide du Lab - E-Sales Predictor

Ce guide vous accompagne étape par étape pour réaliser le projet E-Sales Predictor.

## 📖 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Prérequis](#prérequis)
3. [Structure du projet](#structure-du-projet)
4. [Étapes détaillées](#étapes-détaillées)
5. [Ressources](#ressources)

---

## Vue d'ensemble

E-Sales Predictor est un projet complet qui combine :
- **Backend API** (FastAPI)
- **Frontend Web** (React)
- **Machine Learning** (Scikit-learn, XGBoost, ARIMA)
- **Base de données** (SQLite/PostgreSQL)

**Durée totale estimée :** 20-30 heures

---

## Prérequis

### Connaissances requises
- Python (basics)
- JavaScript/React (basics)
- Concepts de base ML
- REST API

### Outils nécessaires
- Python 3.9+
- Node.js 16+
- Git
- IDE (VS Code recommandé)

---

## Structure du projet

```
E-SalesPredictor/
├── backend/              # API FastAPI
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── ml_service.py
│   └── requirements.txt
├── frontend/            # Application React
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── contexts/
│   │   └── App.jsx
│   └── package.json
├── ml_engine/           # Scripts ML
│   ├── train_models.py
│   └── generate_sample_data.py
└── docs/               # Documentation
    ├── PRD.md
    ├── SRS.md
    ├── ARCHITECTURE.md
    ├── GUIDE_DEMARRAGE.md
    ├── DIAGRAMMES.md
    └── LAB_STEPS.md
```

---

## Étapes détaillées

### Phase 1 : Setup (2h)

1. **Installer les outils**
   ```bash
   # Vérifier Python
   python --version
   
   # Vérifier Node.js
   node --version
   ```

2. **Créer la structure**
   ```bash
   mkdir E-SalesPredictor
   cd E-SalesPredictor
   mkdir backend frontend ml_engine docs
   ```

3. **Configurer le backend**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

4. **Configurer le frontend**
   ```bash
   cd ../frontend
   npm install
   ```

### Phase 2 : Backend (6h)

1. **Base de données**
   - Créer `database.py`
   - Définir les modèles dans `models.py`
   - Créer les schémas dans `schemas.py`

2. **Authentification**
   - Implémenter `auth.py`
   - Créer les endpoints d'auth dans `main.py`

3. **Endpoints API**
   - `/api/sales` - Gestion des ventes
   - `/api/predictions` - Prédictions
   - `/api/models/compare` - Comparaison

4. **Tester**
   ```bash
   uvicorn main:app --reload
   # Visiter http://localhost:8000/docs
   ```

### Phase 3 : Frontend (8h)

1. **Setup React**
   - Créer les composants de base
   - Configurer le routing

2. **Authentification**
   - Créer `AuthContext.jsx`
   - Pages Login et Register

3. **Pages principales**
   - Dashboard avec KPIs
   - Sales Data avec tableau
   - Predictions avec formulaire
   - Analytics avec graphiques

4. **Tester**
   ```bash
   npm run dev
   # Visiter http://localhost:3000
   ```

### Phase 4 : ML (6h)

1. **Service ML**
   - Créer `ml_service.py`
   - Implémenter la préparation des features

2. **Modèles**
   - Linear Regression
   - Random Forest
   - XGBoost
   - ARIMA

3. **Intégration**
   - Connecter au backend
   - Tester les prédictions

### Phase 5 : Tests (4h)

1. **Tests manuels**
   - Tester tous les flux
   - Vérifier les erreurs

2. **Données de test**
   ```bash
   cd ml_engine
   python generate_sample_data.py
   ```

3. **Validation**
   - Vérifier les prédictions
   - Comparer les modèles

### Phase 6 : Documentation (4h)

1. **Documentation technique**
   - Compléter tous les fichiers dans `docs/`
   - Vérifier les diagrammes

2. **Présentation**
   - Préparer la démo
   - Créer les slides

---

## Ressources

### Documentation officielle
- [FastAPI](https://fastapi.tiangolo.com/)
- [React](https://react.dev/)
- [Scikit-learn](https://scikit-learn.org/)
- [Material-UI](https://mui.com/)

### Fichiers de référence
- `docs/PRD.md` - Exigences produit
- `docs/SRS.md` - Exigences système
- `docs/ARCHITECTURE.md` - Architecture technique
- `docs/GUIDE_DEMARRAGE.md` - Guide d'installation

### Aide
- Consultez `docs/LAB_STEPS.md` pour les étapes détaillées
- Vérifiez les logs d'erreur
- Testez avec des données simples

---

## Checklist finale

Avant de soumettre votre projet :

- [ ] Code fonctionnel et testé
- [ ] Documentation complète
- [ ] Tous les diagrammes présents
- [ ] Guide d'installation fonctionnel
- [ ] Présentation préparée
- [ ] Démo testée

---

**Bon travail ! 🎓**

