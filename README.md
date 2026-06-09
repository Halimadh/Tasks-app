# 🎯 TaskArrow - Gestionnaire de Tâches

TaskArrow est une application web complète de gestion de tâches construite avec une architecture moderne full-stack. Elle permet aux utilisateurs de créer, modifier, supprimer et suivre l'état de leurs tâches en temps réel.

## 📋 Table des matières

- [Vue d'ensemble](#-vue-densemble)
- [Architecture](#-architecture)
- [Prérequis](#-prérequis)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Utilisation](#-utilisation)
- [Fonctionnalités](#-fonctionnalités)
- [Structure du projet](#-structure-du-projet)
- [API Endpoints](#-api-endpoints)
- [Technologies](#-technologies)

---

## 🌟 Vue d'ensemble

TaskArrow offre une interface intuitive pour gérer vos tâches quotidiennes avec les fonctionnalités suivantes :

- ✅ Créer, modifier et supprimer des tâches
- 📊 Tableau de bord avec statistiques en temps réel
- 🔄 Mises à jour automatiques toutes les 5 secondes
- 🎨 Interface utilisateur moderne avec Material Design
- 💾 Persistance des données en base de données SQL
- 🌐 API REST avec support CORS

---

## 🏗️ Architecture

Le projet est divisé en deux parties principales :

### **Backend (Flask)**

- API REST construite avec Flask
- Gestion des requêtes HTTP (GET, POST, PUT, DELETE)
- ORM SQLAlchemy pour l'interaction avec la base de données
- Support CORS pour les appels cross-origin

### **Frontend (Angular 18)**

- Interface utilisateur avec Angular 18
- Composants réutilisables
- Angular Material pour le design
- TypeScript pour le typage statique
- Services pour la communication avec l'API
- Polling automatique pour les mises à jour

---

## 📦 Prérequis

### Système

- Python 3.9+
- Node.js 18+
- npm ou yarn
- SQLite (inclus avec Python)

### Logiciels

- Visual Studio Code (optionnel)
- Git

---

## 🚀 Installation

### 1. Cloner le projet

```bash
git clone <url-du-repo>
cd "Task project"
```

### 2. Configurer le Backend (Flask)

#### Créer et activer l'environnement virtuel

```bash
cd flask_project

# Windows
python -m venv env
env\Scripts\activate

# Linux/Mac
python3 -m venv env
source env/bin/activate
```

#### Installer les dépendances

```bash
pip install -r requirements.py
```

Les dépendances incluent :

- Flask - Framework web
- Flask-CORS - Support CORS
- SQLAlchemy - ORM
- Pas de dépendances supplémentaires pour SQLite (inclus nativement)

### 3. Configurer le Frontend (Angular)

```bash
cd TaskArrow

# Installer les dépendances npm
npm install

# Ou avec yarn
yarn install
```

---

## ⚙️ Configuration

### Backend - Connexion à la base de données

Vérifiez le fichier `flask_project/database.py` pour configurer la connexion SQLite :

```python
DATABASE_URL = "sqlite:///./tasks.db"
```

SQLite crée automatiquement la base de données au démarrage. Aucune configuration supplémentaire n'est nécessaire.

### Frontend - URL de l'API

Vérifiez le fichier `TaskArrow/src/app/services/task.service.ts` :

```typescript
private apiUrl = 'http://localhost:5000/tasks';
```

---

## 🎮 Utilisation

### Démarrer le Backend

```bash
cd flask_project
env\Scripts\activate  # Windows
python app.py
```

Le serveur Flask démarre sur `http://localhost:5000`

### Démarrer le Frontend

```bash
cd TaskArrow
npm start
```

L'application Angular démarre sur `http://localhost:4200`

### Accéder à l'application

Ouvrez votre navigateur et rendez-vous sur :

```
http://localhost:4200
```

---

## ✨ Fonctionnalités

### 📊 Tableau de bord (Card Component)

- **Affichage en temps réel** des statistiques :
  - Nombre total de tâches
  - Nombre de tâches terminées
  - Nombre de tâches en cours
- **Mise à jour automatique** toutes les 5 secondes
- **Design responsif** avec Material Design

### ➕ Ajouter/Modifier une Tâche

- Formulaire intuitif pour créer une nouvelle tâche
- Édition des tâches existantes
- Champs : titre, description, statut
- Validation des données

### 🗑️ Supprimer une Tâche

- Suppression facile des tâches
- Confirmation avant suppression

### 👁️ Détails d'une Tâche

- Affichage complet des informations
- Historique de création

---

## 📁 Structure du projet

```
Task project/
│
├── flask_project/               # Backend Flask
│   ├── app.py                   # Application principale
│   ├── models.py                # Modèle Task
│   ├── database.py              # Configuration DB
│   ├── requirements.py          # Dépendances Python
│   └── env/                     # Environnement virtuel
│
├── TaskArrow/                   # Frontend Angular
│   ├── src/
│   │   ├── index.html
│   │   ├── main.ts
│   │   ├── styles.css
│   │   └── app/
│   │       ├── app.component.*
│   │       ├── app.routes.ts
│   │       ├── models/
│   │       │   └── task.ts      # Interface Task
│   │       ├── services/
│   │       │   └── task.service.ts
│   │       ├── components/
│   │       │   ├── card/        # Tableau de bord
│   │       │   ├── add-edit-task/
│   │       │   ├── delete-task/
│   │       │   └── detail-task/
│   │       └── pages/
│   │           └── home-task/
│   ├── package.json
│   ├── angular.json
│   └── tsconfig.json
│
└── README.md                    # Ce fichier
```

---

## 🔌 API Endpoints

### GET - Récupérer toutes les tâches

```http
GET /tasks
GET /tasks?status=Done
```

**Réponse :**

```json
[
  {
    "id": 1,
    "title": "Faire les courses",
    "description": "Lait, pain, œufs",
    "status": "To Do",
    "creat_at": "2026-06-09 10:30:00"
  }
]
```

### GET - Récupérer une tâche par ID

```http
GET /tasks/<id>
```

### POST - Créer une nouvelle tâche

```http
POST /tasks
Content-Type: application/json

{
  "title": "Nouvelle tâche",
  "description": "Description optionnelle",
  "status": "To Do"
}
```

### PUT - Modifier une tâche

```http
PUT /tasks/<id>
Content-Type: application/json

{
  "title": "Titre modifié",
  "description": "Nouvelle description",
  "status": "In Progress"
}
```

### DELETE - Supprimer une tâche

```http
DELETE /tasks/<id>
```

---

## 💻 Technologies

### Backend

| Technologie | Version | Utilité                  |
| ----------- | ------- | ------------------------ |
| Flask       | 3.x     | Framework web Python     |
| SQLAlchemy  | 2.0+    | ORM pour base de données |
| Flask-CORS  | 6.0+    | Support CORS             |
| SQLite      | Natif   | Base de données légère   |

### Frontend

| Technologie      | Version | Utilité                |
| ---------------- | ------- | ---------------------- |
| Angular          | 18.2+   | Framework frontend     |
| Angular Material | 18.2+   | Composants UI          |
| TypeScript       | 5.5+    | Typage statique        |
| RxJS             | 7.8+    | Programmation réactive |

---

## 🛠️ Commandes Utiles

### Backend

```bash
# Activer l'environnement virtuel
env\Scripts\activate

# Installer une nouvelle dépendance
pip install <package_name>

# Voir les dépendances installées
pip list

# Générer requirements.txt
pip freeze > requirements.txt
```

### Frontend

```bash
# Démarrer le serveur de développement
npm start

# Builder pour la production
npm run build

# Lancer les tests
npm test

# Installer une nouvelle dépendance
npm install <package_name>
```

---

## 📝 Notes de Développement

### Mise à jour automatique des statistiques

Le composant `CardComponent` implémente un polling toutes les 5 secondes pour afficher les statistiques à jour en temps réel.

### Gestion de la mémoire

Tous les observables RxJS sont correctement désabonnés dans `ngOnDestroy()` pour éviter les fuites mémoire.

### Validation des données

- Le backend valide les données reçues
- Le frontend applique des validations de formulaire

---

## 🐛 Dépannage

### La connexion à l'API échoue

- Vérifiez que le serveur Flask est en cours d'exécution
- Vérifiez que l'URL de l'API dans le service Angular est correcte
- Vérifiez les logs du navigateur (F12 → Console)

### Les tâches ne s'affichent pas

- Vérifiez la connexion à la base de données
- Vérifiez que les tables sont créées
- Consultez les logs Flask

### CORS error

- Assurez-vous que `flask-cors` est importé dans `app.py`
- Vérifiez que `CORS(app)` est appelé

---

## 📄 Licence

Ce projet est libre d'utilisation. Modifiez-le selon vos besoins.

---

## 👨‍💻 Auteur

Créé pour la gestion efficace des tâches avec une architecture moderne.

---

**Dernière mise à jour :** 9 Juin 2026
