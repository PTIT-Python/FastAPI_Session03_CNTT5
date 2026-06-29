from lib import *
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import utils

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           # Explicitly allow specified domains
    allow_credentials=True,          # Allow cookies and authentication headers
    allow_methods=["*"],             # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],             # Allow all custom request headers
)

@app.get("/health")
def get_health():
    return { "message": "Library API is running" }

@app.get("/books")
def get_books():
    return {
        "status": "success", # success, error, fail
        "message": "Get books successfully",
        "data": books
    }

@app.get("/books/available")
def get_books_available():
    returned_books = utils.get_return_book(books, is_available=True)
    
    return {
        "status": "success",
        "message": "Get available books successfully",
        "data": returned_books
    }

@app.get("/books/borrowed")
def get_books_borrowed():
    returned_books = utils.get_return_book(books, is_available=False)
    
    return {
        "status": "success",
        "message": "Get borrowed books successfully",
        "data": returned_books
    }
    
@app.get("/books/statistics")
def get_book_statistics():
    total_books = len(books)
    available_books = len(utils.get_return_book(books, is_available=True))
    borrowed_books = len(utils.get_return_book(books, is_available=False))
    
    return {
        "status": "success",
        "message": "Get statistics book successfully",
        "data": {
            "total_books": total_books,
            "available_books": available_books,
            "borrowed_books": borrowed_books
        }
    }

@app.get("/books/categories")
def get_book_categories():
    categories = [book["category"] for book in books]
    
    categories_filtered = list(set(categories))
    
    return {
        "status": "success",
        "message": "Get categories successfully",
        "data": categories_filtered
    }

@app.get("/books/latest")
def get_book_latest():
    # books.sort(key=lambda book: book["year"])
    
    latest_book = max(books, key=lambda book: book["year"])

    return {
        "status": "success",
        "message": "Get latest book successfully",
        "data": latest_book
    }
