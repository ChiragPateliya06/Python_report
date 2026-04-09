# models.py
from datetime import date


class Book:
    def __init__(self, book_id: str, title: str, author: str, year: int, available: bool = True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.available = available

    def mark_borrowed(self):
        self.available = False

    def mark_returned(self):
        self.available = True

    def to_csv_row(self):
        return [self.book_id, self.title, self.author, str(self.year), str(self.available)]

    def to_text(self):
        return f"Book: {self.book_id}|{self.title}|{self.author}|{self.year}|{self.available}"

    @staticmethod
    def from_csv_row(row):
        book_id, title, author, year, available = row
        return Book(book_id, title, author, int(year), available == "True")

    @staticmethod
    def from_text(line):
        parts = line.split(": ")[1].split("|")
        book_id, title, author, year, available = parts
        return Book(book_id, title, author, int(year), available == "True")


class Member:
    def __init__(self, member_id: str, name: str, email: str):
        self.member_id = member_id
        self.name = name
        self.email = email

    def to_csv_row(self):
        return [self.member_id, self.name, self.email]

    def to_text(self):
        return f"Member: {self.member_id}|{self.name}|{self.email}"

    @staticmethod
    def from_csv_row(row):
        member_id, name, email = row
        return Member(member_id, name, email)

    @staticmethod
    def from_text(line):
        parts = line.split(": ")[1].split("|")
        member_id, name, email = parts
        return Member(member_id, name, email)


class Loan:
    def __init__(self, loan_id: str, book_id: str, member_id: str, loan_date: str, returned: bool = False):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.loan_date = loan_date
        self.returned = returned

    def mark_returned(self):
        self.returned = True

    def to_csv_row(self):
        return [self.loan_id, self.book_id, self.member_id, self.loan_date, str(self.returned)]

    def to_text(self):
        return f"Loan: {self.loan_id}|{self.book_id}|{self.member_id}|{self.loan_date}|{self.returned}"

    @staticmethod
    def from_csv_row(row):
        loan_id, book_id, member_id, loan_date, returned = row
        return Loan(loan_id, book_id, member_id, loan_date, returned == "True")

    @staticmethod
    def from_text(line):
        parts = line.split(": ")[1].split("|")
        loan_id, book_id, member_id, loan_date, returned = parts
        return Loan(loan_id, book_id, member_id, loan_date, returned == "True")


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = {}

    # ---- Book methods ----
    def add_book(self, book: Book):
        if book.book_id in self.books:
            raise ValueError("Book ID already exists.")
        self.books[book.book_id] = book

    def find_book(self, book_id: str):
        return self.books.get(book_id)

    def list_books(self):
        return list(self.books.values())

    def remove_book(self, book_id: str):
        if book_id not in self.books:
            raise ValueError("Book not found.")
        del self.books[book_id]

    # ---- Member methods ----
    def add_member(self, member: Member):
        if member.member_id in self.members:
            raise ValueError("Member ID already exists.")
        self.members[member.member_id] = member

    def find_member(self, member_id: str):
        return self.members.get(member_id)

    def list_members(self):
        return list(self.members.values())

    def remove_member(self, member_id: str):
        if member_id not in self.members:
            raise ValueError("Member not found.")
        del self.members[member_id]

    # ---- Loan methods ----
    def create_loan(self, loan: Loan):
        if loan.loan_id in self.loans:
            raise ValueError("Loan ID already exists.")
        book = self.find_book(loan.book_id)
        member = self.find_member(loan.member_id)
        if book is None:
            raise ValueError("Book does not exist.")
        if member is None:
            raise ValueError("Member does not exist.")
        if not book.available:
            raise ValueError("Book is already on loan.")
        book.mark_borrowed()
        self.loans[loan.loan_id] = loan

    def return_loan(self, loan_id: str):
        loan = self.loans.get(loan_id)
        if loan is None:
            raise ValueError("Loan not found.")
        if loan.returned:
            raise ValueError("Loan already returned.")
        book = self.find_book(loan.book_id)
        if book:
            book.mark_returned()
        loan.mark_returned()

    def list_active_loans(self):
        return [loan for loan in self.loans.values() if not loan.returned]

    def list_all_loans(self):
        return list(self.loans.values())