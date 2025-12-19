# FastAPI Books API & Frontend

This project is a simple but powerful **Library Manager** built with **FastAPI** (Backend) and **Vanilla JS/CSS** (Frontend). It allows users to perform CRUD operations on a collection of books with a premium, dark-themed user interface.

## Project Structure

```text
.
├── books.py          # FastAPI Backend (Logic, Models, & API)
├── static/           # Frontend Assets
│   ├── index.html    # UI Structure
│   ├── style.css     # Premium Styling
│   └── app.js        # Frontend Logic & API Integration
└── README.md         # Documentation
```

## Backend Documentation (`books.py`)

The backend is built with FastAPI and uses Pydantic for data validation and Starlette for status codes.

### 1. Domain & Data Models
- **`Book` Class**: The core object representing a book in the system.
- **`BookRequest` (Pydantic)**: Handles incoming data validation. It ensures:
    - `title` is at least 3 characters.
    - `author` is at least 2 characters.
    - `rating` is between 1 and 5.
    - `published_date` is between 1800 and 2030.
- **`BookResponse` (Pydantic)**: Defines the structure of data sent back to the client.

### 2. API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/books` | Retrieve all books in the collection. |
| `GET` | `/books/{id}` | Retrieve a specific book by its unique ID. |
| `GET` | `/books/by-year` | Filter books by their publication year using a query parameter. |
| `POST` | `/books` | Create a new book entry. |
| `PUT` | `/books/{id}` | Update an existing book's details. |
| `DELETE` | `/books/{id}` | Remove a book from the collection. |

### 3. Key Features

#### 🛡️ CORS Middleware
To allow the frontend (even if served from a different origin) to talk to the backend, `CORSMiddleware` is configured to allow all origins, methods, and headers.

#### 📁 Static File Serving
The `/static` directory is mounted at the root (`/`). 
> [!IMPORTANT]
> The static mount is placed **after** the API routes in the code. This ensures that a request to `/books` hits the API endpoint instead of trying to find a file named `books` in the static folder.

#### 🔌 Auto-Port Selection
The server automatically finds a free port to avoid "Address already in use" errors. It uses the `socket` library to bind to port `0`, which tells the OS to assign any available port.

```python
def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        port = s.getsockname()[1]
    return port
```

## How to Get Started

1.  **Install Dependencies**:
    ```bash
    pip install fastapi uvicorn pydantic
    ```

2.  **Run the Server**:
    ```bash
    python3 books.py
    ```

3.  **Open the App**:
    Look at the terminal output for a message like `Starting server on http://127.0.0.1:XXXXX` and open that URL in your browser.

4.  **Interactive API Docs**:
    Append `/docs` to the URL to explore the interactive Swagger UI (e.g., `http://127.0.0.1:XXXXX/docs`).
