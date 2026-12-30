
import json
from typing import Any

from inventory.data import BOOKS
from inventory.errors import InventoryError
from inventory.services import Books


def save_books(
    books: Books,
    path: str = "books.json"
) -> None:
    """Save books into a JSON file."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)


def load_books(path: str = "books.json") -> Books:
    """Load books from a JSON file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data: Any = json.load(file)

    except FileNotFoundError:
        return [book.copy() for book in BOOKS]

    except json.JSONDecodeError as error:
        raise InventoryError(
            "books.json is corrupted"
        ) from error

    if not isinstance(data, list):
        raise InventoryError("Invalid books file format.")

    return data
