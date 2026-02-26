from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database import create_tables
from recipes import router as recipes_router
from users import router as users_router

app = FastAPI(title="Recipe API")

# serve uploaded images as static files at /uploads/filename
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# register all the routes
app.include_router(users_router)
app.include_router(recipes_router)


@app.on_event("startup")
def on_startup():
    create_tables()


@app.get("/")
def root():
    return {"message": "Recipe API is running. Go to /docs to see all routes."}
