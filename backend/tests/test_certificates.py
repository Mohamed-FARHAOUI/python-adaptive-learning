from app.extensions import db
from app.models import Lesson, Progress, Topic, User


def test_claim_certificate(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    topic = Topic(title="Variables", level="beginner",
                  lessons=[Lesson(title="One", content="a")])
    db.session.add_all([user, topic])
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    url = f"/certificates/topics/{topic.id}"
    assert client.post(url).status_code == 403  # not finished yet

    db.session.add(Progress(user_id=user.id, lesson_id=topic.lessons[0].id))
    db.session.commit()
    assert client.post(url).status_code == 302

    response = client.post(url, follow_redirects=True)
    assert response.data.startswith(b"%PDF")