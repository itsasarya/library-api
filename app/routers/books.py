from fastapi import APIRouter, HTTPException
from app.service.library import library_service
from app.schemas.book import BookCreate, BookResponse, BookUpdate

book_router = APIRouter()


@book_router.get("/books", response_model=list[BookResponse])
def books():
    """
    Retrieve a list of all books.
    """
    return library_service.get_all_books()


@book_router.get("/books/search", response_model=list[BookResponse])
def search_books(query: str):
    """
    Search for books by title or author.
    """
    return library_service.search_book(query)


@book_router.post("/books", response_model=BookResponse)
def add_book(book: BookCreate):
    """
    Add a new book to the library.
    """
    try:
        return library_service.add_book(book)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))


@book_router.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: str, book_updates: BookUpdate):
    """
    Update an existing book's information.
    """
    try:
        return library_service.update_book(book_id=book_id, book_update=book_updates)

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@book_router.delete("/books/{book_id}")
def delete_book(book_id: str):
    """
    Delete a book from the library.
    """
    try:
        return library_service.delete_book(book_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@book_router.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: str):
    """
    Retrieve details of a specific book by its ID.
    """
    try:
        return library_service.get_book_by_id(str(book_id))
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))


@book_router.put("/books/{book_id}/borrow")
def borrow_book(book_id: str):
    """
    Borrow a book from the library.
    """
    try:
        return library_service.borrow_book(book_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@book_router.put("/books/{book_id}/return")
def return_book(book_id: str):
    """
    Return a borrowed book to the library.
    """
    try:
        return library_service.return_book(book_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(E))
