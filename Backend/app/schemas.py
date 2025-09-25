# app/schemas.py
from pydantic import BaseModel, EmailStr

class BookCreate(BaseModel):
    title: str
    author: str
    rating: int

class BookOut(BookCreate):
    id: int

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    model_config = {"from_attributes": True}  # pydantic v2 - allow SQLAlchemy model -> Pydantic

class Token(BaseModel):
    access_token: str
    token_type: str
