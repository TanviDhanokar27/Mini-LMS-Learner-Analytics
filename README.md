# 🎓 Mini LMS with Learner Analytics

A Python-based Learning Management System designed to manage students, courses, enrolments and learning progress while providing actionable insights into learner performance.

## 📌 Project Overview

The Mini LMS is an interactive web application built using Python and Streamlit. It combines student and course management with data analytics to help administrators monitor academic performance, identify at-risk learners and understand student feedback.

The platform transforms raw student and enrolment data into meaningful insights through interactive dashboards and rule-based recommendations.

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
- Analyse learning material feedback.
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

## 🖥️ Application Screenshots

### Student Management
![Student Management](screenshots/students.png)

### Course Management
![Course Management](screenshots/courses.png)

### Enrolment & Progress Tracking
![Enrolment](screenshots/enrolment.png)

### Learner Analytics Dashboard
![Learner Analytics](screenshots/analytics.png)

### Data Import & Export
![Data Import Export](screenshots/import-export.png)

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
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure administrator credentials

Create a folder named `.streamlit` in the project root.

Inside it, create `secrets.toml`:

```toml
[admin]
username = "your_admin_username"
password = "your_secure_password"
```

Do not upload this file to GitHub.

### 6. Initialise the database

```bash
python database.py
```

### 7. Generate sample data

```bash
python sample_data.py
```

Run the sample data script only when you want to populate a fresh database with demonstration records.

### 8. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## 📁 Project Structure

```text
Mini-LMS-Learner-Analytics/
│
├── .streamlit/
│   └── secrets.toml
│
├── screenshots/
│   ├── students.png
│   ├── courses.png
│   ├── enrolment.png
│   ├── analytics.png
│   └── import-export.png
│
├── app.py
├── auth.py
├── database.py
├── analytics.py
├── sample_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Future Enhancements

- Machine learning-based learner performance prediction.
- Advanced feedback sentiment analysis using NLP.
- Role-based access for administrators and instructors.
- Automated email notifications for at-risk learners.
- Advanced reporting and interactive filters.
- Persistent cloud database integration.

## 👩‍💻 Author

**Tanvi Dhanokar**

Computer Engineering Student | Data Analytics & Software Development

- GitHub: [TanviDhanokar27](https://github.com/TanviDhanokar27)
- Portfolio: [Personal Portfolio](https://tanvidhanokar27.github.io/tanvi-portfolio/#home)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Project:** Mini LMS with Learner Analytics

**Status:** Developed locally; cloud deployment preparation in progress.