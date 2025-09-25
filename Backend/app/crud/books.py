# app/crud.py
from sqlalchemy.orm import Session
from .. import models, schemas

def get_books(db: Session):
    return db.query(models.Book).all()

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(title=book.title, author=book.author, rating=book.rating)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
def update_book(db:Session,book_id:int,updated_book:schemas.BookCreate):
    book=db.query(models.Book).filter(models.Book.id==book_id).first()
    if book:
        book.title=updated_book.title
        book.author=updated_book.author
        book.rating=updated_book.rating
        db.commit()
        db.refresh(book)
        return book
    return None

def search_books_by_author(db: Session, author: str):
    return db.query(models.Book).filter(models.Book.author.ilike(f"%{author}%")).all()

def delete_book(db:Session, book_id:int):
    book=db.query(models.Book).filter(models.Book.id==book_id).first()
    if book:
        db.delete(book)
        db.commit()
        return book
    return None