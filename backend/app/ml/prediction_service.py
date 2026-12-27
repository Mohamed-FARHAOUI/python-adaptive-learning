from ..extensions import db
from ..models import Attempt, Progress, Topic


def predict_level(average_score):
    """Temporary rules. Person 2's model goes here."""
    if average_score >= 80:
        return "advanced"
    if average_score >= 50:
        return "intermediate"
    return "beginner"


def recommend(user):
    average = db.session.scalar(
        db.select(db.func.avg(Attempt.score)).filter_by(user_id=user.id)) or 0
    level = predict_level(average)
    done = set(db.session.scalars(
        db.select(Progress.lesson_id).filter_by(user_id=user.id)))
    topics = db.session.scalars(db.select(Topic).order_by(Topic.position))
    unfinished = [l for t in topics for l in t.lessons if l.id not in done]
    # prefer the student's level, otherwise take the next unfinished lesson
    lesson = next((l for l in unfinished if l.topic.level == level),
                  unfinished[0] if unfinished else None)
    return {"level": level,
            "lesson": {"id": lesson.id, "title": lesson.title} if lesson else None}