from ..extensions import db
from ..models import Attempt, StudentAnswer


def grade_quiz(user, quiz, answers):
    """answers maps question id to the selected choice index."""
    if not quiz.questions:
        raise ValueError("Quiz has no questions")

    results = [
        StudentAnswer(question_id=q.id, selected_index=answers.get(q.id),
                      is_correct=answers.get(q.id) == q.correct_index)
        for q in quiz.questions
    ]
    score = 100 * sum(r.is_correct for r in results) / len(results)

    attempt = Attempt(user_id=user.id, quiz_id=quiz.id, score=score, answers=results)
    db.session.add(attempt)
    db.session.commit()
    return attempt