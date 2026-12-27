from ..extensions import db
from ..models import Attempt, Certificate, Progress, Quiz

PASS_SCORE = 70


def is_eligible(user, topic):
    done = set(db.session.scalars(
        db.select(Progress.lesson_id).filter_by(user_id=user.id)))
    if not topic.lessons or any(l.id not in done for l in topic.lessons):
        return False
    for quiz in db.session.scalars(db.select(Quiz).filter_by(topic_id=topic.id)):
        best = db.session.scalar(
            db.select(db.func.max(Attempt.score))
            .filter_by(user_id=user.id, quiz_id=quiz.id))
        if best is None or best < PASS_SCORE:
            return False
    return True


def issue_certificate(user, topic):
    certificate = db.session.scalar(
        db.select(Certificate).filter_by(user_id=user.id, topic_id=topic.id))
    if certificate:
        return certificate
    if not is_eligible(user, topic):
        return None
    certificate = Certificate(user_id=user.id, topic_id=topic.id)
    db.session.add(certificate)
    db.session.commit()
    return certificate