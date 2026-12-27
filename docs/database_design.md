# Database design

| Table | Main columns |
|---|---|
| users | id, username, email, password_hash, role, created_at |
| topics | id, title, level, position |
| lessons | id, topic_id, title, content, position |
| quizzes | id, title, topic_id (empty = initial assessment) |
| questions | id, quiz_id, text, choices, correct_index |
| attempts | id, user_id, quiz_id, score, created_at |
| student_answers | id, attempt_id, question_id, selected_index, is_correct |
| progress | id, user_id, lesson_id, completed_at |
| certificates | id, user_id, topic_id, code, issued_at |

## Relationships
- A topic has many lessons and quizzes
- A quiz has many questions
- A user has many attempts, progress records and certificates
- An attempt has many student answers

## Rules
- Username, email, topic title and certificate code are unique
- One progress record per user and lesson
- One certificate per user and topic