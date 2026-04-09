# storage.py
import csv
import os
from models import Book, Member, Loan, Library


DATA_DIR = "data"
BOOKS_FILE = os.path.join(DATA_DIR, "books.txt")
MEMBERS_FILE = os.path.join(DATA_DIR, "members.txt")
LOANS_FILE = os.path.join(DATA_DIR, "loans.txt")
BOOKS_CSV = os.path.join(DATA_DIR, "books.csv")
MEMBERS_CSV = os.path.join(DATA_DIR, "members.csv")
LOANS_CSV = os.path.join(DATA_DIR, "loans.csv")


def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)


def load_library() -> Library:
    ensure_data_dir()
    lib = Library()

    # Load books
    try:
        with open(BOOKS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    book = Book.from_text(line)
                    lib.books[book.book_id] = book
    except FileNotFoundError:
        # First run: no file yet
        pass

    # Load members
    try:
        with open(MEMBERS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    member = Member.from_text(line)
                    lib.members[member.member_id] = member
    except FileNotFoundError:
        pass

    # Load loans
    try:
        with open(LOANS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    loan = Loan.from_text(line)
                    lib.loans[loan.loan_id] = loan
    except FileNotFoundError:
        pass

    return lib


def save_library(lib: Library):
    ensure_data_dir()

    with open(BOOKS_FILE, "w", encoding="utf-8") as f:
        for book in lib.list_books():
            f.write(book.to_text() + "\n")

    with open(MEMBERS_FILE, "w", encoding="utf-8") as f:
        for member in lib.list_members():
            f.write(member.to_text() + "\n")

    with open(LOANS_FILE, "w", encoding="utf-8") as f:
        for loan in lib.list_all_loans():
            f.write(loan.to_text() + "\n")

    # Also save to CSV
    with open(BOOKS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for book in lib.list_books():
            writer.writerow(book.to_csv_row())

    with open(MEMBERS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for member in lib.list_members():
            writer.writerow(member.to_csv_row())

    with open(LOANS_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for loan in lib.list_all_loans():
            writer.writerow(loan.to_csv_row())