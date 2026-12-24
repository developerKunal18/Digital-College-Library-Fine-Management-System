from member_manager import (
    add_member,
    get_members,
    deactivate_member
)

from book_manager import (
    add_book,
    get_books,
    update_book,
    search_books,
    deactivate_book
)

from circulation_manager import (
    issue_book,
    return_book,
    get_borrow_records,
    get_member_history,
    get_overdue_records
)

from fine_manager import (
    pay_fine,
    get_pending_fine,
    get_fine_summary
)

from report_manager import (
    export_members,
    export_books,
    export_borrow_records,
    export_fine_payments
)


def line():
    print("-" * 65)


def show_members():
    members = get_members()

    if not members:
        print("No members found.")
        return

    for member in members:
        line()
        print("Member ID :", member["member_id"])
        print("Name      :", member["name"])
        print("Roll No   :", member["roll_number"])
        print("Department:", member["department"])
        print("Email     :", member["email"])
        print("Active    :", member["active"])


def show_books(books):
    if not books:
        print("No books found.")
        return

    for book in books:
        line()
        print("Book ID   :", book["book_id"])
        print("Title     :", book["title"])
        print("Author    :", book["author"])
        print("ISBN      :", book["isbn"])
        print("Category  :", book["category"])
        print("Total     :", book["total_quantity"])
        print("Available :", book["available_quantity"])
        print("Active    :", book["active"])


def show_records(records):
    if not records:
        print("No borrowing records found.")
        return

    for record in records:
        line()
        print("Record ID :", record["record_id"])
        print("Member ID :", record["member_id"])
        print("Book ID   :", record["book_id"])
        print("Issue Date:", record["issue_date"])
        print("Due Date  :", record["due_date"])
        print("Return Date:", record["return_date"])
        print("Status    :", record["status"])
        print("Fine      : ₹", record["fine_amount"])


def main():

    while True:

        print("\n" + "=" * 65)
        print("       DIGITAL COLLEGE LIBRARY FINE MANAGEMENT SYSTEM")
        print("=" * 65)

        print("""
1. Add Member
2. View Members
3. Deactivate Member

4. Add Book
5. View Books
6. Search Books
7. Update Book
8. Deactivate Book

9. Issue Book
10. Return Book
11. View All Borrow Records
12. View Member History
13. View Overdue Books

14. Check Pending Fine
15. Pay Fine
16. View Fine Summary

17. Export Member Report
18. Export Book Report
19. Export Borrowing Report
20. Export Fine Payment Report

0. Exit
""")

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":

                member = add_member(
                    input("Member name: "),
                    input("Roll number: "),
                    input("Department: "),
                    input("Email: ")
                )

                print("Member registered!")
                print("Member ID:", member["member_id"])

            elif choice == "2":
                show_members()

            elif choice == "3":

                deactivate_member(input("Member ID: "))
                print("Member deactivated.")

            elif choice == "4":

                book = add_book(
                    input("Book title: "),
                    input("Author: "),
                    input("ISBN: "),
                    input("Category: "),
                    input("Quantity: ")
                )

                print("Book added!")
                print("Book ID:", book["book_id"])

            elif choice == "5":
                show_books(get_books())

            elif choice == "6":

                keyword = input("Search keyword: ")
                show_books(search_books(keyword))

            elif choice == "7":

                book_id = input("Book ID: ")

                print("Leave blank to keep existing value.")

                book = update_book(
                    book_id,
                    title=input("New title: ") or None,
                    author=input("New author: ") or None,
                    category=input("New category: ") or None,
                    quantity=input("New total quantity: ") or None
                )

                print("Book updated:", book["title"])

            elif choice == "8":

                deactivate_book(input("Book ID: "))
                print("Book deactivated.")

            elif choice == "9":

                record = issue_book(
                    input("Member ID: "),
                    input("Book ID: "),
                    input("Loan days (blank for 14): ") or 14
                )

                print("Book issued successfully!")
                print("Borrow Record ID:", record["record_id"])
                print("Due Date:", record["due_date"])

            elif choice == "10":

                record = return_book(input("Borrow Record ID: "))

                print("Book returned successfully!")
                print("Calculated Fine: ₹", record["fine_amount"])

            elif choice == "11":
                show_records(get_borrow_records())

            elif choice == "12":

                show_records(
                    get_member_history(input("Member ID: "))
                )

            elif choice == "13":
                show_records(get_overdue_records())

            elif choice == "14":

                record_id = input("Borrow Record ID: ")
                pending = get_pending_fine(record_id)

                print(f"Pending Fine: ₹{pending:.2f}")

            elif choice == "15":

                payment = pay_fine(
                    input("Borrow Record ID: "),
                    input("Payment amount: "),
                    input("Payment method (Cash/UPI/Card): ")
                )

                print("Payment recorded!")
                print("Payment ID:", payment["payment_id"])

            elif choice == "16":

                summary = get_fine_summary()

                line()

                for key, value in summary.items():
                    print(f"{key.replace('_', ' ').title()}: ₹{value:.2f}")

                line()

            elif choice == "17":
                print("Report:", export_members())

            elif choice == "18":
                print("Report:", export_books())

            elif choice == "19":
                print("Report:", export_borrow_records())

            elif choice == "20":
                print("Report:", export_fine_payments())

            elif choice == "0":

                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice.")

        except (ValueError, KeyError) as error:
            print("Error:", error)

        except OSError as error:
            print("File operation failed:", error)


if __name__ == "__main__":
    main()
