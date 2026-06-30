def is_valid_email(email: str) -> bool:
    email = email.strip().lower()

    if "@" not in email:
        return False

    local, _, domain = email.partition("@")

    if not local or not domain:
        return False

    if "." not in domain:
        return False

    if ".." in email:
        return False

    return True