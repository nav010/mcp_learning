# Book API Server

A simple REST API server built with FastAPI to list and manage books in the mcp-first-tut folder.

## Setup

1. Activate virtual environment (if using one):
```bash
source .venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

## API Endpoints

- `GET /` - Root endpoint with API info
- `GET /books` - Get list of all books
- `GET /books/{book_id}` - Get a specific book by ID
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

## How it works

The API scans the `mcp-first-tut` folder for book files (`.pdf`, `.epub`, `.txt`, `.md`, `.json`).
If no book files are found, it returns mock data for demonstration purposes.

To add real books, simply place book files in this folder and they will be automatically detected.
