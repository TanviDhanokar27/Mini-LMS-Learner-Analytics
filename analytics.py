
import pandas as pd


def prepare_learner_data(df):
    """Calculate learner inactivity."""

    df = df.copy()

    df["last_active"] = pd.to_datetime(
        df["last_active"], errors="coerce"
    )

    today = pd.Timestamp.today().normalize()

    df["inactive_days"] = (
        today - df["last_active"].dt.normalize()
    ).dt.days

    return df


def calculate_kpis(df):
    """Calculate learner performance KPIs."""

    total_students = df["student_id"].nunique()
    total_enrolments = len(df)

    completion_rate = (
        (df["progress"] >= 100).sum()
        / total_enrolments * 100
    ) if total_enrolments else 0

    average_score = df["quiz_score"].mean()

    at_risk = df[
        (df["quiz_score"] < 50) |
        (df["progress"] < 30) |
        (df["inactive_days"] >= 14)
    ]

    at_risk_students = at_risk["student_id"].nunique()

    return {
        "total_students": total_students,
        "total_enrolments": total_enrolments,
        "completion_rate": completion_rate,
        "average_score": average_score,
        "at_risk_students": at_risk_students
    }


def get_risk_reason(row):

    reasons = []

    if row["quiz_score"] < 50:
        reasons.append("Low quiz performance")

    if row["progress"] < 30:
        reasons.append("Low course progress")

    if pd.notna(row["inactive_days"]) and row["inactive_days"] >= 14:
        reasons.append("Inactive for 14+ days")

    return ", ".join(reasons)


def get_recommendation(row):

    recommendations = []

    if row["quiz_score"] < 50:
        recommendations.append(
            "Provide additional practice exercises"
        )

    if row["progress"] < 30:
        recommendations.append(
            "Schedule an instructor support session"
        )

    if pd.notna(row["inactive_days"]) and row["inactive_days"] >= 14:
        recommendations.append(
            "Send a follow-up reminder"
        )

    return " | ".join(recommendations)


def classify_feedback(comment):

    comment = str(comment).lower()

    categories = {
        "Technical Issues": [
            "technical", "error", "problem", "issue", "bug"
        ],
        "Course Difficulty": [
            "difficult", "hard", "confusing", "complex"
        ],
        "Instructor Support": [
            "instructor", "teacher", "support", "guidance"
        ],
        "Learning Materials": [
            "material", "resources", "video", "lecture",
            "assignment", "practice", "study"
        ],
        "Positive Feedback": [
            "excellent", "great", "useful", "helpful", "good"
        ]
    }

    for category, keywords in categories.items():
        if any(word in comment for word in keywords):
            return category

    return "Other"
