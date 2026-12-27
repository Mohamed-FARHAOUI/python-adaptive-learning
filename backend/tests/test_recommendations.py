from app.extensions import db
from app.models import User


def test_new_student_is_beginner(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    db.session.add(user)
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    assert client.get("/api/recommendations").get_json()["level"] == "beginner"