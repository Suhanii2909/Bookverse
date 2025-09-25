# from fastapi import FastAPI
# app=FastAPI()
# @app.get("/")
# def home():
#     return {"message":"Hy, I am BookBuddy!"}
# @app.get("/books/{book_id}")
# def getBook(book_id:int ):
#     return {"message":f"The book unique id is:{book_id}"}
# @app.get("/books/search")
# def searchBook(title:str,author:str):
#     if author:
#      return{"message":f"The book title is :{title} and author is :{author}"}
#     return {"message":"Searching for book!"}
from fastapi import FastAPI
from app.database import Base, engine
from app.api import books,auth
import app.models

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="BookVerse API (PostgreSQL)")

# Include routers
app.include_router(auth.router)
app.include_router(books.router)

@app.get("/")
def home():
    return {"message": "Hy, Welcome to BookVerse!"}
