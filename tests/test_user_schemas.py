import pytest
from pydantic import ValidationError


from app.modules.users.schemas import UserCreate


def test_user_create_accepts_valid_data():
    user = UserCreate(
        first_name="Amir",
        last_name="Sayed",
        email="amir@example.com",
        password="StrongPass123!"
    )

    assert user.first_name == "Amir"
    assert str(user.email) == "amir@example.com"




def test_user_create_rejects_short_password():
    with pytest.raises(ValidationError):
        UserCreate(
            first_name="Amir",
            last_name="Sayed",
            email="amir@example.com",
            password="short"
        )  



def test_user_create_rejects_invalid_email():
    with pytest.raises(ValidationError):
        UserCreate(
            first_name="Amir",
            last_name="Sayed",
            email="invalid-email",
            password="StrongPass123!"
        )