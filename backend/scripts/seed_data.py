from app import create_app
from app.extensions import db
from app.models import Lesson, Topic

app = create_app()

with app.app_context():
    if db.session.scalar(db.select(Topic)):
        print("Data already exists, nothing added.")
    else:
        topic = Topic(title="Variables", level="beginner", position=1)
        topic.lessons = [
            Lesson(title="What is a variable?", position=1,
                   content="A variable is a name for a value: age = 20"),
            Lesson(title="Basic types", position=2,
                   content="Python has int, float, str and bool."),
        ]
        db.session.add(topic)
        db.session.commit()
        print("Sample data added.")