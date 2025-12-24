# Guide de Démarrage - E-Sales Predictor

Ce guide vous accompagne pas à pas pour installer et lancer le projet E-Sales Predictor.

---

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir installé :

- **Python 3.9+** : [Télécharger Python](https://www.python.org/downloads/)
- **Node.js 16+** : [Télécharger Node.js](https://nodejs.org/)
- **Git** : [Télécharger Git](https://git-scm.com/)
- **Un éditeur de code** : VS Code recommandé

---

## 🚀 Installation

### Étape 1 : Cloner le projet

```bash
git clone <url-du-repo>
cd E-SalesPredictor
```

### Étape 2 : Configuration du Backend

```bash
# Aller dans le dossier backend
cd backend

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur Windows:
venv\Scripts\activate
# Sur Linux/Mac:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Créer le fichier .env (copier depuis env.example)
# Windows:
copy env.example .env
# Linux/Mac:
cp env.example .env

# Éditer .env et modifier SECRET_KEY si nécessaire
```

### Étape 3 : Configuration du Frontend

```bash
# Retourner à la racine
cd ..

# Aller dans le dossier frontend
cd frontend

# Installer les dépendances
npm install
```

### Étape 4 : Génération de données de test (optionnel)

```bash
# Retourner à la racine
cd ..

# Aller dans ml_engine
cd ml_engine

# Créer un environnement virtuel (si différent du backend)
python -m venv venv
# Activer l'environnement
# Installer les dépendances
pip install -r requirements.txt

# Générer des données de test
python generate_sample_data.py
```

---

## ▶️ Lancement de l'application

### Étape 1 : Démarrer le Backend

Ouvrir un terminal :

```bash
cd backend
# Activer l'environnement virtuel si pas déjà fait
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac

# Lancer le serveur
uvicorn main:app --reload
```

Le backend sera accessible sur : **http://localhost:8000**

Vous pouvez vérifier que l'API fonctionne en visitant : **http://localhost:8000/docs** (documentation Swagger)

### Étape 2 : Démarrer le Frontend

Ouvrir un **nouveau terminal** :

```bash
cd frontend

# Lancer le serveur de développement
npm run dev
```

Le frontend sera accessible sur : **http://localhost:3000**

---

## 🧪 Test de l'application

### 1. Créer un compte

1. Ouvrir **http://localhost:3000**
2. Cliquer sur "Sign up"
3. Remplir le formulaire :
   - Email : `admin@example.com`
   - Username : `admin`
   - Password : `admin123`
   - Role : `admin`
4. Cliquer sur "Sign Up"

### 2. Se connecter

1. Utiliser les identifiants créés
2. Cliquer sur "Sign In"

### 3. Importer des données

1. Aller dans **Sales Data**
2. Cliquer sur "Upload CSV"
3. Utiliser le fichier généré : `data/sample_sales.csv`

**Format CSV attendu :**
```csv
date,product_id,product_name,category,quantity,price
2023-01-01,P001,Laptop Pro,Electronics,2,899.99
```

### 4. Visualiser le Dashboard

1. Aller dans **Dashboard**
2. Vérifier les KPIs et graphiques

### 5. Générer une prédiction

1. Aller dans **Predictions**
2. Sélectionner un modèle (ex: Linear Regression)
3. Choisir le nombre de jours (ex: 30)
4. Cliquer sur "Generate Prediction"
5. Attendre les résultats (peut prendre 10-30 secondes)

### 6. Comparer les modèles

1. Dans **Predictions**, la section "Model Comparison" affiche les performances de tous les modèles

---

## 📊 Structure des données

### Format CSV pour l'import

Le fichier CSV doit contenir les colonnes suivantes :

- `date` : Format YYYY-MM-DD
- `product_id` : Identifiant du produit
- `product_name` : Nom du produit
- `category` : Catégorie du produit
- `quantity` : Quantité vendue (entier)
- `price` : Prix unitaire (décimal)

**Exemple :**
```csv
date,product_id,product_name,category,quantity,price
2023-01-01,P001,Laptop Pro,Electronics,2,899.99
2023-01-02,P002,Wireless Headphones,Electronics,5,79.99
```

---

## 🔧 Configuration avancée

### Utiliser PostgreSQL au lieu de SQLite

1. Installer PostgreSQL
2. Créer une base de données :
   ```sql
   CREATE DATABASE esales_predictor;
   ```
3. Modifier `backend/.env` :
   ```
   DATABASE_URL=postgresql://user:password@localhost/esales_predictor
   ```
4. Redémarrer le backend

### Modifier le port du backend

Dans `backend/.env` :
```
API_PORT=8001
```

Puis modifier `frontend/vite.config.js` pour pointer vers le nouveau port.

### Modifier le port du frontend

Dans `frontend/vite.config.js` :
```javascript
server: {
  port: 3001,
  // ...
}
```

---

## 🐛 Dépannage

### Erreur : "Module not found"

**Solution :** Vérifier que toutes les dépendances sont installées :
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
npm install
```

### Erreur : "Port already in use"

**Solution :** Changer le port ou arrêter le processus qui utilise le port :
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill
```

### Erreur : "Database locked" (SQLite)

**Solution :** Fermer toutes les connexions à la base de données et redémarrer le backend.

### Erreur : "CORS error"

**Solution :** Vérifier que le frontend pointe vers le bon port du backend dans `vite.config.js`.

---

## 📚 Ressources supplémentaires

- **Documentation API :** http://localhost:8000/docs
- **PRD :** `docs/PRD.md`
- **SRS :** `docs/SRS.md`
- **Architecture :** `docs/ARCHITECTURE.md`

---

## ✅ Checklist de démarrage

- [ ] Python 3.9+ installé
- [ ] Node.js 16+ installé
- [ ] Backend installé et lancé
- [ ] Frontend installé et lancé
- [ ] Compte utilisateur créé
- [ ] Données importées
- [ ] Dashboard fonctionnel
- [ ] Prédiction générée avec succès

---

**Bon développement ! 🚀**

