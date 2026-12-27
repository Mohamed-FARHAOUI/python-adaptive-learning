from app.extensions import db
from app.models import Lesson, Topic, User
from app.progress.services import get_summary


def test_complete_lesson(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    topic = Topic(title="Variables", level="beginner", lessons=[
        Lesson(title="One", content="a"), Lesson(title="Two", content="b")])
    db.session.add_all([user, topic])
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    url = f"/progress/lessons/{topic.lessons[0].id}/complete"
    client.post(url)
    client.post(url)  # a second click must not count twice

    assert get_summary(user)[0]["percent"] == 50