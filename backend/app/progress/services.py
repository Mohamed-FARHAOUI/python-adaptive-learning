from ..extensions import db
from ..models import Progress, Topic


def complete_lesson(user, lesson):
    done = db.session.scalar(
        db.select(Progress).filter_by(user_id=user.id, lesson_id=lesson.id))
    if not done:
        db.session.add(Progress(user_id=user.id, lesson_id=lesson.id))
        db.session.commit()


def get_summary(user):
    done = set(db.session.scalars(
        db.select(Progress.lesson_id).filter_by(user_id=user.id)))
    summary = []
    for topic in db.session.scalars(db.select(Topic).order_by(Topic.position)):
        total = len(topic.lessons)
        completed = sum(lesson.id in done for lesson in topic.lessons)
        percent = round(100 * completed / total) if total else 0
        summary.append({"topic": topic.title, "completed": completed,
                        "total": total, "percent": percent})
    return summary