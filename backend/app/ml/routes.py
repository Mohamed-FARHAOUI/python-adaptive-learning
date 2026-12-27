from flask_login import current_user, login_required

from . import ml_bp
from .prediction_service import recommend


@ml_bp.get("/api/recommendations")
@login_required
def recommendations():
    return recommend(current_user)