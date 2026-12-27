import secrets
from datetime import datetime, timezone

from ..extensions import db


class Certificate(db.Model):
    __tablename__ = "certificates"
    __table_args__ = (db.UniqueConstraint("user_id", "topic_id",
                                          name="uq_certificate_user_topic"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    topic_id = db.Column(db.Integer, db.ForeignKey("topics.id"), nullable=False)
    code = db.Column(db.String(32), unique=True, nullable=False,
                     default=lambda: secrets.token_hex(16))
    issued_at = db.Column(db.DateTime, nullable=False,
                          default=lambda: datetime.now(timezone.utc))

    user = db.relationship("User")
    topic = db.relationship("Topic")