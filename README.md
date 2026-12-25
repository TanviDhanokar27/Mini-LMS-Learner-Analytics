# 🎓 Mini LMS with Learner Analytics

A Python-based Learning Management System designed to manage students, courses, enrolments and learning progress while providing actionable insights into learner performance.

## 📌 Project Overview

The Mini LMS is an interactive web application built using Python and Streamlit. It combines student and course management with data analytics to help administrators monitor academic performance, identify at-risk learners and understand student feedback.

The platform transforms raw student and enrolment data into meaningful insights through interactive dashboards and automated rule-based recommendations.

## 🎯 Key Features

### 1. Student Management
- Register new students.
- View and search student records.
- Edit and delete student information.

### 2. Course Management
- Add and manage courses.
- View available courses.
- Update course information.

### 3. Enrolment & Progress Tracking
- Enrol students into courses.
- Track course completion percentage.
- Monitor quiz scores.
- Update student activity dates.

### 4. Learner Analytics Dashboard
- Total registered students.
- Total course enrolments.
- Course completion rate.
- Average quiz score.
- Course-wise enrolment analysis.
- Student progress distribution.
- Course performance comparison.

### 5. At-Risk Learner Identification
- Identify students with low quiz scores.
- Detect learners with low course progress.
- Identify inactive learners.
- Generate rule-based recommendations for academic intervention.

### 6. Student Feedback Analysis
- Categorise student feedback using keyword-based classification.
- Identify technical issues and course difficulties.
- Analyse instructor support and learning material feedback.
- Visualise feedback category distribution.

### 7. Excel Import & Export
- Import student records from Excel.
- Validate uploaded records.
- Detect duplicate email addresses.
- Export student records.
- Download learner performance reports.

### 8. Admin Authentication
- Administrator login.
- Session-based authentication.
- Logout functionality.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Database | SQLite |
| Data Analysis | Pandas |
| Data Visualisation | Plotly |
| Excel Integration | OpenPyXL |
| Authentication | Python, Streamlit Session State |
| Version Control | Git & GitHub |

## 🗄️ Database Design

The application uses SQLite with four main tables:

- **Students:** Stores student registration details.
- **Courses:** Stores course information.
- **Enrolments:** Maintains student-course relationships, progress and quiz scores.
- **Feedback:** Stores student feedback and comments.

## 📊 Analytics & Business Insights

The application provides insights into:

- Learner engagement and course participation.
- Academic performance and quiz scores.
- Course completion trends.
- Students requiring additional support.
- Common feedback themes.

At-risk identification and feedback categorisation currently use predefined business rules and keyword matching.

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or later
- Git
- Visual Studio Code

### 1. Clone the repository

```bash
git clone https://github.com/TanviDhanokar27/Mini-LMS-Learner-Analytics.git
cd Mini-LMS-Learner-Analytics
```

### 2. Create a virtual environment

```bash
python -m venv v