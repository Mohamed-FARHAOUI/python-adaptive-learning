from app.assessment.services import grade_quiz
from app.extensions import db
from app.models import Attempt, Question, Quiz, User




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



def test_submit_quiz(app, client):
    db.create_all()
    user = User(username="test", email="test@example.com")
    user.set_password("secret123")
    other = User(username="other", email="other@example.com", password_hash="x")
    quiz = Quiz(title="Basics", questions=[
        Question(text="2 + 2?", choices=["4", "5"], correct_index=0)])
    db.session.add_all([user, other, quiz])
    db.session.commit()

    client.post("/auth/login",
                data={"email": "test@example.com", "password": "secret123"})
    field = f"q{quiz.questions[0].id}"
    assert client.post(f"/quizzes/{quiz.id}", data={field: "0"}).status_code == 302
    assert db.session.scalar(db.select(Attempt)).score == 100

    theirs = Attempt(user_id=other.id, quiz_id=quiz.id, score=0)
    db.session.add(theirs)
    db.session.commit()
    assert client.get(f"/quizzes/result/{theirs.id}").status_code == 404


def test_quiz_list_requires_login(client):
    assert client.get("/quizzes/list").status_code == 302