from app.assessment.services import grade_quiz
from app.extensions import db
from app.models import Question, Quiz, User


def test_grade_quiz(app):
    with app.app_context():
        db.create_all()
        user = User(username="test", email="test@example.com", password_hash="x")
        quiz = Quiz(title="Basics", questions=[
            Question(text="2 + 2?", choices=["4", "5"], correct_index=0),
            Question(text="Type of 'a'?", choices=["int", "str"], correct_index=1),
        ])
        db.session.add_all([user, quiz])
        db.session.commit()

        first, second = quiz.questions
        attempt = grade_quiz(user, quiz, {first.id: 0, second.id: 0})
        assert attempt.score == 50