# Guide Complet du Projet CFS Platform Frontend

## Introduction

Bienvenue dans ce guide complet du projet **CFS Platform Frontend** ! Ce document est conçu pour expliquer de manière claire et détaillée tous les aspects de ce projet, même pour les débutants en programmation. Nous allons explorer étape par étape la structure, les fonctionnalités, les technologies utilisées et comment tout fonctionne ensemble.

## Qu'est-ce que CFS Platform ?

CFS Platform est une **plateforme de gestion de facturation** complète qui permet aux entreprises de :
- Gérer leurs clients
- Créer et suivre les factures
- Traiter la facturation manuelle
- Analyser les coûts et frais
- Gérer les fichiers
- Contrôler les utilisateurs et licences

Le projet est divisé en deux parties principales :
1. **Frontend** (cette partie) : Interface utilisateur en Vue.js
2. **Backend API** : Serveur FastAPI avec base de données PostgreSQL

## Architecture Générale

```
┌─────────────────┐    HTTP/JSON    ┌─────────────────┐
│   Frontend      │◄────────────────►│   Backend API   │
│   Vue.js + TS   │                  │   FastAPI       │
│   (Port 3000)   │                  │   (Port 8000)   │
└─────────────────┘                  └─────────────────┘
         │                                   │
         └───────────────────────────────────┼─────────────────┐
                                             │                 │
                                   ┌─────────▼─────────┐ ┌─────▼─────┐
                                   │   PostgreSQL     │ │   S3/AWS   │
                                   │   Database       │ │   Storage  │
                                   └───────────────────┘ └───────────┘
```

## Technologies Utilisées

### Frontend
- **Vue.js 3** : Framework JavaScript progressif
- **TypeScript** : JavaScript avec types statiques
- **Vite** : Outil de build rapide
- **Vue Router** : Gestion des routes
- **Pinia** : Gestion d'état
- **Axios** : Client HTTP pour les appels API
- **ESLint** : Outil de linting du code

### Backend (pour référence)
- **FastAPI** : Framework Python pour APIs
- **SQLAlchemy** : ORM pour base de données
- **PostgreSQL** : Base de données relationnelle
- **JWT** : Authentification par tokens
- **Boto3** : Intégration AWS S3

## Structure du Projet Frontend

Voici la structure complète du dossier `cfs-platform-frontend/` :

```
cfs-platform-frontend/
├── Dockerfile              # Configuration Docker
├── README.md              # Documentation du projet
├── index.html             # Point d'entrée HTML
├── nginx.conf             # Configuration Nginx pour production
├── package.json           # Dépendances et scripts npm
├── run.sh                 # Script de lancement
├── tsconfig*.json         # Configuration TypeScript
├── vite.config.ts         # Configuration Vite
├── public/                # Assets statiques
│   ├── assets/
│   │   ├── css/
│   │   ├── fonts/
│   │   ├── images/
│   │   └── js/
│   └── images/            # Images de l'application
│       ├── avatar/
│       ├── coins/
│       ├── copywriter/
│       ├── email/
│       ├── flags/
│       ├── gfx/
│       ├── icons/
│       ├── product/
│       ├── qr/
│       ├── slides/
│       ├── socials/
│       └── stock/
├── src/                   # Code source principal
│   ├── App.vue            # Composant racine
│   ├── vite-env.d.ts      # Types TypeScript pour Vite
│   ├── app/               # Configuration de l'application
│   │   ├── main.ts        # Point d'entrée TypeScript
│   │   └── router.ts      # Configuration des routes
│   ├── assets/            # Assets compilés
│   │   └── styles/
│   │       └── main.css   # Styles globaux
│   ├── components/        # Composants réutilisables
│   │   └── HelloWorld.vue # Composant d'exemple
│   ├── features/          # Fonctionnalités principales
│   │   ├── billing-invoice/     # Gestion factures
│   │   ├── billing-manual/      # Facturation manuelle
│   │   ├── client/              # Gestion clients
│   │   ├── dashboard/           # Tableau de bord
│   │   ├── fee-cost-analysis/   # Analyse coûts
│   │   ├── filemanager/         # Gestion fichiers
│   │   ├── license/             # Gestion licences
│   │   ├── logging/             # Logs système
│   │   ├── passwd/              # Changement mot de passe
│   │   ├── signin/              # Connexion
│   │   ├── template/            # Templates
│   │   ├── user/                # Gestion utilisateurs
│   │   └── user-account/        # Compte utilisateur
│   ├── lib/               # Bibliothèques et configurations
│   │   └── axios.ts       # Configuration Axios
│   └── shared/            # Code partagé
│       ├── components/    # Composants partagés
│       ├── jwt/           # Utilitaires JWT
│       ├── service/       # Services partagés
│       ├── store/         # Store Pinia
│       └── util/          # Utilitaires
```

## Installation et Configuration

### Prérequis
- **Node.js** version 18 ou supérieure
- **npm** ou **yarn**
- Connaissance de base de JavaScript/TypeScript

