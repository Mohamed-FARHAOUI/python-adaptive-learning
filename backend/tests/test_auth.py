from app.models import User


def test_password_hashing(app):
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    assert user.password_hash != "secret123"
    assert user.check_password("secret123")
    assert not user.check_password("wrong")