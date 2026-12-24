from uuid import uuid4

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_positive_integer
)

BOOK_FILE = "books.json"


def get_books():
    return load_data(BOOK_FILE)


def find_book(book_id):
    for book in get_books():

        if book["book_id"] == book_id.upper():
            return book

    return None


def add_book(title, author, isbn, category, quantity):
    books = get_books()

    isbn = validate_text(isbn, "ISBN")

    if any(b["isbn"] == isbn for b in books):
        raise ValueError("ISBN already exists.")

    quantity = validate_positive_integer(
        quantity, "Quantity"
    )

    book = {
        "book_id": "BK" + str(uuid4())[:6].upper(),
        "title": validate_text(title, "Book title"),
        "author": validate_text(author, "Author"),
        "isbn": isbn,
        "category": validate_text(category, "Category"),
        "total_quantity": quantity,
        "available_quantity": quantity,
        "active": True
    }

    books.append(book)
    save_data(BOOK_FILE, books)

    return book


def update_book(book_id, title=None, author=None,
                category=None, quantity=None):

    books = get_books()

    for book in books:

        if book["book_id"] != book_id.upper():
            continue

        if title is not None:
            book["title"] = validate_text(title, "Book title")

        if author is not None:
            book["author"] = validate_text(author, "Author")

        if category is not None:
            book["category"] = validate_text(category, "Category")

        if quantity is not None:
            new_quantity = validate_positive_integer(
                quantity, "Quantity"
            )

            issued = (
                book["total_quantity"]
                - book["available_quantity"]
            )

            if new_quantity < issued:
                raise ValueError(
                    "Total quantity cannot be less than issued copies."
                )

            book["total_quantity"] = new_quantity
            book["available_quantity"] = new_quantity - issued

        save_data(BOOK_FILE, books)
        return book

    raise ValueError("Book not found.")


def search_books(keyword):
    keyword = keyword.lower().strip()

    return [
        book for book in get_books()
        if keyword in book["title"].lower()
        or keyword in book["author"].lower()
        or keyword in book["category"].lower()
        or keyword in book["isbn"].lower()
    ]


def deactivate_book(book_id):
    books = get_books()

    for book in books:

        if book["book_id"] == book_id.upper():

            issued = (
                book["total_quantity"]
                - book["available_quantity"]
            )

            if issued > 0:
                raise ValueError(
                    "Cannot deactivate a book with issued copies."
                )

            book["active"] = False
            save_data(BOOK_FILE, books)
            return book

    raise ValueError("Book not found.")