### Étapes d'installation

1. **Cloner le projet**
   ```bash
   git clone <repository-url>
   cd cfs-platform-frontend
   ```

2. **Installer les dépendances**
   ```bash
   npm install
   ```

3. **Configuration de l'environnement**
   
   Créer un fichier `.env` à la racine :
   ```env
   VITE_API_BASE_URL=http://localhost:8000
   ```

4. **Démarrer le serveur de développement**
   ```bash
   npm run dev
   ```
   
   L'application sera accessible sur `http://localhost:3000`

## Fonctionnalités Principales

### 1. Authentification (Sign In)

**Fichier principal** : `src/features/signin/SignIn.vue`

**Ce que ça fait** :
- Formulaire de connexion avec nom d'utilisateur et mot de passe
- Validation des champs
- Appel API pour authentification
- Stockage du token JWT dans le localStorage
- Redirection vers le dashboard après connexion

**Code clé** :
```typescript
const handleSignIn = async () => {
  const response = await axios.post('/auth/login', {
    username: username.value,
    password: password.value
  })
  localStorage.setItem('token', response.data.token)
  router.push('/dashboard')
}
```

### 2. Tableau de Bord (Dashboard)

**Fichier principal** : `src/features/dashboard/Dashboard.vue`

**Ce que ça fait** :
- Affiche les statistiques principales :
  - Nombre total de factures
  - Nombre de clients
  - Tâches en attente
  - Revenus totaux
- Liste des activités récentes
- Mise à jour automatique des données

**Communication avec l'API** :
- Appelle `/dashboard/summary` pour récupérer les statistiques
- Affiche les données en temps réel

### 3. Gestion des Factures (Billing Invoice)

**Fichier principal** : `src/features/billing-invoice/BillingInvoice.vue`

**Fonctionnalités** :
- Lister toutes les factures
- Créer de nouvelles factures
- Modifier les factures existantes
- Supprimer des factures
- Filtrer par statut (pending, paid, overdue)

**API Endpoints utilisés** :
- `GET /billing-invoice/` - Récupérer les factures
- `POST /billing-invoice/` - Créer une facture
- `PUT /billing-invoice/{id}` - Modifier une facture
- `DELETE /billing-invoice/{id}` - Supprimer une facture

### 4. Facturation Manuelle (Billing Manual)

**Fichier principal** : `src/features/billing-manual/BillingManual.vue`

**Ce que ça fait** :
- Gestion des frais manuels (non automatisés)
- Support de différentes catégories de frais
- Calcul automatique des taxes
- Extraction de données depuis du texte
- Filtres avancés par montant, catégorie, etc.

**Fonctionnalités spéciales** :
- Extraction automatique d'informations depuis du texte
- Calculs de frais Visa spécifiques
- Génération de numéros de référence

### 5. Gestion des Clients

**Fichier principal** : `src/features/client/Client.vue`

**Fonctionnalités** :
- Liste de tous les clients
- Ajout de nouveaux clients
- Modification des informations client
- Suppression de clients
- Recherche et filtrage

**Champs client** :
- Nom
- Email
- Téléphone
- Adresse

### 6. Gestion des Fichiers (File Manager)

**Fichier principal** : `src/features/filemanager/FileManager.vue`

**Ce que ça fait** :
- Upload de fichiers vers AWS S3
- Liste des fichiers uploadés
- Téléchargement de fichiers
- Suppression de fichiers
- Organisation par dossiers

**Technologies** :
- Intégration AWS S3 via Boto3 (côté backend)
- Support de tous types de fichiers
- Métadonnées de tracking (qui a uploadé, quand)

### 7. Analyse des Coûts (Fee Cost Analysis)

**Fichier principal** : `src/features/fee-cost-analysis/FeeCostAnalysis.vue`

**Fonctionnalités** :
- Analyse des frais de facturation
- Comparaison factures vs frais manuels
- Graphiques et statistiques
- Rapports détaillés

**Métriques calculées** :
- Frais totaux par factures
- Frais totaux manuels
- Frais totaux globaux
- Ventilation par catégories

### 8. Gestion des Utilisateurs

**Fichiers principaux** :
- `src/features/user/User.vue` - Gestion des utilisateurs
- `src/features/user-account/UserAccount.vue` - Compte personnel

**Fonctionnalités** :
- CRUD complet des utilisateurs
- Gestion des rôles (admin, user)
- Modification du profil personnel
- Changement de mot de passe

## Architecture Technique Détaillée

### Configuration Vue.js

**main.ts** - Point d'entrée de l'application :
```typescript
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from '../App.vue'
import router from './router'

const app = createApp(App)
app.use(createPinia())  // Store global
app.use(router)         // Routage
app.mount('#app')       // Montage dans le DOM
```

### Routage (Vue Router)

**router.ts** - Définition de toutes les routes :
```typescript
const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: SignIn },
    { path: '/dashboard', component: Dashboard },
    // ... autres routes
  ]
})
```

