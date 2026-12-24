from uuid import uuid4
from datetime import date, timedelta

from storage import load_data, save_data
from member_manager import find_member
from book_manager import get_books

from validators import (
    validate_date,
    validate_positive_integer
)

BORROW_FILE = "borrow_records.json"

DEFAULT_LOAN_DAYS = 14


def get_borrow_records():
    return load_data(BORROW_FILE)


def find_borrow_record(record_id):
    for record in get_borrow_records():

        if record["record_id"] == record_id.upper():
            return record

    return None


def issue_book(member_id, book_id, loan_days=DEFAULT_LOAN_DAYS):
    member = find_member(member_id)

    if not member:
        raise ValueError("Member not found.")

    if not member["active"]:
        raise ValueError("Inactive members cannot borrow books.")

    books = get_books()
    book = next(
        (
            b for b in books
            if b["book_id"] == book_id.upper()
        ),
        None
    )

    if not book:
        raise ValueError("Book not found.")

    if not book["active"]:
        raise ValueError("This book is inactive.")

    loan_days = validate_positive_integer(
        loan_days, "Loan period"
    )

    if book["available_quantity"] <= 0:
        raise ValueError("No copies available.")

    records = get_borrow_records()

    active_count = sum(
        1 for r in records
        if r["member_id"] == member_id.upper()
        and r["status"] == "Issued"
    )

    if active_count >= 5:
        raise ValueError("Member cannot borrow more than 5 books.")

    issue_date = date.today()
    due_date = issue_date + timedelta(days=loan_days)

    record = {
        "record_id": "BRW" + str(uuid4())[:6].upper(),
        "member_id": member_id.upper(),
        "book_id": book_id.upper(),
        "issue_date": issue_date.isoformat(),
        "due_date": due_date.isoformat(),
        "return_date": None,
        "status": "Issued",
        "fine_amount": 0.0
    }

    book["available_quantity"] -= 1

    save_data("books.json", books)

    records.append(record)
    save_data(BORROW_FILE, records)

    return record


def return_book(record_id, fine_per_day=5):
    records = get_borrow_records()
    books = get_books()

    for record in records:

        if record["record_id"] != record_id.upper():
            continue

        if record["status"] != "Issued":
            raise ValueError("This book has already been returned.")

        fine_per_day = float(fine_per_day)

        if fine_per_day < 0:
            raise ValueError("Fine rate cannot be negative.")

        today = date.today()
        due_date = validate_date(record["due_date"])

        overdue_days = max(0, (today - due_date).days)
        fine = round(overdue_days * fine_per_day, 2)

        book = next(
            (
                b for b in books
                if b["book_id"] == record["book_id"]
            ),
            None
        )

        if not book:
            raise ValueError("Associated book not found.")

        book["available_quantity"] += 1

        record["return_date"] = today.isoformat()
        record["status"] = "Returned"
        record["fine_amount"] = fine

        save_data("books.json", books)
        save_data(BORROW_FILE, records)

        return record

    raise ValueError("Borrow record not found.")


def get_member_history(member_id):
    return [
        r for r in get_borrow_records()
        if r["member_id"] == member_id.upper()
    ]


def get_overdue_records():
    today = date.today()

    return [
        r for r in get_borrow_records()
        if r["status"] == "Issued"
        and validate_date(r["due_date"]) < today
    ]
