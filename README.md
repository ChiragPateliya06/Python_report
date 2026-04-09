# Python_report
Project Overview
This Library Management System is a simple, menu‑driven Python application designed to manage books, members, and borrowing records. It demonstrates core programming concepts such as object‑oriented design, file handling, exception management, and modular programming.
The system allows users to:
• 	Add and list books
• 	Add and list members
• 	Create and return loans
• 	View active loans
• 	Save and load data using CSV files
• 	Log actions in a text file

Project Structure
library_system/
│
├── models.py          # Class definitions (Book, Member, Loan, Library)
├── storage.py         # CSV file loading and saving
├── logger.py          # Text-based logging system
├── report.py          # Optional text report generator
├── main.py            # Menu-driven interface
│
└── data/
    ├── books.csv
    ├── members.csv
    ├── loans.csv
    └── library_log.txt

    Installation
1. Clone the Repository
git clone https://github.com/ChiragPateliya06/Python_report.git
cd library-management-system

2. Ensure Python 3 is Installed
Check your version:
python3 --version

3. Run the Program
python main.py

4. Storage:
CSV Files
The system stores structured data in:
• 	Books.csv
• 	members.csv
• 	loans.csv
Each class includes methods to convert objects to and from CSV rows.
Text Log File
 records:
• 	Added books
• 	Added members
• 	Created loans
• 	Returned loans
• 	Errors
