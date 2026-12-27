from ..extensions import db


class Topic(db.Model):
    __tablename__ = "topics"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), unique=True, nullable=False)
    level = db.Column(db.String(20), nullable=False)  # beginner, intermediate, advanced
    position = db.Column(db.Integer, nullable=False, default=0)

    lessons = db.relationship("Lesson", back_populates="topic",
                              order_by="Lesson.position",
                              cascade="all, delete-orphan")