import time
import random

class Book:

    def __init__(self, book_id, title, author, year, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.status = status

    def __str__(self):
        return (
            f"| ID: {self.book_id:<4} | Title: {self.title:<30} | Author: {self.author:<20} "
            f"| Year: {self.year:<4} | Status: {self.status:<10} |"
        )

class BookNode:

    def __init__(self, book):
        self.book = book
        self.next = None

class BookCatalogList:

    def __init__(self):
        self.head = None

    def add_book(self, book):

        new_node = BookNode(book)
        new_node.next = self.head
        self.head = new_node

    def search(self, book_id):

        current = self.head
        while current:
            if current.book.book_id == book_id:
                return current.book
            current = current.next
        return None

    def get_all_books(self):

        books = []
        current = self.head
        while current:
            books.append(current.book)
            current = current.next
        return books



class RecentTransactionList:

    def __init__(self):
        self.head = None
        self.count = 0

    def add_transaction(self, book):

        new_node = BookNode(book)
        new_node.next = self.head
        self.head = new_node
        self.count += 1
        if self.count > 10:
            self.remove_oldest()

    def remove_oldest(self):
        if not self.head or not self.head.next:
            self.head = None
            self.count = max(0, self.count - 1)
            return

        current = self.head
        while current.next.next:
            current = current.next
        current.next = None
        self.count -= 1

    def display(self):
        if not self.head:
            print("   (No recent transactions recorded.)")
            return

        current = self.head
        index = 1
        while current:
            print(f"   {index}. Added Book: ID {current.book.book_id}, Title '{current.book.title}'")
            current = current.next
            index += 1


def merge_sort(books, key='title'):
    if len(books) <= 1:
        return books

    mid = len(books) // 2
    left = books[:mid]
    right = books[mid:]

    left = merge_sort(left, key)
    right = merge_sort(right, key)

    return _merge(left, right, key)


def _merge(left, right, key):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if getattr(left[i], key) < getattr(right[j], key):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


class LibraryManager:

    def __init__(self):
        self.catalog = BookCatalogList()
        self.transactions = RecentTransactionList()
        self.next_id = 1001
        self.initial_books()

    def _generate_id(self):
        book_id = self.next_id
        self.next_id += 1
        return book_id

    def initial_books(self):
        initial_books = [
            ("The Great Gatsby", "F. Scott Fitzgerald", 1925),
            ("1984", "George Orwell", 1949),
            ("To Kill a Mockingbird", "Harper Lee", 1960),
            ("Pride and Prejudice", "Jane Austen", 1813),
            ("Moby Dick", "Herman Melville", 1851),
            ("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 1979),
        ]
        print("- Initializing Library Catalog -")
        for title, author, year in initial_books:
            book_id = self._generate_id()
            book = Book(book_id, title, author, year)
            self.catalog.add_book(book)
            self.transactions.add_transaction(book)
            print(f"Added: {title}")
        print("------------------------------------\n")

    def add_book(self):
        print("\n--- Add New Book ---")
        title = input("Enter Title: ").strip()
        author = input("Enter Author: ").strip()
        while True:
            try:
                year = int(input("Enter Year of Publication: "))
                if 1000 <= year <= time.localtime().tm_year:
                    break
                else:
                    print("Invalid year. Please enter a valid year.")
            except ValueError:
                print("Invalid input. Please enter a number for the year.")

        book_id = self._generate_id()
        new_book = Book(book_id, title, author, year)

        self.catalog.add_book(new_book)
        self.transactions.add_transaction(new_book)

        print(f"\nSUCCESS: Book '{title}' added with ID {book_id}.")

    def find_book_by_id(self):
        print("\n--- Search Book by ID ---")
        try:
            book_id = int(input("Enter Book ID to search: "))
        except ValueError:
            print("Invalid input. Book ID must be a number.")
            return

        start_time = time.time()
        book = self.catalog.search(book_id)
        end_time = time.time()

        print(f"Search time: {end_time - start_time:.6f} seconds)")

        if book:
            print("\n- Book Found -")
            print(str(book))
        else:
            print(f"\nERROR: Book with ID {book_id} not found.")

    def display_sorted_catalog(self):
        print("\n- Generating Full Catalog Report -")

        all_books = self.catalog.get_all_books()
        if not all_books:
            print("The catalog is empty.")
            return

        print("Sorting options:")
        print("1. Sort by Title")
        print("2. Sort by Author")
        print("3. Sort by Year")

        sort_choice = input("Enter your choice (1-3): ")

        key = 'title'
        if sort_choice == '2':
            key = 'author'
        elif sort_choice == '3':
            key = 'year'

        start_time = time.time()
        sorted_books = merge_sort(all_books, key=key)
        end_time = time.time()

        print(
            f"\nCatalog sorted by {key.upper()} in {end_time - start_time:.6f} seconds (using Merge Sort, O(n log n)).")
        print(
            "-----------------------------------------------------------------------------------------------------------------------")
        for book in sorted_books:
            print(str(book))
        print(
            "-----------------------------------------------------------------------------------------------------------------------")

    def display_recent_transactions(self):
        print("\n--- Recent Book Additions ---")
        self.transactions.display()
        print("------------------------------------------")

    def run_menu(self):
        while True:
            print("\n=======================================================")
            print("  LIBRARY MANAGEMENT SYSTEM ")
            print("=======================================================")
            print("1. Add New Book (Linked List, O(1))")
            print("2. Search Book by ID ")
            print("3. View Sorted Catalog ")
            print("4. View Recent Transactions ")
            print("5. Exit")
            print("-------------------------------------------------------")

            choice = input("Enter your choice: ").strip()

            if choice == '1':
                self.add_book()
            elif choice == '2':
                self.find_book_by_id()
            elif choice == '3':
                self.display_sorted_catalog()
            elif choice == '4':
                self.display_recent_transactions()
            elif choice == '5':
                print("\nThank you for using the Library Management System.")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    manager = LibraryManager()
    manager.run_menu()
