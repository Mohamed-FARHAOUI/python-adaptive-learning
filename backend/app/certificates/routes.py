from flask import abort, redirect, send_file, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..models import Certificate, Topic
from . import certificates_bp
from .pdf import build_certificate_pdf
from .services import issue_certificate


@certificates_bp.post("/topics/<int:topic_id>")
@login_required
def claim(topic_id):
    certificate = issue_certificate(current_user, db.get_or_404(Topic, topic_id))
    if not certificate:
        abort(403)
    return redirect(url_for("certificates.view", certificate_id=certificate.id))


@certificates_bp.get("/<int:certificate_id>")
@login_required
def view(certificate_id):
    certificate = db.get_or_404(Certificate, certificate_id)
    if certificate.user_id != current_user.id:
        abort(404)
    return send_file(build_certificate_pdf(certificate),
                     mimetype="application/pdf",
                     download_name=f"certificate-{certificate.code}.pdf")