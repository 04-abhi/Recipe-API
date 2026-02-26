from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


# ── Database Tables ───────────────────────────────────────────────────────────

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True)
    email: str
    password: str  # stores the hashed password
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Recipe(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    ingredients: str
    instructions: str
    image_url: Optional[str] = None
    owner_id: int = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ── Request Bodies (what the user sends) ─────────────────────────────────────

class UserCreate(SQLModel):
    username: str
    email: str
    password: str

class UserUpdate(SQLModel):
    email: Optional[str] = None

class RecipeCreate(SQLModel):
    title: str
    description: Optional[str] = None
    ingredients: str
    instructions: str

class RecipeUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    ingredients: Optional[str] = None
    instructions: Optional[str] = None


# ── Response Shapes (what we send back) ──────────────────────────────────────

class UserRead(SQLModel):
    id: int
    username: str
    email: str
    created_at: datetime

class Token(SQLModel):
    access_token: str
    token_type: str
