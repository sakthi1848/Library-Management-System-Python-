"""Menu-driven Library Management System in Python."""


def find_book(collection, title):
    """Return matching book title (case-insensitive) or None."""
    target = title.strip().lower()
    for book in collection:
        if book.lower() == target:
            return book
    return None


def main():
    books = []
    issued_books = []

    while True:
        print("\n1.Add  2.Display  3.Issue  4.Return  5.Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter Book Name: ").strip()
            if not name:
                print("Book name cannot be empty")
            elif find_book(books, name):
                print("Book already exists in library")
            else:
                books.append(name)
                print("Book added")

        elif choice == "2":
            print("Books:", books)

        elif choice == "3":
            name = input("Enter Book Name to issue: ").strip()
            match = find_book(books, name)
            if match:
                books.remove(match)
                issued_books.append(match)
                print("Book issued")
            else:
                print("Book not found")

        elif choice == "4":
            name = input("Enter Book Name to return: ").strip()
            if not name:
                print("Book name cannot be empty")
                continue
            match = find_book(issued_books, name)
            if match:
                issued_books.remove(match)
                books.append(match)
                print("Book returned")
            elif find_book(books, name):
                print("Book is already in library")
            else:
                books.append(name)
                print("Book returned")

        elif choice == "5":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
