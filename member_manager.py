from uuid import uuid4

from storage import load_data, save_data
from validators import validate_text

MEMBER_FILE = "members.json"


def get_members():
    return load_data(MEMBER_FILE)


def find_member(member_id):
    for member in get_members():

        if member["member_id"] == member_id.upper():
            return member

    return None


def add_member(name, roll_number, department, email):
    members = get_members()

    roll_number = validate_text(
        roll_number, "Roll number"
    ).upper()

    email = validate_text(email, "Email").lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Invalid email address.")

    if any(m["roll_number"] == roll_number for m in members):
        raise ValueError("Roll number already exists.")

    if any(m["email"] == email for m in members):
        raise ValueError("Email already exists.")

    member = {
        "member_id": "MEM" + str(uuid4())[:6].upper(),
        "name": validate_text(name, "Member name"),
        "roll_number": roll_number,
        "department": validate_text(department, "Department"),
        "email": email,
        "active": True
    }

    members.append(member)
    save_data(MEMBER_FILE, members)

    return member


def deactivate_member(member_id):
    members = get_members()

    for member in members:

        if member["member_id"] == member_id.upper():
            member["active"] = False
            save_data(MEMBER_FILE, members)
            return member

    raise ValueError("Member not found.")
