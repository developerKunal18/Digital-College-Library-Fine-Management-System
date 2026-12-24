from uuid import uuid4

from storage import load_data, save_data

PAYMENT_FILE = "fine_payments.json"


def get_payments():
    return load_data(PAYMENT_FILE)


def get_pending_fine(record_id):
    from circulation_manager import find_borrow_record

    record = find_borrow_record(record_id)

    if not record:
        raise ValueError("Borrow record not found.")

    if record["status"] != "Returned":
        raise ValueError("Fine can be paid only after book return.")

    paid = sum(
        p["amount"] for p in get_payments()
        if p["record_id"] == record_id.upper()
    )

    return round(max(0, record["fine_amount"] - paid), 2)


def pay_fine(record_id, amount, payment_method):
    from validators import validate_non_negative_amount
    from circulation_manager import find_borrow_record

    record = find_borrow_record(record_id)

    if not record:
        raise ValueError("Borrow record not found.")

    if record["status"] != "Returned":
        raise ValueError("Return the book before paying the fine.")

    amount = validate_non_negative_amount(amount, "Payment amount")

    if amount <= 0:
        raise ValueError("Payment amount must be greater than zero.")

    payment_method = payment_method.strip().title()

    if payment_method not in ["Cash", "UPI", "Card"]:
        raise ValueError("Choose Cash, UPI, or Card.")

    pending = get_pending_fine(record_id)

    if amount > pending:
        raise ValueError(
            f"Payment exceeds pending fine of ₹{pending:.2f}."
        )

    payments = get_payments()

    payment = {
        "payment_id": "PAY" + str(uuid4())[:6].upper(),
        "record_id": record_id.upper(),
        "amount": amount,
        "payment_method": payment_method
    }

    payments.append(payment)
    save_data(PAYMENT_FILE, payments)

    return payment


def get_fine_summary():
    payments = get_payments()

    total_paid = sum(p["amount"] for p in payments)

    from circulation_manager import get_borrow_records

    records = get_borrow_records()

    total_fines = sum(
        r["fine_amount"] for r in records
    )

    return {
        "total_fines": round(total_fines, 2),
        "total_paid": round(total_paid, 2),
        "pending_fines": round(total_fines - total_paid, 2)
    }
