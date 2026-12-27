from flask import Blueprint

certificates_bp = Blueprint("certificates", __name__, url_prefix="/certificates")

from . import routes  # noqa: E402,F401