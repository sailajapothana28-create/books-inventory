
from typing import Any

from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)

Book = dict[str, Any]
Books = list[Book]


def list_books(
    books: Books,
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5
) -> Books:
    """Filter and paginate books."""
    filtered = [
        book for book in books
        if (genre is None or book.get("genre") == genre)
        and (not in_stock_only or book.get("in_stock") is True)
    ]
    return filtered[skip:skip + limit]


def get_book(books: Books, book_id: int) -> Book:
    """Find a book using its ID."""
    for book in books:
        if book.get("id") == book_id:
            return book
    raise BookNotFoundError(f"Book {book_id} not found.")


def search_books(books: Books, query: str) -> Books:
    """Search book titles without case sensitivity."""
    if len(query.strip()) < 2:
        raise ValueError("Search must contain at least 2 characters.")

    return [
        book for book in books
        if query.lower() in str(book.get("title", "")).lower()
    ]


def add_book(
    books: Books,
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None
) -> Book:
    """Add a new book to inventory."""
    if price <= 0:
        raise InvalidPriceError("Price must be greater than 0.")

    for book in books:
        if (
            str(book.get("title", "")).lower() == title.lower()
            and str(book.get("author", "")).lower() == author.lower()
        ):
            raise DuplicateBookError(
                f"Book '{title}' by {author} already exists."
            )

    new_id = max(
        (int(book["id"]) for book in books),
        default=0
    ) + 1

    new_book: Book = {
        "id": new_id,
        "title": title,
        "author": author,
        "genre": genre,
        "price": price,
        "year": year,
        "in_stock": True,
        "tags": tags if tags is not None else [],
        "publisher": {},
        "discount": None
    }

    books.append(new_book)
    return new_book


def final_price(price: float, discount: float | None = None) -> float:
    """Calculate the final price after discount."""
    if price <= 0:
        raise InvalidPriceError("Price must be greater than 0.")

    if discount is not None and not 0 <= discount <= 100:
        raise InvalidPriceError("Discount must be between 0 and 100.")

    actual_discount = discount if discount is not None else 0
    return price - (price * actual_discount / 100)


def price_stats(books: Books) -> tuple[float, float, float]:
    """Calculate minimum, maximum and average prices."""
    if not books:
        raise ValueError("No books available.")

    prices = [float(book["price"]) for book in books]

    minimum = min(prices)
    maximum = max(prices)
    average = sum(prices) / len(prices)

    return minimum, maximum, average


def group_by_genre(books: Books) -> dict[str, list[str]]:
    """Group book titles by genre."""
    grouped: dict[str, list[str]] = {}

    for book in books:
        genre = str(book.get("genre", "Unknown"))
        title = str(book.get("title", "Unknown"))

        if genre not in grouped:
            grouped[genre] = []

        grouped[genre].append(title)

    return grouped


def unique_genres(books: Books) -> list[str]:
    """Return sorted unique genres."""
    genres = {
        str(book.get("genre", "Unknown"))
        for book in books
    }
    return sorted(genres)
