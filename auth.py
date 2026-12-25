
import streamlit as st
import hmac


def login():

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    st.title("🎓 Mini LMS")
    st.subheader("Administrator Login")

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

            correct_username = st.secrets["admin"]["username"]
            correct_password = st.secrets["admin"]["password"]

            if (
                hmac.compare_digest(username, correct_username)
                and hmac.compare_digest(password, correct_password)
            ):

                st.session_state.authenticated = True
                st.rerun()

            else:
                st.error("Invalid username or password.")

    return False


def logout():

    st.session_state.authenticated = False
    st.rerun()
