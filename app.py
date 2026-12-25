
import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from auth import login, logout

DB_NAME = "lms_database.db"

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Mini LMS | Learner Analytics",
    page_icon="🎓",
    layout="wide"
)
if not login():
    st.stop()


# ---------------- DATABASE CONNECTION ----------------

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ---------------- APPLICATION HEADER ----------------

st.title("🎓 Mini LMS with Learner Analytics")
st.caption("Learning Management and Student Performance Platform")

st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Student Management",
        "Course Management",
        "Enrolment & Progress",
        "Learner Analytics",
        "Data Import / Export"
    ]
)

st.sidebar.divider()

if st.sidebar.button("Logout", use_container_width=True):
    logout()


# ================= HOME =================

if menu == "Home":

    st.header("Welcome to Mini LMS")

    st.write("""
    This platform helps administrators manage students,
    courses and learning activities.
    """)

    conn = get_connection()

    students = pd.read_sql_query(
        "SELECT * FROM students", conn
    )

    courses = pd.read_sql_query(
        "SELECT * FROM courses", conn
    )

    enrolments = pd.read_sql_query(
        "SELECT * FROM enrolments", conn
    )

    conn.close()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", len(students))
    col2.metric("Total Courses", len(courses))
    col3.metric("Total Enrolments", len(enrolments))


# ================= STUDENT MANAGEMENT =================

elif menu == "Student Management":

    st.header("👨‍🎓 Student Management")

    tab1, tab2, tab3 = st.tabs(
        ["Add Student", "View / Search Students", "Edit / Delete"]
    )

    # ADD STUDENT

    with tab1:

        st.subheader("Register New Student")

        with st.form("add_student_form"):

            name = st.text_input("Student Name")
            email = st.text_input("Email Address")

            department = st.selectbox(
                "Department",
                [
                    "Computer Science",
                    "Information Technology",
                    "Data Science",
                    "Electronics",
                    "Business Administration"
                ]
            )

            submitted = st.form_submit_button("Add Student")

            if submitted:

                if not name.strip() or not email.strip():
                    st.error("Please fill in all required fields.")

                elif "@" not in email or "." not in email:
                    st.error("Please enter a valid email address.")

                else:

                    try:
                        conn = get_connection()

                        conn.execute("""
                            INSERT INTO students
                            (name, email, department)
                            VALUES (?, ?, ?)
                        """, (name.strip(), email.strip(), department))

                        conn.commit()
                        conn.close()

                        st.success("Student added successfully!")

                    except sqlite3.IntegrityError:
                        st.error("This email address already exists.")

    # VIEW STUDENTS

    with tab2:

        st.subheader("Registered Students")

        conn = get_connection()

        df = pd.read_sql_query(
            "SELECT * FROM students ORDER BY student_id",
            conn
        )

        conn.close()

        search = st.text_input("Search by name or email")

        if search:
            df = df[
                df["name"].str.contains(search, case=False, na=False)
                | df["email"].str.contains(search, case=False, na=False)
            ]

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.caption(f"Records displayed: {len(df)}")

    # EDIT / DELETE STUDENTS

    with tab3:

        st.subheader("Update or Delete Student")

        conn = get_connection()

        df = pd.read_sql_query(
            "SELECT * FROM students ORDER BY student_id",
            conn
        )

        conn.close()

        if not df.empty:

            student_id = st.selectbox(
                "Select Student",
                df["student_id"].tolist()
            )

            selected = df[df["student_id"] == student_id].iloc[0]

            with st.form("edit_student_form"):

                new_name = st.text_input(
                    "Name",
                    value=selected["name"]
                )

                new_email = st.text_input(
                    "Email",
                    value=selected["email"]
                )

                new_department = st.selectbox(
                    "Department",
                    [
                        "Computer Science",
                        "Information Technology",
                        "Data Science",
                        "Electronics",
                        "Business Administration"
                    ],
                    index=[
                        "Computer Science",
                        "Information Technology",
                        "Data Science",
                        "Electronics",
                        "Business Administration"
                    ].index(selected["department"])
                )

                update = st.form_submit_button("Update Student")

                if update:

                    if not new_name.strip() or not new_email.strip():
                        st.error("Name and email are required.")

                    else:

                        try:
                            conn = get_connection()

                            conn.execute("""
                                UPDATE students
                                SET name=?, email=?, department=?
                                WHERE student_id=?
                            """, (
                                new_name.strip(),
                                new_email.strip(),
                                new_department,
                                student_id
                            ))

                            conn.commit()
                            conn.close()

                            st.success("Student updated successfully!")
                            st.rerun()

                        except sqlite3.IntegrityError:
                            st.error("Email already exists.")

            if st.button("Delete Selected Student", type="secondary"):

                try:
                    conn = get_connection()

                    conn.execute(
                        "DELETE FROM students WHERE student_id=?",
                        (student_id,)
                    )

                    conn.commit()
                    conn.close()

                    st.success("Student deleted successfully!")
                    st.rerun()

                except sqlite3.IntegrityError:
                    st.error(
                        "Cannot delete this student because enrolment "
                        "or feedback records are linked to them."
                    )

        else:
            st.info("No students available.")


