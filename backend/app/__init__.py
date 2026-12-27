from flask import Flask

from .config import FRONTEND_DIR, Config
from .extensions import bcrypt, db, migrate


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

    from .main import main_bp
    app.register_blueprint(main_bp)

    return app