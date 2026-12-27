from flask import Blueprint

assessment_bp = Blueprint("assessment", __name__, url_prefix="/quizzes")

from . import routes  # noqa: E402,F401