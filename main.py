from fastapi import FastAPI, HTTPException
from fastapi_mcp import FastApiMCP
from pydantic import BaseModel
from typing import List, Optional
import os
from pathlib import Path

app = FastAPI(
    title="Book API",
    description="REST API to list and manage books",
    version="1.0.0"
)

BOOKS_DIR = Path(__file__).parent


class Book(BaseModel):
    id: int
    title: str
    author: str
    file_path: Optional[str] = None
    description: Optional[str] = None


# Mock data for demonstration
MOCK_BOOKS = [
    Book(
        id=1,
        title="The Python Programming Language",
        author="Guido van Rossum",
        description="A comprehensive guide to Python"
    ),
    Book(
        id=2,
        title="Clean Code",
        author="Robert C. Martin",
        description="A Handbook of Agile Software Craftsmanship"
    ),
    Book(
        id=3,
        title="Design Patterns",
        author="Gang of Four",
        description="Elements of Reusable Object-Oriented Software"
    ),
]


def scan_books_directory() -> List[Book]:
    """Scan the mcp-first-tut folder for book files (pdf, epub, txt, md)."""
    books = []
    book_extensions = {'.pdf', '.epub', '.txt', '.md', '.json'}
    book_id = 1

    try:
        for file_path in BOOKS_DIR.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in book_extensions:
                books.append(Book(
                    id=book_id,
                    title=file_path.stem.replace('_', ' ').replace('-', ' ').title(),
                    author="Unknown",
                    file_path=str(file_path),
                    description=f"Book file: {file_path.name}"
                ))
                book_id += 1
    except Exception:
        pass

    return books if books else MOCK_BOOKS


@app.get("/", tags=["Root"])
async def root():
    return {"message": "Book API Server", "docs": "/docs"}


@app.get("/books", response_model=List[Book], tags=["Books"])
async def get_books():
    """
    Get a list of all books.
    Returns books found in the mcp-first-tut folder, or mock data if no books are present.
    """
    return scan_books_directory()


@app.get("/books/{book_id}", response_model=Book, tags=["Books"])
async def get_book(book_id: int):
    """Get a specific book by its ID."""
    books = scan_books_directory()
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "book-api"}

mcp = FastApiMCP(app)

mcp.mount()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
