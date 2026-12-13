# Book Library Management System (FastAPI)

A beginner-friendly FastAPI project that implements the required GET and POST
endpoints, path parameters, and query parameters. Initial data is loaded from
`books.json`. No database is required.

## Project structure

```text
Book_Library_Management_System/
├── main.py
├── books.json
├── requirements.txt
└── README.md
```

## 1. Open in VS Code

1. Extract `Book_Library_Management_System.zip`.
2. Open the extracted `Book_Library_Management_System` folder in VS Code.
3. Open the VS Code terminal (**Terminal → New Terminal**).

## 2. Create and activate a virtual environment (recommended)

### Windows PowerShell

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, you can use Command Prompt instead:

```cmd
.venv\\Scripts\\activate.bat
```

## 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Run the API

```bash
python -m uvicorn main:app --reload
```

The server will run at:

- API base URL: http://127.0.0.1:8000
- Interactive Swagger documentation: http://127.0.0.1:8000/docs

Press **Ctrl + C** in the terminal to stop the server.

## Required endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/books` | Return all books |
| GET | `/books/{book_id}` | Return one book by ID |
| POST | `/create_books` | Add a new book |
| GET | `/books/sort` | Sort by pages or rating |

### Sorting examples

- `/books/sort` — rating, descending (defaults)
- `/books/sort?sort_by=pages&order=asc`
- `/books/sort?sort_by=rating&order=desc`
- `/books/sort?sort_by=rating&order=asc`

Allowed `sort_by` values: `pages`, `rating`.

Allowed `order` values: `asc`, `desc`.

### Example POST request body

Choose **POST /create_books** in `/docs` and use:

```json
{
  "book_id": 4,
  "title": "Atomic Habits",
  "author": "James Clear",
  "genre": "biography",
  "pages": 320,
  "rating": 4.9
}
```

Allowed genres: `fiction`, `science`, `history`, `biography`.

## Important notes

- The app reads `books.json` when it starts.
- New books are appended to an in-memory Python list.
- This project intentionally does not write new books back to `books.json`.
  Therefore, books added through POST are lost when the server restarts.
- Duplicate book IDs are rejected with HTTP 409.
- A missing book returns HTTP 404.
- Invalid sort parameters return HTTP 400.
- The `/books/sort` route is declared before `/books/{book_id}` so that
  FastAPI does not try to interpret the word `sort` as an integer book ID.
"# Library-management" 
