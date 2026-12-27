from app.extensions import db
from app.models import Lesson, Topic


def test_topic_has_lessons(app):
    with app.app_context():
        db.create_all()
        topic = Topic(title="Variables", level="beginner")
        topic.lessons.append(Lesson(title="Intro", content="x = 1"))
        db.session.add(topic)
        db.session.commit()
        assert topic.lessons[0].topic_id == topic.id

def test_lessons_require_login(client):
    assert client.get("/lessons/").status_code == 302