
from tabulate import tabulate

from inventory.data import BOOKS
from inventory.errors import InventoryError
from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre
)
from inventory.storage import save_books, load_books


def display_books(books: list[dict]) -> None:
    """Display books in table format."""
    rows = [
        [
            book["id"],
            book["title"],
            book["author"],
            book["genre"],
            book["price"],
            book["in_stock"]
        ]
        for book in books
    ]

    print(tabulate(
        rows,
        headers=["ID", "Title", "Author", "Genre", "Price", "Stock"],
        tablefmt="grid"
    ))


def main() -> None:
    """Run the Books Inventory Manager."""
    books = load_books()

    try:
        while True:
            print("\n===== Books Inventory =====")
            print("1. List books        5. Price stats")
            print("2. Get book by id    6. Group by genre")
            print("3. Search by title   7. Save to file")
            print("4. Add a book        8. Exit")

            choice = input("Choose an option: ")

            try:
                if choice == "1":
                    display_books(list_books(books, limit=10))

                elif choice == "2":
                    book_id = int(input("Enter book id: "))
                    book = get_book(books, book_id)
                    display_books([book])

                elif choice == "3":
                    query = input("Enter book title: ")
                    results = search_books(books, query)
                    display_books(results)

                elif choice == "4":
                    title = input("Title: ")
                    author = input("Author: ")
                    genre = input("Genre: ")
                    price = float(input("Price: "))

                    book = add_book(
                        books,
                        title=title,
                        author=author,
                        genre=genre,
                        price=price
                    )

                    print("Book added successfully!")
                    display_books([book])

                elif choice == "5":
                    minimum, maximum, average = price_stats(books)

                    print(tabulate(
                        [
                            ["Minimum", minimum],
                            ["Maximum", maximum],
                            ["Average", round(average, 2)]
                        ],
                        headers=["Statistic", "Value"],
                        tablefmt="grid"
                    ))

                elif choice == "6":
                    grouped = group_by_genre(books)

                    for genre, titles in grouped.items():
                        print(f"\n{genre}:")
                        for title in titles:
                            print(" -", title)

                elif choice == "7":
                    try:
                        save_books(books)
                    except OSError as error:
                        print(f"Storage error: {error}")
                    else:
                        print("Books saved successfully!")
                    finally:
                        print("Storage operation finished.")

                elif choice == "8":
                    print("Exiting Books Inventory Manager.")
                    break

                else:
                    print("Please select a valid option.")

            except ValueError:
                print("Please enter a valid number.")

            except InventoryError as error:
                print(f"Error: {error}")

            except Exception as error:
                print(f"Something went wrong: {error}")

    finally:
        print("Session ended.")


if __name__ == "__main__":
    main()
