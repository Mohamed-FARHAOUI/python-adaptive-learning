from flask import Blueprint

learning_bp = Blueprint("learning", __name__, url_prefix="/lessons")

from . import routes  # noqa: E402,F401