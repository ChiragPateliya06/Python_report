# main.py
from datetime import date
from models import Book, Member, Loan
from storage import load_library, save_library


def print_menu():
    print("\n=== Library Management System ===")
    print("1. Add book")
    print("2. List books")
    print("3. Add member")
    print("4. List members")
    print("5. Create loan")
    print("6. Return loan")
    print("7. List active loans")
    print("0. Exit")


def handle_add_book(lib):
    book_id = input("Book ID: ").strip()
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year_str = input("Year: ").strip()
    try:
        year = int(year_str)
        book = Book(book_id, title, author, year)
        lib.add_book(book)
        print("Book added.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list_books(lib):
    books = lib.list_books()
    if not books:
        print("No books in library.")
        return
    for b in books:
        status = "Available" if b.available else "On loan"
        print(f"{b.book_id} | {b.title} | {b.author} | {b.year} | {status}")


def handle_add_member(lib):
    member_id = input("Member ID: ").strip()
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    try:
        member = Member(member_id, name, email)
        lib.add_member(member)
        print("Member added.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list_members(lib):
    members = lib.list_members()
    if not members:
        print("No members.")
        return
    for m in members:
        print(f"{m.member_id} | {m.name} | {m.email}")


def handle_create_loan(lib):
    loan_id = input("Loan ID: ").strip()
    book_id = input("Book ID: ").strip()
    member_id = input("Member ID: ").strip()
    today = date.today().isoformat()
    loan = Loan(loan_id, book_id, member_id, today)
    try:
        lib.create_loan(loan)
        print("Loan created.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_return_loan(lib):
    loan_id = input("Loan ID to return: ").strip()
    try:
        lib.return_loan(loan_id)
        print("Loan returned.")
    except ValueError as e:
        print(f"Error: {e}")


def handle_list_active_loans(lib):
    loans = lib.list_active_loans()
    if not loans:
        print("No active loans.")
        return
    for l in loans:
        print(f"{l.loan_id} | Book: {l.book_id} | Member: {l.member_id} | Date: {l.loan_date}")


def main():
    lib = load_library()
    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            handle_add_book(lib)
        elif choice == "2":
            handle_list_books(lib)
        elif choice == "3":
            handle_add_member(lib)
        elif choice == "4":
            handle_list_members(lib)
        elif choice == "5":
            handle_create_loan(lib)
        elif choice == "6":
            handle_return_loan(lib)
        elif choice == "7":
            handle_list_active_loans(lib)
        elif choice == "0":
            save_library(lib)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()