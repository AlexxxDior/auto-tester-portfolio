import pytest
from pydantic import ValidationError
from app.schemas import User


@pytest.fixture
def user_data():
    return {"email": "tom@mail.com", "password": "123321Qwe"}


def test_user_login_success(user_data):
    user = User(**user_data)
    assert user.email == user_data['email']
    assert user.password == user_data['password']


@pytest.mark.parametrize("email, password, expected_field", [
    ("tom-mail", "12345678", "email"),
    ("tom@mail.com", "12", "password"),
    ("tom@mail.com", "1" * 21, "password"),
    ("", "12345678", "email"),
    ("tom@mail.com", "", "password"),
    ("tom@mail.com", "пароль123", "password"),
    ("tom@mail.com", "pass word", "password"),
])
def test_user_login_validation(email, password, expected_field):
    with pytest.raises(ValidationError) as excinfo:
        User(email=email, password=password)
    
    errors = excinfo.value.errors()
    field_err_exists = any(err['loc'] == (expected_field,) for err in errors)
    
    assert field_err_exists, f"Ошибка в поле {expected_field} не найдена!"
