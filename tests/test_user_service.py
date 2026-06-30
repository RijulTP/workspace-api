import pytest

from src.user_service import create_user, update_email


def test_create_user():
    user = create_user("Alice", "alice@example.com")

    assert user["name"] == "Alice"
    assert user["email"] == "alice@example.com"


def test_invalid_email():
    with pytest.raises(ValueError):
        create_user("Alice", "invalid-email")


def test_update_email():
    user = create_user("Alice", "alice@example.com")

    updated = update_email(user, "alice2@example.com")

    assert updated["email"] == "alice2@example.com"