# ================= COURSE MANAGEMENT =================

elif menu == "Course Management":

    st.header("📚 Course Management")

    tab1, tab2, tab3 = st.tabs(
        ["Add Course", "View Courses", "Edit / Delete"]
    )

    # ADD COURSE

    with tab1:

        st.subheader("Create New Course")

        with st.form("add_course_form"):

            course_name = st.text_input("Course Name")
            instructor = st.text_input("Instructor Name")
            duration = st.number_input(
                "Duration (weeks)",
                min_value=1,
                max_value=52,
                value=8
            )

            category = st.selectbox(
                "Category",
                [
                    "Programming",
                    "Analytics",
                    "AI & ML",
                    "Database",
                    "Development"
                ]
            )

            submitted = st.form_submit_button("Add Course")

            if submitted:

                if not course_name.strip() or not instructor.strip():
                    st.error("Please fill in all required fields.")

                else:

                    conn = get_connection()

                    conn.execute("""
                        INSERT INTO courses
                        (course_name, instructor, duration_weeks, category)
                        VALUES (?, ?, ?, ?)
                    """, (
                        course_name.strip(),
                        instructor.strip(),
                        duration,
                        category
                    ))

                    conn.commit()
                    conn.close()

                    st.success("Course added successfully!")
                    st.rerun()

    # VIEW COURSES

    with tab2:

        st.subheader("Available Courses")

        conn = get_connection()

        df = pd.read_sql_query(
            "SELECT * FROM courses ORDER BY course_id",
            conn
        )

        conn.close()

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.caption(f"Total courses: {len(df)}")

    # EDIT / DELETE COURSES

    with tab3:

        st.subheader("Update or Delete Course")

        conn = get_connection()

        df = pd.read_sql_query(
            "SELECT * FROM courses ORDER BY course_id",
            conn
        )

        conn.close()

        if not df.empty:

            course_id = st.selectbox(
                "Select Course",
                df["course_id"].tolist()
            )

            selected = df[df["course_id"] == course_id].iloc[0]

            with st.form("edit_course_form"):

                new_name = st.text_input(
                    "Course Name",
                    value=selected["course_name"]
                )

                new_instructor = st.text_input(
                    "Instructor",
                    value=selected["instructor"]
                )

                new_duration = st.number_input(
                    "Duration (weeks)",
                    min_value=1,
                    max_value=52,
                    value=int(selected["duration_weeks"])
                )

                categories = [
                    "Programming",
                    "Analytics",
                    "AI & ML",
                    "Database",
                    "Development"
                ]

                new_category = st.selectbox(
                    "Category",
                    categories,
                    index=categories.index(selected["category"])
                )

                update = st.form_submit_button("Update Course")

                if update:

                    if not new_name.strip() or not new_instructor.strip():
                        st.error("Course name and instructor are required.")

                    else:

                        conn = get_connection()

                        conn.execute("""
                            UPDATE courses
                            SET course_name=?, instructor=?,
                                duration_weeks=?, category=?
                            WHERE course_id=?
                        """, (
                            new_name.strip(),
                            new_instructor.strip(),
                            new_duration,
                            new_category,
                            course_id
                        ))

                        conn.commit()
                        conn.close()

                        st.success("Course updated successfully!")
                        st.rerun()

            if st.button("Delete Selected Course", type="secondary"):

                try:
                    conn = get_connection()

                    conn.execute(
                        "DELETE FROM courses WHERE course_id=?",
                        (course_id,)
                    )

                    conn.commit()
                    conn.close()

                    st.success("Course deleted successfully!")
                    st.rerun()

                except sqlite3.IntegrityError:
                    st.error(
                        "Cannot delete this course because enrolment "
                        "or feedback records are linked to it."
                    )

        else:
            st.info("No courses available.")


