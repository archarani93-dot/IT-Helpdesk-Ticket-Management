import re

CATEGORIES = ["Hardware", "Software", "Network", "Account", "Other"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]
STATUSES = ["Open", "In Progress", "Waiting", "Resolved"]


def validate_required(value, field_name):
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field_name} cannot be blank.")
    return value


def validate_email(email):
    email = validate_required(email, "Email")
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if not re.fullmatch(pattern, email):
        raise ValueError("Invalid email format. Example: user@example.com")
    return email


def validate_choice(value, allowed, field_name):
    value = validate_required(value, field_name)
    for option in allowed:
        if value.casefold() == option.casefold():
            return option
    raise ValueError(f"Invalid {field_name}. Choose: {', '.join(allowed)}")
