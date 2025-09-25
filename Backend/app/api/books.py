from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas
from app.database import get_db
from app.crud import books as crud_books
from app.core.deps import get_current_user


router = APIRouter(prefix="/books", tags=["Books"])

@router.post("/", response_model=schemas.BookOut)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    # optionally use current_user.id to set owner_id if your Book model has it
    return crud_books.create_book(db=db, book=book)


# READ ALL
@router.get("/", response_model=List[schemas.BookOut])
def read_books(db: Session = Depends(get_db)):
    return crud_books.get_books(db)


# SEARCH (must come before /{book_id})
@router.get("/search", response_model=List[schemas.BookOut])
def search_books(author: str, db: Session = Depends(get_db)):
    results = crud_books.search_books_by_author(db, author=author)
    if not results:
        raise HTTPException(status_code=404, detail=f"No books found by author: {author}")
    return results


# READ ONE
@router.get("/{book_id}", response_model=schemas.BookOut)
def read_book(book_id: int, db: Session = Depends(get_db)):
    db_book = crud_books.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book


# UPDATE
@router.put("/{book_id}", response_model=schemas.BookOut)
def update_book(book_id: int, updated_book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = crud_books.update_book(db, book_id=book_id, updated_book=updated_book)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book


# DELETE
@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = crud_books.delete_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": f"Book with ID {book_id} deleted successfully"}