# ================= ENROLMENT & PROGRESS =================

elif menu == "Enrolment & Progress":

    st.header("📊 Enrolment & Progress Tracking")

    tab1, tab2, tab3 = st.tabs(
        ["Enrol Student", "View Enrolments", "Update Progress"]
    )

    # -------- ENROL STUDENT --------

    with tab1:

        st.subheader("Enrol Student into a Course")

        conn = get_connection()

        students = pd.read_sql_query(
            "SELECT student_id, name FROM students",
            conn
        )

        courses = pd.read_sql_query(
            "SELECT course_id, course_name FROM courses",
            conn
        )

        conn.close()

        if not students.empty and not courses.empty:

            with st.form("enrolment_form"):

                student_id = st.selectbox(
                    "Select Student",
                    students["student_id"].tolist(),
                    format_func=lambda x: students.loc[
                        students["student_id"] == x, "name"
                    ].iloc[0]
                )

                course_id = st.selectbox(
                    "Select Course",
                    courses["course_id"].tolist(),
                    format_func=lambda x: courses.loc[
                        courses["course_id"] == x, "course_name"
                    ].iloc[0]
                )

                submitted = st.form_submit_button("Enrol Student")

                if submitted:

                    try:

                        conn = get_connection()

                        conn.execute("""
                            INSERT INTO enrolments
                            (student_id, course_id, progress, quiz_score)
                            VALUES (?, ?, 0, 0)
                        """, (student_id, course_id))

                        conn.commit()
                        conn.close()

                        st.success("Student enrolled successfully!")

                    except sqlite3.IntegrityError:

                        st.error(
                            "Student is already enrolled in this course."
                        )

        else:

            st.warning("Please add students and courses first.")

    # -------- VIEW ENROLMENTS --------

    with tab2:

        st.subheader("All Course Enrolments")

        conn = get_connection()

        df = pd.read_sql_query("""
            SELECT
                e.enrolment_id,
                s.name AS Student,
                c.course_name AS Course,
                e.progress AS Progress,
                e.quiz_score AS Quiz_Score,
                e.last_active AS Last_Active
            FROM enrolments e
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrolment_id
        """, conn)

        conn.close()

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Total enrolments: {len(df)}")

    # -------- UPDATE PROGRESS --------

    with tab3:

        st.subheader("Update Student Learning Progress")

        conn = get_connection()

        df = pd.read_sql_query("""
            SELECT
                e.enrolment_id,
                s.name AS Student,
                c.course_name AS Course,
                e.progress,
                e.quiz_score
            FROM enrolments e
            JOIN students s
                ON e.student_id = s.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrolment_id
        """, conn)

        conn.close()

        if not df.empty:

            enrolment_id = st.selectbox(
                "Select Enrolment",
                df["enrolment_id"].tolist(),
                format_func=lambda x: (
                    f"{df.loc[df['enrolment_id'] == x, 'Student'].iloc[0]} - "
                    f"{df.loc[df['enrolment_id'] == x, 'Course'].iloc[0]}"
                )
            )

            selected = df[
                df["enrolment_id"] == enrolment_id
            ].iloc[0]

            with st.form("update_progress_form"):

                progress = st.slider(
                    "Course Completion (%)",
                    min_value=0,
                    max_value=100,
                    value=int(selected["progress"])
                )

                score = st.number_input(
                    "Quiz Score (%)",
                    min_value=0,
                    max_value=100,
                    value=int(selected["quiz_score"])
                )

                submitted = st.form_submit_button("Update Progress")

                if submitted:

                    conn = get_connection()

                    conn.execute("""
                        UPDATE enrolments
                        SET progress = ?,
                            quiz_score = ?,
                            last_active = CURRENT_DATE
                        WHERE enrolment_id = ?
                    """, (progress, score, enrolment_id))

                    conn.commit()
                    conn.close()

                    st.success("Learning progress updated successfully!")

        else:

            st.info("No enrolments available.")


