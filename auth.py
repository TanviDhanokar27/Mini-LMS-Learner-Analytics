
import streamlit as st
import hmac


def login():

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    st.title("🎓 Mini LMS")
    st.subheader("Administrator / Examiner Login")

    st.info("Examiner Demo Access")

    st.code(
        f"Username: {st.secrets['demo']['username']}\n"
        f"Password: {st.secrets['demo']['password']}",
        language="text"
    )
    with st.form("login_form"):

        username = st.text_input("Username")
        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

        if submitted:

            # Administrator credentials
            admin_username = st.secrets["admin"]["username"]
            admin_password = st.secrets["admin"]["password"]

            # Examiner demo credentials
            demo_username = st.secrets["demo"]["username"]
            demo_password = st.secrets["demo"]["password"]

            admin_login = (
                hmac.compare_digest(username, admin_username)
                and hmac.compare_digest(password, admin_password)
            )

            demo_login = (
                hmac.compare_digest(username, demo_username)
                and hmac.compare_digest(password, demo_password)
            )

            if admin_login or demo_login:
                st.session_state.authenticated = True
                st.session_state.demo_mode = demo_login
                st.rerun()

            else:
                st.error("Invalid username or password.")

    return False


def logout():

    st.session_state.authenticated = False
    st.session_state.demo_mode = False
    st.rerun()
