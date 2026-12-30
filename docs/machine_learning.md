# Machine learning

A Random Forest Classifier predicts a student's level for their next topic quiz.
We have little real data yet, so the training data is synthetic.

## Dataset
5,000 simulated students, 12 Python topics, about 100,000 rows.
One row is what we know about a student and topic before a quiz attempt.
Saved to `machine_learning/data/processed/student_learning_dataset.csv`.

## Simulated profiles (generator only, not model inputs)

| Profile | Score | Attempts | Behaviour |
|---|---|---|---|
| Fast learner | High | Low | Understands quickly |
| Average learner | Medium | Medium | Improves with practice |
| Struggling learner | Low | High | Needs more practice |

## Features

| Variable | From the database | Meaning |
|---|---|---|
| topic_id | topics.id | Which topic |
| topic_level | topics.level | Topic difficulty |
| topic_position | topics.position | Place in the learning path |
| total_lessons | lessons.topic_id | Lessons in the topic |
| lessons_completed | progress.completed_at | Lessons done |
| completion_rate | progress, lessons | Percent of lessons done |
| previous_score | attempts.score | Last score on the topic |
| average_previous_score | attempts.score | Average earlier score |
| previous_attempts | attempts | Number of earlier attempts |
| correct_answers_rate | student_answers.is_correct | Percent of earlier answers correct |
| days_since_last_activity | attempts.created_at, progress.completed_at | Days since last activity |

## Target: knowledge_level

| Next quiz score | Level |
|---|---|
| Below 50% | Beginner |
| 50% to below 80% | Intermediate |
| 80% and above | Advanced |

## Rules
- Features only use data from before the predicted attempt
- user_id is only used to split train and test by student
- No username, email, password hash, certificate code or profile as inputs
- Results on synthetic data don't prove it works on real students

## How everything works together

![Machine learning workflow](images/workflow.png)

## Workflow
1. Generate data (NumPy, Pandas)
2. Explore and clean it (Matplotlib, Seaborn)
3. Train the Random Forest (Scikit-learn)
4. Evaluate: accuracy, precision, recall, F1-score, confusion matrix
5. Save to `machine_learning/saved_models/random_forest_model.pkl` (Joblib)
6. Use it in Flask for `GET /api/recommendations`




## Data generator

`machine_learning/generate_dataset.py`

```python
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# (starting ability, improvement per retry)
PROFILES = {
    "fast": (0.80, 0.08),
    "average": (0.60, 0.06),
    "struggling": (0.40, 0.04),
}
TOTAL_LESSONS = 5  # replace with real counts from the lessons table

rows = []
for user_id in range(1, 5001):
    ability, gain = PROFILES[rng.choice(list(PROFILES))]
    ability = rng.normal(ability, 0.08)
    scores, lessons = {}, {}
    all_scores = []
    topic_id = 1

    for _ in range(20):  # 5,000 students x 20 = 100,000 rows
        history = scores.setdefault(topic_id, [])
        done = min(TOTAL_LESSONS, lessons.get(topic_id, 0) + int(rng.integers(1, 4)))
        lessons[topic_id] = done
        level = (topic_id - 1) // 4  # 0, 1, 2: use topics.level later

        row = {
            "user_id": user_id,
            "topic_id": topic_id,
            "topic_level": level,
            "topic_position": topic_id,
            "total_lessons": TOTAL_LESSONS,
            "lessons_completed": done,
            "completion_rate": 100 * done / TOTAL_LESSONS,
            "previous_score": history[-1] if history else -1,  # -1 = none yet
            "average_previous_score": np.mean(history) if history else -1,
            "previous_attempts": len(history),
            "correct_answers_rate": np.mean(all_scores) if all_scores else -1,
            "days_since_last_activity": int(rng.integers(0, 15)),
        }

        chance = ability + 0.2 * (done / TOTAL_LESSONS - 0.5) + gain * len(history) - 0.07 * level
        score = int(rng.binomial(10, np.clip(chance, 0.05, 0.95))) * 10  # 10 questions

        row["knowledge_level"] = (
            "Beginner" if score < 50 else "Intermediate" if score < 80 else "Advanced"
        )
        rows.append(row)
        history.append(score)
        all_scores.append(score)

        # move on after a pass or 4 tries, then revise random topics
        if score >= 50 or len(history) >= 4:
            topic_id = topic_id + 1 if topic_id < 12 else int(rng.integers(1, 13))

df = pd.DataFrame(rows)
output = Path("machine_learning/data/processed/student_learning_dataset.csv")
output.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output, index=False)
print(df.head())
print(df["knowledge_level"].value_counts())
```