from datetime import datetime


def validate_text(value, field_name):
    value = str(value).strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_positive_integer(value, field_name):
    try:
        number = int(value)

        if number <= 0:
            raise ValueError

        return number

    except (ValueError, TypeError):
        raise ValueError(f"{field_name} must be a positive integer.")


def validate_non_negative_amount(value, field_name):
    try:
        amount = float(value)

        if amount < 0:
            raise ValueError

        return round(amount, 2)

    except (ValueError, TypeError):
        raise ValueError(f"{field_name} cannot be negative.")


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()

    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")
