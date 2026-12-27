from . import main_bp

from flask import render_template_string
from flask_login import current_user, login_required


@main_bp.get("/api/health")
def health():
    return {"status": "success", "message": "Python Adaptive Learning API is running"}

@main_bp.get("/")
@login_required
def home():
    return render_template_string(
        """<p>Hello, {{ name }}</p>
        <form method="post" action="{{ url_for('auth.logout') }}">
          <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
          <button>Log out</button>
        </form>""",
        name=current_user.username,
    )