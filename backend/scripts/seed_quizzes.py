from app import create_app
from app.extensions import db
from app.models import Question, Quiz, Topic

app = create_app()


def add_quiz(title, questions, topic_id=None):
    if db.session.scalar(db.select(Quiz).filter_by(title=title)):
        print(f"{title}: already exists")
        return
    quiz = Quiz(title=title, topic_id=topic_id, questions=[
        Question(text=text, choices=choices, correct_index=correct)
        for text, choices, correct in questions])
    db.session.add(quiz)
    db.session.commit()
    print(f"{title}: added with id {quiz.id}")


with app.app_context():
    add_quiz("Initial assessment", [
        ("What does this print?\nprint(7 // 2)", ["3.5", "3", "4"], 1),
        ("What does this print?\nprint(len('Python'))", ["6", "5", "7"], 0),
        ("What does this print?\nfor i in range(3):\n    print(i, end='')",
         ["123", "0123", "012"], 2),
    ])

    topic = db.session.scalar(db.select(Topic).filter_by(title="Variables"))
    if topic:
        add_quiz("Variables test", [
            ("What does this print?\nx = 10\ny = x\nx = 20\nprint(y)",
             ["20", "10", "Error"], 1),
            ("What does this print?\nx = '5'\nprint(x * 3)",
             ["15", "Error", "555"], 2),
            ("What does this print?\nprint(type(4 / 2).__name__)",
             ["float", "int", "str"], 0),
        ], topic.id)
    else:
        print("Run scripts.seed_data first.")