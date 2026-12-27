# Python Adaptive Learning Platform

An intelligent web-based platform designed to personalize the process of learning Python using Machine Learning.

The platform evaluates learners' initial programming knowledge, predicts their proficiency level using a Decision Tree classifier, and adapts the learning experience according to their individual needs.

---

## Project Overview

The objective of this project is to develop an adaptive Python learning environment that provides personalized educational content, evaluates student progress, and recommends additional exercises based on individual performance.

### Main Features

- **Initial Assessment:** Evaluate the learner's Python knowledge.
- **ML-Based Classification:** Classify learners into Beginner, Intermediate, or Advanced levels using a Decision Tree.
- **Adaptive Learning:** Provide lessons according to the learner's proficiency level.
- **Chapter Assessments:** Evaluate understanding after each learning chapter.
- **Personalized Recommendations:** Identify weak topics and suggest additional exercises.
- **Progress Tracking:** Monitor learning progress and chapter completion.
- **Certificate Generation:** Generate a certificate after completing the learning program.

---

## System Architecture

The platform follows a modular architecture separating the backend, frontend, Machine Learning components, and educational content.

![System Architecture](docs/images/system-architecture.png)

*Overview of the platform architecture and the interactions between its main components.*

### Main Components

| Component | Responsibility |
|---|---|
| Frontend | User interface and learning experience |
| Backend | Application logic and communication |
| Database | Users, lessons, assessments, and progress |
| Machine Learning | Learner classification and recommendations |
| Educational Content | Lessons, quizzes, and exercises |

---

## Team Organization

The project is developed collaboratively by three team members, with responsibilities divided into three main areas.

### Parallel Development

![Team Workflow](docs/images/team-workflow.png)

*Parallel development workflow illustrating the responsibilities of each team member and the GitHub integration process.*

### Team Responsibilities

| Team Member | Responsibility |
|---|---|
| Person 1 | Backend Development & Database |
| Person 2 | Machine Learning & Recommendations |
| Person 3 | Frontend Development & User Experience |

### Collaboration Workflow

Each member develops their assigned components independently using dedicated Git branches.

**Feature Branches → Pull Requests → Code Review → Main Branch**

This workflow allows parallel development while maintaining a consistent and integrated codebase.

---

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite, SQLAlchemy |
| Machine Learning | Scikit-learn, Decision Tree |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib |
| Version Control | Git, GitHub |

---

## Project Structure

```text
python-adaptive-learning/
├── backend/
│   ├── app/
│   ├── migrations/
│   ├── tests/
│   └── scripts/
├── frontend/
│   ├── templates/
│   └── static/
├── machine_learning/
│   ├── data/
│   ├── saved_models/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   └── recommendation.py
├── content/
│   ├── lessons/
│   ├── quizzes/
│   └── exercises/
├── docs/
│   ├── images/
│   ├── architecture.md
│   ├── database_design.md
│   ├── machine_learning.md
│   └── user_guide.md
└── README.md
```

---

## Screenshots & Demonstration

Screenshots will be added as the platform develops.

Each screenshot will include a short description explaining the functionality demonstrated.

Example:

```markdown
![Initial Assessment](docs/images/initial-assessment.png)

*Initial assessment interface used to evaluate the learner's Python knowledge.*
```

---

## Project Status

**Currently under development.**

The project is being developed as part of an academic project focused on Artificial Intelligence and emerging technologies.

---

## License

License to be determined.