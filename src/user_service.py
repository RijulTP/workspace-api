from src.validators import is_valid_email


def create_user(name: str, email: str):
    if not name:
        raise ValueError("Name is required")

    if not is_valid_email(email):
        raise ValueError("Invalid email")

    return {
        "name": name,
        "email": email,
    }


def update_email(user: dict, new_email: str):
    if not is_valid_email(new_email):
        raise ValueError("Invalid email")

    user["email"] = new_email
    return user