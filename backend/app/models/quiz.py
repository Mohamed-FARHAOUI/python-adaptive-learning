from ..extensions import db


class Quiz(db.Model):
    __tablename__ = "quizzes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    topic_id = db.Column(db.Integer, db.ForeignKey("topics.id"))  # empty = initial assessment

    questions = db.relationship("Question", cascade="all, delete-orphan",
                                order_by="Question.id")