from flask import render_template
from flask_login import login_required

from ..extensions import db
from ..models import Lesson, Topic
from . import learning_bp


@learning_bp.get("/")
@login_required
def lessons():
    topics = db.session.scalars(db.select(Topic).order_by(Topic.position)).all()
    return render_template("learning/lessons.html", topics=topics)


@learning_bp.get("/<int:lesson_id>")
@login_required
def lesson_detail(lesson_id):
    lesson = db.get_or_404(Lesson, lesson_id)
    return render_template("learning/lesson_detail.html", lesson=lesson)