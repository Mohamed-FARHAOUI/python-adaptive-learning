from flask import abort, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..models import Attempt, Quiz
from . import assessment_bp
from .services import grade_quiz


@assessment_bp.route("/<int:quiz_id>", methods=["GET", "POST"])
@login_required
def take_quiz(quiz_id):
    quiz = db.get_or_404(Quiz, quiz_id)
    if not quiz.questions:
        abort(404)
    if request.method == "POST":
        answers = {q.id: request.form.get(f"q{q.id}", type=int)
                   for q in quiz.questions}
        attempt = grade_quiz(current_user, quiz, answers)
        return redirect(url_for("assessment.result", attempt_id=attempt.id))
    return render_template("assessment/initial_quiz.html", quiz=quiz)


@assessment_bp.get("/result/<int:attempt_id>")
@login_required
def result(attempt_id):
    attempt = db.get_or_404(Attempt, attempt_id)
    if attempt.user_id != current_user.id:
        abort(404)  # students only see their own results
    return render_template("assessment/result.html", attempt=attempt)


@assessment_bp.get("/list")
@login_required
def quiz_list():
    quizzes = db.session.scalars(db.select(Quiz).order_by(Quiz.id))
    return {"quizzes": [
        {"id": q.id, "title": q.title, "topic_id": q.topic_id}
        for q in quizzes]}