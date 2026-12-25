# 🎓 Mini LMS with Learner Analytics

A Python-based Learning Management System that combines student and course management with learner performance analytics, at-risk identification, and actionable academic insights.

**[🚀 Live Demo](https://mini-lms-learner-analytics-4y7e7b9ud7pq3dsfvktz4y.streamlit.app/)** | **[📂 GitHub Repository](https://github.com/TanviDhanokar27/Mini-LMS-Learner-Analytics)**

## 📌 Project Overview

Mini LMS is an interactive web application developed using Python and Streamlit. It enables administrators to manage students, courses, enrolments, and learning progress while providing data-driven insights into learner performance.

The application transforms student and enrolment data into meaningful dashboards, identifies learners who may require academic support, and provides rule-based recommendations.

## 🎯 Key Features

### 1. Student Management
- Register new students.
- View and search student records.
- Edit and delete student information.

### 2. Course Management
- Add and manage courses.
- View available courses.
- Update and delete course information.

### 3. Enrolment & Progress Tracking
- Enrol students into courses.
- Track course completion percentages.
- Monitor quiz scores.
- Update student activity dates.

### 4. Learner Analytics Dashboard
- Total registered students and course enrolments.
- Course completion rate and average quiz score.
- Course-wise enrolment analysis.
- Student progress distribution.
- Course performance comparison.

### 5. At-Risk Learner Identification
- Identify students with low quiz scores.
- Detect learners with insufficient course progress.
- Identify inactive learners.
- Generate rule-based recommendations for academic intervention.

### 6. Student Feedback Analysis
- Categorise feedback using keyword-based classification.
- Identify technical issues and course difficulties.
- Analyse feedback related to learning materials and instructor support.
- Visualise feedback category distribution.

### 7. Excel Import & Export
- Import student records from Excel.
- Validate uploaded records.
- Detect duplicate email addresses.
- Export student records.
- Download learner performance reports.

### 8. Authentication & Demo Access
- Administrator login with session-based authentication.
- Separate examiner demo login.
- Restricted navigation for examiner demo access.
- Administrator retains access to all management modules.

**Note:** Examiner access is restricted through the application interface. It is intended for demonstration, not as a complete production-grade role-based security system.

## 🌐 Live Application

The application is deployed using Streamlit Community Cloud.

**Live Link:** [Open Mini LMS](https://mini-lms-learner-analytics-4y7e7b9ud7pq3dsfvktz4y.streamlit.app/)

Examiner demo credentials are displayed on the application's login page.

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
| Deployment | Streamlit Community Cloud |

## 🗄️ Database Design

The application uses SQLite with four main tables:

- **Students:** Stores student registration details.
- **Courses:** Stores course information.
- **Enrolments:** Maintains student-course relationships, progress, and quiz scores.
- **Feedback:** Stores student feedback and comments.

## 📊 Analytics & Business Insights

The application provides insights into:

- Learner engagement and course participation.
- Academic performance and quiz scores.
- Course completion and progress distribution.
- Students requiring additional academic support.
- Common themes in student feedback.

At-risk learner identification and feedback categorisation currently use predefined business rules and keyword matching.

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

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure credentials

Create a `.streamlit` folder in the project root and create a `secrets.toml` file inside it.

```toml
[admin]
username = "your_admin_username"
password = "your_secure_password"

[demo]
username = "your_demo_username"
password = "your_demo_password"
```

Do not upload `secrets.toml` to GitHub.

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
- More granular role-based access for administrators and instructors.
- Automated email notifications for at-risk learners.
- Advanced reporting and interactive filters.
- Persistent cloud database integration.

## 👩‍💻 Author

**Tanvi Dhanokar**

Computer Engineering Student | Data Analytics & Software Development

- **GitHub:** [TanviDhanokar27](https://github.com/TanviDhanokar27)
- **Portfolio:** [Personal Portfolio](https://tanvidhanokar27.github.io/tanvi-portfolio/#home)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Project:** Mini LMS with Learner Analytics  
**Status:** Developed and deployed on Streamlit Community Cloud.
