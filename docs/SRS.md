# SRS – Software Requirements Specification

**Projet : E-Sales Predictor**  
**Version : 1.0**  
**Date : 2024**

---

## 1. Introduction

### 1.1 Objectif du document

Ce document décrit les exigences fonctionnelles et non fonctionnelles du système d'analyse prédictive des ventes e-commerce **E-Sales Predictor**. Il sert de référence pour le développement, les tests et la validation du système.

### 1.2 Portée du système

Le système permet :
- L'analyse des données de ventes historiques
- La prédiction des ventes futures via des modèles de machine learning
- La visualisation des résultats via des tableaux de bord interactifs
- La gestion des utilisateurs et des données

### 1.3 Définitions, acronymes et abréviations

- **API :** Application Programming Interface
- **JWT :** JSON Web Token
- **ML :** Machine Learning
- **RMSE :** Root Mean Squared Error
- **MAE :** Mean Absolute Error
- **R² :** Coefficient de détermination
- **KPI :** Key Performance Indicator

### 1.4 Références

- PRD (Product Requirements Document)
- Guide d'architecture technique
- Documentation FastAPI
- Documentation React

---

## 2. Description globale

### 2.1 Perspective du produit

E-Sales Predictor est une application web composée de :
- **Frontend :** Interface utilisateur React
- **Backend :** API REST FastAPI
- **ML Engine :** Moteur de machine learning (Scikit-learn, XGBoost, ARIMA)
- **Base de données :** SQLite (développement) / PostgreSQL (production)

### 2.2 Fonctions du produit

1. **Authentification et autorisation**
2. **Gestion des données de ventes**
3. **Analyse descriptive**
4. **Prédiction des ventes**
5. **Visualisation des résultats**

### 2.3 Caractéristiques des utilisateurs

- **Administrateur :** Accès complet au système
- **Utilisateur métier :** Accès aux analyses et prédictions
- **Commercial :** Focus sur les ventes et prévisions
- **Marketing :** Focus sur les tendances et analyses

### 2.4 Contraintes

- Utilisation exclusive d'outils open-source et gratuits
- Compatibilité avec les navigateurs modernes
- Support de SQLite pour le développement local

---

## 3. Exigences fonctionnelles

### RF1 – Authentification

**Description :** Le système doit permettre aux utilisateurs de s'authentifier de manière sécurisée.

**Priorité :** Haute

**Détails :**
- Inscription avec email, username, password, rôle
- Connexion avec email et password
- Génération de token JWT
- Protection des routes par authentification
- Déconnexion

**Critères d'acceptation :**
- ✅ Formulaire d'inscription fonctionnel
- ✅ Formulaire de connexion fonctionnel
- ✅ Token JWT généré et stocké
- ✅ Routes protégées accessibles uniquement avec token valide

### RF2 – Importation des données

**Description :** Le système doit permettre l'importation de fichiers CSV/Excel contenant les ventes.

**Priorité :** Haute

**Détails :**
- Upload de fichiers CSV
- Parsing et validation des données
- Stockage en base de données
- Gestion des erreurs (format invalide, données manquantes)

**Critères d'acceptation :**
- ✅ Upload CSV fonctionnel
- ✅ Validation des colonnes requises (date, product_id, product_name, category, quantity, price)
- ✅ Données stockées correctement en base
- ✅ Messages d'erreur clairs en cas d'échec

### RF3 – Analyse descriptive

**Description :** Le système doit afficher des statistiques et graphiques sur les ventes historiques.

**Priorité :** Haute

**Détails :**
- Calcul de statistiques (total revenue, total quantity, average price, transactions)
- Graphiques de tendances (ligne, barre)
- Filtres par date, catégorie
- Analyse par période

**Critères d'acceptation :**
- ✅ Statistiques calculées correctement
- ✅ Graphiques affichés et interactifs
- ✅ Filtres fonctionnels
- ✅ Temps de réponse < 3 secondes

### RF4 – Prédiction des ventes

**Description :** Le système doit générer des prédictions à partir de modèles ML.

**Priorité :** Haute

**Détails :**
- Sélection du modèle (Linear, Random Forest, XGBoost, ARIMA)
- Configuration du nombre de jours à prédire
- Entraînement du modèle sur les données historiques
- Génération des prédictions
- Affichage des résultats avec métriques

**Critères d'acceptation :**
- ✅ Au moins 4 modèles disponibles
- ✅ Prédictions générées en < 30 secondes
- ✅ Métriques affichées (RMSE, MAE, R²)
- ✅ Graphiques de prédictions affichés

