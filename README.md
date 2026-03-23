# Pyhton-fastapitest

API REST complète en Python avec FastAPI, couvrant l'authentification JWT, le hachage bcrypt et la persistance avec SQLAlchemy et SQLite.

## Stack

- **FastAPI** — framework web Python moderne et performant
- **SQLite + SQLAlchemy** — base de données locale 
- **JWT (python-jose)** — authentification par token
- **bcrypt (passlib)** — hachage sécurisé des mots de passe
- **Pydantic v2** — validation des données entrantes/sortantes

## Structure

```
Pythonback/
├── main.py          # Point d'entrée, création de l'app FastAPI
├── database.py      # Connexion SQLite + gestion des sessions
├── models.py        # Modèle SQLAlchemy (table users)
├── schemas.py       # Schémas Pydantic (UserCreate, UserResponse, Token)
├── crud.py          # Logique CRUD (create, read, update, delete)
├── auth.py          # Hachage bcrypt + génération/vérification JWT
├── routes/
│   ├── auth.py      # Endpoints /auth/register et /auth/login
│   └── users.py     # Endpoints /users (protégés)
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
```

> Si vous utilisez Anaconda, installez bcrypt en version 4.0.1 :
> ```bash
> pip install bcrypt==4.0.1
> ```

## Lancer le serveur

```bash
uvicorn main:app --reload
```

## Endpoints

### Auth (public)

| Méthode | URL               | Description                          |
|---------|-------------------|--------------------------------------|
| POST    | /auth/register    | Crée un compte (mot de passe haché)  |
| POST    | /auth/login       | Retourne un token JWT                |

### Users (token requis)

| Méthode | URL              | Description                      |
|---------|------------------|----------------------------------|
| GET     | /users/          | Liste tous les utilisateurs      |
| GET     | /users/me        | Profil de l'utilisateur connecté |
| GET     | /users/{id}      | Récupère un utilisateur par ID   |
| PATCH   | /users/{id}      | Met à jour un utilisateur        |
| DELETE  | /users/{id}      | Supprime un utilisateur          |

## Utilisation

### 1. Créer un compte

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "email": "alice@example.com", "password": "monmotdepasse"}'
```

### 2. Se connecter et récupérer un token

```bash
curl -X POST http://localhost:8000/auth/login \
  -d 'username=alice@example.com&password=monmotdepasse'
```

### 3. Utiliser le token pour accéder aux routes protégées

```bash
curl -X GET http://localhost:8000/users/ \
  -H "Authorization: Bearer <votre_token>"
```

## Documentation interactive

Une fois le serveur lancé :

- **Swagger UI** → http://localhost:8000/docs
- **ReDoc** → http://localhost:8000/redoc