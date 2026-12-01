import pytest
@pytest.fixture
def alice():
    return{"id":1, "name": "Alice", "email": "alice@example.com"}
def test_user_has_email(alice):
    assert "@" in alice["email"]
def test_user_id_is_int(alice):
    assert isinstance(alice["id"], int)
@pytest.fixture(scope="session")
#def db_connection():
def get_discount(age, is_member):
    if age >=65:
        return 0.15
    if is_member:
        return 0.10
    if age<18:
        return 0.05
    return 0.0
@pytest.mark.parametrize(
    "age, is_member, expected",
    [
        (70, False, 0.15),
        (30, True, 0.10),
        (16, False, 0.05),
        (25, False, 0.0),
        (65, True, 0.15),
    ],
)
def test_get_discount(age, is_member, expected):
    assert get_discount(age, is_member)==expected