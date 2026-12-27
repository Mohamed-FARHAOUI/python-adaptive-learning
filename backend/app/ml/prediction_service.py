from ..certificates.services import PASS_SCORE
from ..extensions import db
from ..models import Attempt, Progress, Quiz, Topic


def predict_level(average_score):
    """Temporary rules. Person 2's model goes here."""
    if average_score >= 80:
        return "advanced"
    if average_score >= 50:
        return "intermediate"
    return "beginner"


def weak_topics(user):
    """Topics where the student's best test score is below the pass mark."""
    rows = db.session.execute(
        db.select(Quiz.id, Quiz.topic_id, db.func.max(Attempt.score))
        .join(Attempt, Attempt.quiz_id == Quiz.id)
        .where(Attempt.user_id == user.id, Quiz.topic_id.is_not(None))
        .group_by(Quiz.id, Quiz.topic_id))
    weak = []
    for quiz_id, topic_id, best in rows:
        if best < PASS_SCORE:
            topic = db.session.get(Topic, topic_id)
            weak.append({
                "topic": topic.title,
                "best_score": round(best),
                "retake_quiz_id": quiz_id,
                "review_lessons": [{"id": l.id, "title": l.title}
                                   for l in topic.lessons],
            })
    return weak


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
            "lesson": {"id": lesson.id, "title": lesson.title} if lesson else None,
            "weak_topics": weak_topics(user)}