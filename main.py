from pathlib import Path
import json

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# --------------------------------------------------
# Application setup
# --------------------------------------------------

app = FastAPI(
    title="Book Library Management API",
    description="A simple in-memory book library API built with FastAPI.",
    version="1.0.0"
)

# Use the folder containing this main.py file, so the JSON file
# can be found even if Uvicorn is started from another directory.
BASE_DIR = Path(__file__).resolve().parent
BOOKS_FILE = BASE_DIR / "books.json"


# --------------------------------------------------
# Load initial book data from books.json
# --------------------------------------------------

with BOOKS_FILE.open("r", encoding="utf-8") as file:
    books = json.load(file)


# --------------------------------------------------
# Book data model (request-body validation)
# --------------------------------------------------

class Book(BaseModel):
    book_id: int = Field(..., gt=0, description="Unique book ID")
    title: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1)
    genre: str = Field(
        ...,
        description="One of: fiction, science, history, biography"
    )
    pages: int = Field(..., gt=0)
    rating: float = Field(..., ge=0, le=5)


ALLOWED_GENRES = {"fiction", "science", "history", "biography"}


# --------------------------------------------------
# 1. GET /books
# Return all books
# --------------------------------------------------

@app.get("/books", summary="Get all books")
def get_all_books():
    return books


# --------------------------------------------------
# 2. GET /books/sort
# Sort books using query parameters
# NOTE: Keep this route before /books/{book_id}.
# --------------------------------------------------

@app.get("/books/sort", summary="Sort books")
def sort_books(
    sort_by: str = "rating",
    order: str = "desc"
):
    if sort_by not in {"pages", "rating"}:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid sort_by value. Use 'pages' or 'rating'."
        )

    if order not in {"asc", "desc"}:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid order value. Use 'asc' or 'desc'."
        )

    sorted_books = sorted(
        books,
        key=lambda book: book[sort_by],
        reverse=(order == "desc")
    )
    return sorted_books


# --------------------------------------------------
# 3. GET /books/{book_id}
# Return one book using a path parameter
# --------------------------------------------------

@app.get("/books/{book_id}", summary="Get a book by ID")
def get_book(book_id: int):
    for book in books:
        if book["book_id"] == book_id:
            return book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Book with ID {book_id} was not found."
    )


# --------------------------------------------------
# 4. POST /create_books
# Add a new book from the request body
# --------------------------------------------------

@app.post(
    "/create_books",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new book"
)
def create_book(book: Book):
    new_book = book.model_dump()

    # Prevent duplicate IDs so each book can be found unambiguously.
    for existing_book in books:
        if existing_book["book_id"] == new_book["book_id"]:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Book with ID {new_book['book_id']} already exists."
            )

    if new_book["genre"] not in ALLOWED_GENRES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                "Invalid genre. Choose one of: fiction, science, "
                "history, biography."
            )
        )

    books.append(new_book)
    return new_book
