from app.extensions import db
from app.models import Attempt, Lesson, Quiz, Topic, User

def test_new_student_is_beginner(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    db.session.add(user)
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    assert client.get("/api/recommendations").get_json()["level"] == "beginner"


def test_weak_topic_is_reported(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    topic = Topic(title="Variables", level="beginner",
                  lessons=[Lesson(title="One", content="a")])
    db.session.add_all([user, topic])
    db.session.commit()
    quiz = Quiz(title="Variables test", topic_id=topic.id)
    db.session.add(quiz)
    db.session.commit()
    db.session.add(Attempt(user_id=user.id, quiz_id=quiz.id, score=50))
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    data = client.get("/api/recommendations").get_json()
    assert data["weak_topics"][0]["topic"] == "Variables"