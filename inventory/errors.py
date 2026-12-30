
class InventoryError(Exception):
    """Base class for inventory errors."""


class BookNotFoundError(InventoryError):
    """Raised when a book is not found."""


class DuplicateBookError(InventoryError):
    """Raised when a duplicate book is added."""


class InvalidPriceError(InventoryError):
    """Raised when price or discount is invalid."""