# ================= LEARNER ANALYTICS =================

elif menu == "Learner Analytics":

    st.header("📊 Learner Analytics Dashboard")
    st.caption("Monitor student performance, course engagement and learning outcomes.")

    conn = get_connection()

    # Fetch enrolment and learner information
    df = pd.read_sql_query("""
        SELECT
            e.enrolment_id,
            s.student_id,
            s.name AS student_name,
            s.department,
            c.course_name,
            e.progress,
            e.quiz_score,
            e.last_active
        FROM enrolments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """, conn)

    conn.close()

    if not df.empty:

        df["last_active"] = pd.to_datetime(
            df["last_active"], errors="coerce"
        )

        today = pd.Timestamp.today().normalize()

        df["inactive_days"] = (
            today - df["last_active"].dt.normalize()
        ).dt.days


        
        # ---------------- KPI CALCULATIONS ----------------

        total_students = df["student_id"].nunique()
        total_enrolments = len(df)

        completion_rate = (
            (df["progress"] >= 100).sum()
            / total_enrolments * 100
        )

        average_score = df["quiz_score"].mean()

        # At-risk rule:
        # Score below 50 OR
        # Progress below 30 AND inactive for 14+ days

        df["risk_reason"] = ""

        df.loc[
            df["quiz_score"] < 50,
            "risk_reason"
        ] = "Low quiz score"

        df.loc[
            (df["progress"] < 30) &
            (df["inactive_days"] >= 14),
            "risk_reason"
        ] = "Low progress and inactivity"

        at_risk = df[df["risk_reason"] != ""]

        at_risk_students = at_risk["student_id"].nunique()

        # ---------------- KPI DISPLAY ----------------

        st.subheader("📌 Key Performance Indicators")

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Total Students", total_students)
        col2.metric("Total Enrolments", total_enrolments)
        col3.metric("Completion Rate", f"{completion_rate:.1f}%")
        col4.metric("Average Score", f"{average_score:.1f}%")
        col5.metric("At-Risk Students", at_risk_students)

        st.divider()

        # ---------------- COURSE ENROLMENTS ----------------

        st.subheader("📚 Course-wise Enrolments")

        course_counts = (
            df.groupby("course_name")
            .size()
            .reset_index(name="Total Enrolments")
        )

        fig1 = px.bar(
            course_counts,
            x="course_name",
            y="Total Enrolments",
            color="Total Enrolments",
            title="Number of Students Enrolled in Each Course",
            labels={
                "course_name": "Course",
                "Total Enrolments": "Students"
            }
        )

        st.plotly_chart(fig1, use_container_width=True)

        # ---------------- PERFORMANCE ANALYSIS ----------------

        st.subheader("📈 Course Performance Analysis")

        performance = (
            df.groupby("course_name")
            .agg(
                Average_Quiz_Score=("quiz_score", "mean"),
                Average_Progress=("progress", "mean")
            )
            .reset_index()
        )

        col1, col2 = st.columns(2)

        with col1:

            fig2 = px.bar(
                performance,
                x="course_name",
                y="Average_Quiz_Score",
                title="Average Quiz Score by Course",
                labels={
                    "course_name": "Course",
                    "Average_Quiz_Score": "Average Score (%)"
                }
            )

            st.plotly_chart(fig2, use_container_width=True)

        with col2:

            fig3 = px.bar(
                performance,
                x="course_name",
                y="Average_Progress",
                title="Average Course Completion by Course",
                labels={
                    "course_name": "Course",
                    "Average_Progress": "Average Progress (%)"
                }
            )

            st.plotly_chart(fig3, use_container_width=True)

        # ---------------- PROGRESS DISTRIBUTION ----------------

        st.subheader("📊 Student Progress Distribution")

        df["Progress Category"] = pd.cut(
            df["progress"],
            bins=[-1, 30, 60, 99, 100],
            labels=[
                "Below 30%",
                "30–60%",
                "61–99%",
                "Completed"
            ]
        )

        progress_counts = (
            df["Progress Category"]
            .value_counts()
            .reset_index()
        )

        progress_counts.columns = [
            "Progress Category",
            "Enrolments"
        ]

        fig4 = px.pie(
            progress_counts,
            names="Progress Category",
            values="Enrolments",
            title="Distribution of Learning Progress",
            hole=0.4
        )

        st.plotly_chart(fig4, use_container_width=True)

        
        # ---------------- AT-RISK LEARNER INSIGHTS ----------------

        st.divider()

        st.subheader("⚠️ At-Risk Learner Identification")

        st.write(
            "Identify learners who may need additional academic "
            "support based on quiz scores, progress and inactivity."
        )

        # Define risk conditions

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
                recommendations.append("Provide additional practice exercises")

            if row["progress"] < 30:
                recommendations.append("Schedule an instructor support session")

            if pd.notna(row["inactive_days"]) and row["inactive_days"] >= 14:
                recommendations.append("Send a follow-up reminder")

            return " | ".join(recommendations)


        df["Risk Reason"] = df.apply(get_risk_reason, axis=1)

        df["Recommendation"] = df.apply(
            get_recommendation, axis=1
        )

        at_risk = df[df["Risk Reason"] != ""].copy()

        if not at_risk.empty:

            risk_display = at_risk[
                [
                    "student_name",
                    "course_name",
                    "progress",
                    "quiz_score",
                    "inactive_days",
                    "Risk Reason",
                    "Recommendation"
                ]
            ].copy()

            risk_display.columns = [
                "Student",
                "Course",
                "Progress (%)",
                "Quiz Score (%)",
                "Inactive Days",
                "Risk Reason",
                "Recommended Action"
            ]

            st.warning(
                f"{at_risk['student_id'].nunique()} students "
                "require attention."
            )

            st.dataframe(
                risk_display,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success("No at-risk learners identified!")


        # ---------------- COURSE SUMMARY ----------------

        st.subheader("📋 Course Performance Summary")

        st.dataframe(
            performance.round(2),
            use_container_width=True,
            hide_index=True
        )

        # ---------------- STUDENT FEEDBACK ANALYSIS ----------------

        st.divider()

        st.subheader("💬 Student Feedback Analysis")

        conn = get_connection()

        feedback_df = pd.read_sql_query("""
            SELECT
                f.feedback_id,
                s.name AS student_name,
                c.course_name,
                f.comments,
                f.feedback_date
            FROM feedback f
            JOIN students s
                ON f.student_id = s.student_id
            JOIN courses c
                ON f.course_id = c.course_id
        """, conn)

        conn.close()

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

        if not feedback_df.empty:

            feedback_df["Category"] = feedback_df["comments"].apply(
                classify_feedback
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Total Feedback Records",
                    len(feedback_df)
                )

            with col2:
                st.metric(
                    "Feedback Categories",
                    feedback_df["Category"].nunique()
                )

            feedback_counts = (
                feedback_df["Category"]
                .value_counts()
                .reset_index()
            )

            feedback_counts.columns = [
                "Category",
                "Feedback Count"
            ]

            fig_feedback = px.bar(
                feedback_counts,
                x="Category",
                y="Feedback Count",
                color="Category",
                title="Student Feedback Category Analysis"
            )

            st.plotly_chart(
                fig_feedback,
                use_container_width=True
            )

            st.subheader("Feedback Records")

            st.dataframe(
                feedback_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No feedback records available.")

    else:

        st.info("No enrolment data available for analysis.")


# ================= DATA IMPORT / EXPORT =================

elif menu == "Data Import / Export":

    st.header("📁 Data Import & Export")
    st.write("Import student records and export LMS reports.")

    # -------- EXCEL IMPORT --------

    st.subheader("📥 Import Students from Excel")

    uploaded_file = st.file_uploader(
        "Upload Student Excel File",
        type=["xlsx"]
    )

    if uploaded_file is not None:

        try:

            import_df = pd.read_excel(uploaded_file)

            required_columns = [
                "name",
                "email",
                "department"
            ]

            if not all(
                col in import_df.columns
                for col in required_columns
            ):

                st.error(
                    "Excel must contain: name, email, department"
                )

            else:

                import_df = import_df[required_columns].copy()

                import_df["name"] = (
                    import_df["name"].fillna("").astype(str).str.strip()
                )

                import_df["email"] = (
                    import_df["email"].fillna("").astype(str)
                    .str.strip().str.lower()
                )

                import_df["department"] = (
                    import_df["department"].fillna("").astype(str)
                    .str.strip()
                )

                valid_mask = (
                    import_df["name"].ne("") &
                    import_df["email"].str.match(
                        r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
                    ) &
                    import_df["department"].ne("")
                )

                valid_df = import_df[valid_mask].copy()

                st.write("### Uploaded Data Preview")

                st.dataframe(
                    import_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.metric("Valid Records", len(valid_df))
                st.metric(
                    "Invalid Records",
                    len(import_df) - len(valid_df)
                )

                if st.button("Import Valid Students"):

                    conn = get_connection()

                    inserted = 0
                    duplicates = 0

                    for _, row in valid_df.iterrows():

                        cursor = conn.execute("""
                            INSERT OR IGNORE INTO students
                            (name, email, department)
                            VALUES (?, ?, ?)
                        """, (
                            row["name"],
                            row["email"],
                            row["department"]
                        ))

                        if cursor.rowcount == 1:
                            inserted += 1
                        else:
                            duplicates += 1

                    conn.commit()
                    conn.close()

                    st.success(
                        f"{inserted} students imported successfully!"
                    )

                    st.info(
                        f"{duplicates} duplicate email records skipped."
                    )

        except Exception as e:

            st.error(f"Unable to process Excel file: {e}")

    st.divider()

    # -------- STUDENT EXPORT --------

    st.subheader("📤 Export Student Records")

    conn = get_connection()

    students_df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    conn.close()

    if not students_df.empty:

        import io

        student_buffer = io.BytesIO()

        students_df.to_excel(
            student_buffer,
            index=False,
            engine="openpyxl"
        )

        st.download_button(
            "Download Student Records",
            data=student_buffer.getvalue(),
            file_name="student_records.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    # -------- PERFORMANCE EXPORT --------

    st.subheader("📊 Export Learner Performance Report")

    conn = get_connection()

    performance_df = pd.read_sql_query("""
        SELECT
            s.name AS Student,
            s.department AS Department,
            c.course_name AS Course,
            e.progress AS Progress_Percentage,
            e.quiz_score AS Quiz_Score,
            e.last_active AS Last_Active
        FROM enrolments e
        JOIN students s ON e.student_id = s.student_id
        JOIN courses c ON e.course_id = c.course_id
    """, conn)

    conn.close()

    if not performance_df.empty:

        performance_buffer = io.BytesIO()

        performance_df.to_excel(
            performance_buffer,
            index=False,
            engine="openpyxl"
        )

        st.download_button(
            "Download Performance Report",
            data=performance_buffer.getvalue(),
            file_name="learner_performance_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
       
