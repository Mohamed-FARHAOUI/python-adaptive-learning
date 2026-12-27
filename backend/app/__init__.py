from flask import Flask

from .config import FRONTEND_DIR, Config
from .extensions import bcrypt, csrf, db, login_manager, migrate, limiter


def create_app(config_class=Config):
    app = Flask(
        __name__,
        template_folder=str(FRONTEND_DIR / "templates"),
        static_folder=str(FRONTEND_DIR / "static"),
    )
    app.config.from_object(config_class)

    if not app.config["SECRET_KEY"]:
        raise RuntimeError("SECRET_KEY is missing. Add it to backend/.env")

    db.init_app(app)
    migrate.init_app(app, db)

    bcrypt.init_app(app)
    from . import models  # noqa: F401  (registers the tables)
    
    csrf.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    limiter.init_app(app)

    from .main import main_bp
    app.register_blueprint(main_bp)

    from .auth import auth_bp
    app.register_blueprint(auth_bp)

    from .learning import learning_bp
    app.register_blueprint(learning_bp)

    from .assessment import assessment_bp
    app.register_blueprint(assessment_bp)

    from .progress import progress_bp
    app.register_blueprint(progress_bp)

        
    from .certificates import certificates_bp
    app.register_blueprint(certificates_bp)

    from .ml import ml_bp
    app.register_blueprint(ml_bp)

    return app