### RF5 – Comparaison des modèles

**Description :** Le système doit comparer les performances des modèles utilisés.

**Priorité :** Moyenne

**Détails :**
- Entraînement de tous les modèles
- Calcul des métriques pour chaque modèle
- Affichage comparatif des performances
- Identification du meilleur modèle

**Critères d'acceptation :**
- ✅ Comparaison de tous les modèles disponibles
- ✅ Métriques affichées pour chaque modèle
- ✅ Identification visuelle du meilleur modèle

### RF6 – Visualisation

**Description :** Le système doit afficher les résultats sous forme de tableaux de bord.

**Priorité :** Haute

**Détails :**
- Tableaux de bord interactifs
- Graphiques multiples (ligne, barre, camembert)
- KPIs en temps réel
- Export des graphiques

**Critères d'acceptation :**
- ✅ Interface responsive et intuitive
- ✅ Graphiques interactifs (Chart.js)
- ✅ KPIs mis à jour en temps réel
- ✅ Temps de chargement < 3 secondes

---

## 4. Exigences non fonctionnelles

### RNF1 – Performance

**Description :** Le temps de réponse ne doit pas dépasser 3 secondes pour une requête standard.

**Métriques :**
- Temps de réponse API < 1 seconde (requêtes simples)
- Temps de génération de prédiction < 30 secondes
- Temps de chargement de page < 3 secondes

### RNF2 – Sécurité

**Description :** Les données doivent être protégées (authentification, accès contrôlé).

**Détails :**
- Authentification JWT
- Hashage des mots de passe (bcrypt)
- Protection CSRF
- Validation des entrées
- Isolation des données par utilisateur

### RNF3 – Scalabilité

**Description :** Le système doit pouvoir gérer un volume croissant de données.

**Détails :**
- Support de 10 000+ enregistrements de ventes
- Architecture modulaire permettant l'extension
- Optimisation des requêtes base de données

### RNF4 – Utilisabilité

**Description :** L'interface doit être simple et intuitive.

**Détails :**
- Interface responsive (mobile, tablette, desktop)
- Navigation claire et logique
- Messages d'erreur explicites
- Documentation utilisateur disponible

### RNF5 – Maintenabilité

**Description :** Le code doit être maintenable et documenté.

**Détails :**
- Code commenté et documenté
- Structure modulaire
- Tests unitaires (optionnel pour MVP)
- Documentation technique complète

### RNF6 – Compatibilité

**Description :** Le système doit être compatible avec les environnements standards.

**Détails :**
- Python 3.9+
- Node.js 16+
- Navigateurs modernes (Chrome, Firefox, Safari, Edge)
- Windows, Linux, macOS

---

## 5. Technologies recommandées

### 5.1 Backend

- **Framework :** FastAPI
- **Base de données :** SQLite (dev) / PostgreSQL (prod)
- **ORM :** SQLAlchemy
- **Authentification :** JWT (python-jose)

### 5.2 Machine Learning

- **Bibliothèques :** Scikit-learn, XGBoost, Statsmodels (ARIMA)
- **Traitement de données :** Pandas, NumPy

### 5.3 Frontend

- **Framework :** React 18
- **Build tool :** Vite
- **UI Library :** Material-UI
- **Graphiques :** Chart.js / react-chartjs-2

### 5.4 Outils de développement

- **Version control :** Git
- **Documentation :** Markdown
- **Environnement :** Python venv, Node.js npm

---

## 6. Modèle de données

### 6.1 Entités principales

**User**
- id, email, username, hashed_password, role, created_at

**SalesData**
- id, date, product_id, product_name, category, quantity, price, revenue, user_id, created_at

**Prediction**
- id, user_id, model_type, forecast_days, predictions (JSON), metrics (JSON), created_at

### 6.2 Relations

- User 1:N SalesData
- User 1:N Prediction

---

## 7. Interfaces externes

### 7.1 Interface utilisateur

- Application web responsive
- Navigation par menu latéral
- Formulaires d'authentification
- Tableaux de bord interactifs

### 7.2 API REST

- Endpoints documentés avec FastAPI
- Format JSON pour les requêtes/réponses
- Authentification Bearer Token

---

## 8. Contraintes de conception

- Architecture en 3 couches (Frontend, Backend, ML Engine)
- Séparation des responsabilités
- Code modulaire et réutilisable
- Utilisation de design patterns appropriés

---

**Document rédigé pour le projet académique E-Sales Predictor**

