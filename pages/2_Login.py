
import streamlit as st

from utils.auth import login_user
from utils.ui import load_global_style, page_header


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Login | careertech.ai",
    page_icon="🔐",
    layout="wide"
)

load_global_style()


# ==========================================
# LOGIN LAYOUT
# ==========================================

left, right = st.columns(
    [1.05, 1],
    gap="large"
)


# ==========================================
# LEFT SECTION
# ==========================================

with left:

    page_header(
        "Welcome Back",
        "Discover your career. Build your future.",
        "🎓"
    )

    st.markdown("""
    ### Your AI career companion

    - Career recommendations based on your skills
    - Resume and job-description matching
    - Personalized skill-gap analysis
    - Personalized learning roadmap
    - Learning progress tracking
    """)


# ==========================================
# RIGHT SECTION - LOGIN FORM
# ==========================================

with right:

    st.subheader("🔐 Login to your account")

    with st.form("careertech_login_form"):

        email = st.text_input(
            "Email address",
            placeholder="you@example.com"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            type="primary",
            use_container_width=True
        )

    # ======================================
    # LOGIN AUTHENTICATION
    # ======================================

    if submitted:

        if not email.strip() or not password:

            st.warning(
                "Please enter your email and password."
            )

        else:

            try:

                user, message = login_user(
                    email.strip(),
                    password
                )

                if user is not None:

                    # Store login information
                    st.session_state["logged_in"] = True
                    st.session_state["user"] = user

                    # Extract user ID
                    if isinstance(user, dict):

                        user_id = (
                            user.get("user_id")
                            or user.get("id")
                        )

                    else:

                        user_id = (
                            getattr(user, "user_id", None)
                            or getattr(user, "id", None)
                        )

                    if user_id is None:

                        st.error(
                            "Login succeeded, but user ID "
                            "was not found. Please check "
                            "utils/auth.py."
                        )

                    else:

                        # Store user ID for other pages
                        st.session_state["user_id"] = user_id

                        st.success(message)

                        st.switch_page("app.py")

                else:

                    st.error(message)

            except Exception as error:

                st.error(
                    f"Login failed. Please try again. Error: {error}"
                )


# ==========================================
# REGISTER AND DASHBOARD LINKS
# ==========================================

    st.divider()

    st.page_link(
        "pages/1_Register.py",
        label="Create a new account"
    )

    st.page_link(
        "app.py",
        label="Back to dashboard"
    )