### Gestion d'État (Pinia)

**Store d'authentification** :
```typescript
export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: null,
    token: localStorage.getItem('token')
  }),
  actions: {
    setToken(token: string) {
      this.token = token
      localStorage.setItem('token', token)
    },
    logout() {
      this.token = null
      localStorage.removeItem('token')
    }
  }
})
```

### Configuration Axios

**lib/axios.ts** - Client HTTP configuré :
```typescript
const instance = axios.create({
  baseURL: 'http://localhost:8000',
  timeout: 10000
})

// Intercepteur pour ajouter le token JWT
instance.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})
```

## Base de Données

### Schéma Principal

Le backend utilise PostgreSQL avec les tables suivantes :

1. **users** - Utilisateurs du système
2. **clients** - Clients de l'entreprise
3. **billing_invoices** - Factures automatisées
4. **manual_billing** - Facturation manuelle
5. **files** - Fichiers uploadés
6. **fee_structures** - Structures de frais
7. **logs** - Logs d'activité

### Exemple de données

```sql
-- Utilisateurs
INSERT INTO users (username, email, password_hash, role) VALUES
('admin', 'admin@cfs.com', 'hashed_password', 'admin');

-- Clients
INSERT INTO clients (name, email, phone) VALUES
('Client A', 'clienta@example.com', '123-456-7890');

-- Factures
INSERT INTO billing_invoices (client_id, invoice_number, amount, status) VALUES
(1, 'INV-001', 1000.00, 'paid');
```

## Déploiement

### Développement
```bash
npm run dev  # Serveur de développement Vite
```

### Production
```bash
npm run build   # Build pour production
npm run preview # Prévisualisation du build
```

### Docker
```bash
# Build de l'image
docker build -t cfs-platform-frontend .

# Run du container
docker run -p 80:80 cfs-platform-frontend
```

## Tests et Qualité

### Scripts npm disponibles
- `npm run lint` - Vérification du code avec ESLint
- `npm run build` - Build de production avec vérifications TypeScript

### Structure des tests (côté backend)
- Tests unitaires pour les utilitaires
- Tests d'intégration pour les API
- Tests de base de données

## Sécurité

### Authentification
- JWT (JSON Web Tokens) pour l'authentification
- Tokens stockés dans localStorage
- Expiration automatique des tokens

### Autorisation
- Vérification des rôles utilisateur
- Routes protégées nécessitant authentification
- Middleware CORS configuré

### Bonnes Pratiques
- Validation des entrées utilisateur
- Échappement des données
- Logs d'activité pour audit

## Développement et Contribution

### Structure des Composants Vue

Chaque composant suit le pattern :
```vue
<template>
  <!-- HTML du composant -->
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'

// Logique du composant
const data = ref([])
onMounted(async () => {
  // Chargement des données
})
</script>

<style scoped>
/* Styles du composant */
</style>
```

### Conventions de Code
- TypeScript strict activé
- ESLint pour la qualité du code
- Nommage camelCase pour les variables
- PascalCase pour les composants

### Gestion des Erreurs
- Try/catch dans les appels API
- Messages d'erreur utilisateur
- Logging des erreurs côté backend

## API Backend (Référence)

### Endpoints Principaux

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/auth/login` | POST | Connexion utilisateur |
| `/dashboard/summary` | GET | Statistiques dashboard |
| `/billing-invoice/` | GET/POST | Gestion factures |
| `/client/` | GET/POST | Gestion clients |
| `/filemanager/upload` | POST | Upload fichiers |
| `/fee-analysis/summary` | GET | Analyse des frais |

### Format des Réponses API

Toutes les réponses suivent le format JSON standard :
```json
{
  "data": [...],
  "message": "Success",
  "status": 200
}
```

## Conclusion

Le projet CFS Platform Frontend est une application web moderne et complète pour la gestion de facturation d'entreprise. Il démontre les meilleures pratiques du développement frontend avec Vue.js 3, TypeScript, et une architecture bien structurée.

### Points Clés à Retenir

1. **Architecture modulaire** : Séparation claire des fonctionnalités
2. **TypeScript** : Sécurité des types et meilleure maintenabilité
3. **Composants réutilisables** : Code DRY (Don't Repeat Yourself)
4. **Gestion d'état centralisée** : Pinia pour l'état global
5. **API RESTful** : Communication propre avec le backend
6. **Sécurité intégrée** : Authentification et autorisation
7. **Tests automatisés** : Qualité et fiabilité du code

### Prochaines Étapes d'Apprentissage

Pour maîtriser ce projet :
1. Apprendre les bases de Vue.js 3
2. Étudier TypeScript
3. Comprendre les concepts d'API REST
4. Explorer les bases de données relationnelles
5. Pratiquer avec les tests unitaires

Ce guide devrait vous donner une compréhension complète du projet. N'hésitez pas à explorer le code source pour approfondir votre compréhension !</content>
<parameter name="filePath">/home/fandresena/cfs-platform-frontend/GUIDE_COMPLET.md