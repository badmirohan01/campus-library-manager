from contextlib import redirect_stdout
from pathlib import Path

from models import Book, DVD, Magazine, Member


def main():
    output_path = Path(__file__).with_name("output.txt")

    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Today", 2, 15)
    dvd = DVD("The Matrix", 3, 136)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    with output_path.open("w", encoding="utf-8") as output_file:
        with redirect_stdout(output_file):
            print("LIBRARY MANAGER - RUN SUMMARY")
            print("=" * 60)

            print("\n1. ENCAPSULATION")
            try:
                print(book.__available)
            except AttributeError:
                print("  Direct access to book.__available: AttributeError (as expected)")
            print(f"  Availability via is_available(): {book.is_available()}")

            print("\n2. BORROWING AND RETURNING")
            try:
                alice.borrow(book)
                print(f"  SUCCESS: Alice borrowed {book.describe()}")
            except ValueError as error:
                print(f"  ERROR: Could not borrow book: {error}")

            try:
                bob.borrow(book)
                print(f"  SUCCESS: Bob borrowed {book.describe()}")
            except ValueError as error:
                print(f"  EXPECTED ERROR: Bob could not borrow the already-borrowed book: {error}")

            try:
                bob.borrow(magazine)
                print(f"  SUCCESS: Bob borrowed {magazine.describe()}")
            except ValueError as error:
                print(f"  ERROR: Could not borrow magazine: {error}")

            try:
                bob.borrow(dvd)
                print(f"  SUCCESS: Bob borrowed {dvd.describe()}")
            except ValueError as error:
                print(f"  EXPECTED ERROR: Bob reached his borrow limit: {error}")

            try:
                bob.return_item(book)
                print("  SUCCESS: Bob returned the book")
            except ValueError as error:
                print(f"  EXPECTED ERROR: Bob could not return a book he did not borrow: {error}")

            late_fee = alice.return_item(book, days_late=3)
            print(f"  SUCCESS: Alice returned the book 3 days late; fee: Rs {late_fee}")
            print(f"  Bob's borrowed titles: {', '.join(bob.borrowed_titles())}")

            print("\n3. POLYMORPHISM: LATE FEES FOR 3 DAYS")
            items = [book, magazine, dvd]
            for item in items:
                print(f"  {item.describe()}")
                print(f"    Late fee: Rs {item.late_fee(3)}")

            print("\n4. SHARED CLASS ATTRIBUTE")
            print(f"  Total library items created: {Book.total_items}")
            print("=" * 60)

    print(f"Output written to: {output_path}")


if __name__ == "__main__":
    main()
