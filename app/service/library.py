from app.schemas.book import BookCreate, BookResponse, BookUpdate
from uuid import uuid4


class LibraryService:
    def __init__(self):
        self.library_books: list[BookResponse] = []

    def add_book(self, book: BookCreate) -> BookResponse:
        """
        Add a new book to the library.
        """
        if any(existing_book.isbn == book.isbn for existing_book in self.library_books):
            raise ValueError("A book with the same ISBN already exists.")

        new_book = BookResponse(
            id=str(uuid4()),
            title=book.title,
            author=book.author,
            isbn=book.isbn,
            quantity=book.quantity,
        )
        self.library_books.append(new_book)

        return new_book

    def get_all_books(self) -> list[BookResponse]:
        """
        Retrieve a list of all books in the library.
        """
        return self.library_books

    def get_book_by_id(self, book_id: str) -> BookResponse:
        """
        Retrieve a book by its ID.
        """
        for book in self.library_books:
            if book.id == book_id:
                return book
        raise ValueError("Book not found.")

    def delete_book(self, book_id: str):
        """
        Deletes a book from the library
        """
        book = self.get_book_by_id(book_id)
        self.library_books.remove(book)

    def update_book(self, book_id: str, book_update: BookUpdate) -> BookResponse:
        """
        Update the provided fields of an existing book.
        Fields that are None are left unchanged.
        """
        book = self.get_book_by_id(book_id)
        if book_update.title is not None:
            book.title = book_update.title
        if book_update.author is not None:
            book.author = book_update.author
        if book_update.quantity is not None:
            book.quantity = book_update.quantity
        return book

    def borrow_book(self, book_id: str) -> BookResponse:
        """
        Borrow a book if at least one copy is available.
        Decrements the available quantity by one.
        """
        book = self.get_book_by_id(book_id)
        if book.quantity > 0:
            book.quantity -= 1
            return book
        raise ValueError("No copies of this book are available for borrowing.")

    def return_book(self, book_id: str):
        """
        Return a borrowed book to the library.
        Increments the available quantity by one.
        """
        book = self.get_book_by_id(book_id)
        book.quantity += 1
        return book

    def search_book(self, query: str) -> list[BookResponse]:
        """
        Searches book by Title or Author.
        """
        query = query.lower()
        results = []
        for book in self.library_books:
            if query in book.title.lower() or query in book.author.lower():
                results.append(book)

        if not results:
            raise ValueError("No book found against the query")

        return results


library_service = LibraryService()
