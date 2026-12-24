import csv
from pathlib import Path

from member_manager import get_members
from book_manager import get_books
from circulation_manager import get_borrow_records
from fine_manager import get_payments

REPORT_DIR = Path(__file__).resolve().parent / "reports"
REPORT_DIR.mkdir(exist_ok=True)


def export_members():
    path = REPORT_DIR / "members_report.csv"

    fields = [
        "member_id",
        "name",
        "roll_number",
        "department",
        "email",
        "active"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_members())

    return path


def export_books():
    path = REPORT_DIR / "books_report.csv"

    fields = [
        "book_id",
        "title",
        "author",
        "isbn",
        "category",
        "total_quantity",
        "available_quantity",
        "active"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_books())

    return path


def export_borrow_records():
    path = REPORT_DIR / "borrow_records_report.csv"

    fields = [
        "record_id",
        "member_id",
        "book_id",
        "issue_date",
        "due_date",
        "return_date",
        "status",
        "fine_amount"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_borrow_records())

    return path


def export_fine_payments():
    path = REPORT_DIR / "fine_payments_report.csv"

    fields = [
        "payment_id",
        "record_id",
        "amount",
        "payment_method"
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(get_payments())

    return path
