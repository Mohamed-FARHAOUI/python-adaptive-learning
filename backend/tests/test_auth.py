from app.models import User
from app.extensions import db


def test_password_hashing(app):
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    assert user.password_hash != "secret123"
    assert user.check_password("secret123")
    assert not user.check_password("wrong")




def test_register_and_login(app, client):
    db.create_all()
    data = {"username": "test", "email": "test@example.com",
            "password": "secret123", "confirm": "secret123"}
    assert client.post("/auth/register", data=data).status_code == 302
    client.post("/auth/login",
                data={"email": data["email"], "password": data["password"]})
    assert b"Hello, test" in client.get("/").data