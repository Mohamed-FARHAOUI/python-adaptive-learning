from flask import redirect, render_template, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..models import Lesson
from . import progress_bp
from .services import complete_lesson, get_summary


@progress_bp.get("/")
@login_required
def overview():
    return render_template("progress/progress.html",
                           summary=get_summary(current_user))


@progress_bp.post("/lessons/<int:lesson_id>/complete")
@login_required
def complete(lesson_id):
    complete_lesson(current_user, db.get_or_404(Lesson, lesson_id))
    return redirect(url_for("progress.overview"))