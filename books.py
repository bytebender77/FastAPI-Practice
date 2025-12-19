from typing import Optional, List
from fastapi import FastAPI, Path, Query, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI(title="Books API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
# DOMAIN MODEL
# -------------------------
class Book:
    def __init__(
        self,
        id: int,
        title: str,
        author: str,
        description: str,
        rating: int,
        published_date: int
    ):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date


# -------------------------
# REQUEST MODEL (VALIDATION)
# -------------------------
class BookRequest(BaseModel):
    id: Optional[int] = Field(default=None, description="ID is generated automatically")
    title: str = Field(min_length=3)
    author: str = Field(min_length=2)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1800, lt=2031)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Atomic Habits",
                "author": "James Clear",
                "description": "A book about building good habits",
                "rating": 5,
                "published_date": 2018
            }
        }
    }


# -------------------------
# RESPONSE MODEL
# -------------------------
class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int


# -------------------------
# DATABASE (IN-MEMORY)
# -------------------------
BOOKS: List[Book] = [
    Book(1, "Clean Code", "Robert C. Martin", "Best practices for writing clean code", 5, 2008),
    Book(2, "Deep Learning", "Ian Goodfellow", "Foundations of deep learning", 5, 2016),
    Book(3, "Atomic Habits", "James Clear", "Build good habits and break bad ones", 5, 2018),
    Book(4, "The Pragmatic Programmer", "Andrew Hunt", "Programming best practices", 5, 1999),
    Book(5, "Rich Dad Poor Dad", "Robert Kiyosaki", "Financial education book", 4, 1997),
    Book(6, "Man's Search for Meaning", "Viktor Frankl", "Psychology & meaning of life", 5, 1946),
]


# -------------------------
# HELPER FUNCTION
# -------------------------
def get_next_book_id() -> int:
    return BOOKS[-1].id + 1 if BOOKS else 1


# -------------------------
# GET ALL BOOKS
# -------------------------
@app.get(
    "/books",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK
)
async def get_all_books():
    return BOOKS


# -------------------------
# GET BOOK BY ID
# -------------------------
@app.get(
    "/books/{book_id}",
    response_model=BookResponse,
    status_code=status.HTTP_200_OK
)
async def get_book_by_id(
    book_id: int = Path(gt=0, description="Book ID must be positive")
):
    for book in BOOKS:
        if book.id == book_id:
            return book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )


# -------------------------
# GET BOOKS BY YEAR (QUERY PARAM)
# -------------------------
@app.get(
    "/books/by-year",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK
)
async def get_books_by_year(
    year: int = Query(gt=1800, lt=2031)
):
    books_by_year = [book for book in BOOKS if book.published_date == year]
    return books_by_year


# -------------------------
# CREATE BOOK
# -------------------------
@app.post(
    "/books",
    status_code=status.HTTP_201_CREATED
)
async def create_book(book_request: BookRequest):
    new_book = Book(
        id=get_next_book_id(),
        **book_request.model_dump(exclude={"id"})
    )
    BOOKS.append(new_book)


# -------------------------
# UPDATE BOOK
# -------------------------
@app.put(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def update_book(
    book_id: int = Path(gt=0),
    book_request: BookRequest = ...
):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            updated_book = Book(
                id=book_id,
                **book_request.model_dump(exclude={"id"})
            )
            BOOKS[i] = updated_book
            return

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )


# -------------------------
# DELETE BOOK
# -------------------------
@app.delete(
    "/books/{book_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_book(book_id: int = Path(gt=0)):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            return

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )

app.mount("/", StaticFiles(directory="static", html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    import socket

    def get_free_port():
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(("", 0))
            s.listen(1)
            port = s.getsockname()[1]
        return port

    port = get_free_port()
    print(f"Starting server on http://127.0.0.1:{port}")
    uvicorn.run("books:app", host="127.0.0.1", port=port, reload=True)