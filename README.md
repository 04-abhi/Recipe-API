# 🍽️ Recipe API

A simple Recipe API built with FastAPI, SQLModel, SQLite, and JWT Auth.

---

## 📁 Project Structure

```
recipe_api/
├── main.py        # app setup and runs everything
├── models.py      # database table definitions + request/response shapes
├── database.py    # database connection
├── auth.py        # password hashing, JWT token stuff
├── recipes.py     # recipe routes (CRUD + image upload)
├── users.py       # user routes
└── requirements.txt
```

---

## 🚀 How to Run

**1. Install packages**
```bash
pip install -r requirements.txt
```

**2. Start the server**
```bash
uvicorn main:app --reload
```

**3. Open the docs**
```
http://localhost:8000/docs
```

---

## 🔐 How Auth Works

```
1. POST /register  → create your account
2. POST /login     → get back a token
3. Click Authorize in /docs and paste: Bearer <your_token>
4. Now you can use all the other routes
```

---

## 📋 Routes

### Auth
```
POST   /register          create account
POST   /login             login, get token
GET    /me                see your profile
```

### Recipes
```
POST   /recipes           create a recipe
GET    /recipes           get all recipes
GET    /recipes/{id}      get one recipe
PUT    /recipes/{id}      update a recipe
DELETE /recipes/{id}      delete a recipe
POST   /recipes/{id}/image   upload an image
```

### Users
```
GET    /users             list all users
GET    /users/{id}        get one user
PUT    /users/me          update your profile
DELETE /users/me          delete your account
```

---

## 📦 Example Usage

```bash
# Register
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username": "john", "email": "john@email.com", "password": "pass123"}'

# Login
curl -X POST http://localhost:8000/login \
  -F "username=john" -F "password=pass123"

# Create recipe (use token from login)
curl -X POST http://localhost:8000/recipes \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Pasta",
    "ingredients": "pasta, eggs, cheese",
    "instructions": "boil pasta, mix with eggs and cheese"
  }'
```
