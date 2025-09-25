# app/models.py
from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

class Book(Base):
    __tablename__ = "books"   # table name in PostgreSQL

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    author = Column(String, index=True)
    rating = Column(Integer)

# ✅ New User model
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)