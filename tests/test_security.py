from app.core.security import hash_password, verify_password 


def test_password_is_hashed():
    password = "StrongPass123!"
    hashed = hash_password(password)

    assert hashed != password  




def test_password_verification():
    password = "StrongPass123!"
    hashed = hash_password(password)

    assert verify_password(password, hashed) is True 


def test_wrong_password_is_rejected():
    hashed = hash_password("StrongPass123!")

    assert verify_password("WrongPassword123!", hashed) is False


