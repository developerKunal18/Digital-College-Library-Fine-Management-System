# Digital College Library Fine Management System

A Python-based application for managing library members,
books, book borrowing, returns, overdue fines, and payments.

## Features

- Register library members.
- Manage book records.
- Search books by title, author, ISBN, and category.
- Track available book copies.
- Issue books to members.
- Record book returns.
- Calculate overdue fines automatically.
- Maintain fine payment history.
- Support partial fine payments.
- View member borrowing history.
- Generate overdue book reports.
- Export library records to CSV.

## Technologies Used

- Python 3
- JSON
- CSV
- UUID
- DateTime
- File Handling

## Default Settings

- Default borrowing period: 14 days.
- Default overdue fine: ₹5 per day.
- Maximum active borrowed books per member: 5.
- Fine calculation uses calendar days.

## Installation

Create a virtual environment:

    python -m venv venv

Activate on Windows:

    venv\Scripts\activate

Activate on Linux/macOS:

    source venv/bin/activate

Install requirements:

    pip install -r requirements.txt

## Run Application

    python main.py

## Application Workflow

1. Register a library member.
2. Add books to the library.
3. Issue a book using the member and book IDs.
4. Check the generated due date.
5. Return the book.
6. The application calculates the overdue fine.
7. Check the pending fine.
8. Record a fine payment.
9. Export borrowing and payment reports.

## Fine Calculation

Fine = Overdue Days × Fine Per Day

Example:

- Due date: 10 December
- Return date: 13 December
- Fine per day: ₹5
- Total fine: ₹15

## Reports

Reports are generated inside the reports folder:

- members_report.csv
- books_report.csv
- borrow_records_report.csv
- fine_payments_report.csv

## Data Storage

All records are stored in local JSON files.

The data directory is excluded from Git to protect
member and library records.

## Important Notes

- This is a command-line learning application.
- Fines are calculated using calendar days.
- Fine payment can be made in partial amounts.
- Payment methods are recorded only; no real payment
  gateway is integrated.
- The application does not implement user authentication.
- Each member can have up to five active borrowed books.

## Future Improvements

- Add Tkinter graphical interface.
- Build a Django web application.
- Add librarian and student login.
- Add book reservation functionality.
- Add barcode scanning.
- Generate PDF fine receipts.
- Add email reminders for overdue books.
- Add monthly library analytics.

