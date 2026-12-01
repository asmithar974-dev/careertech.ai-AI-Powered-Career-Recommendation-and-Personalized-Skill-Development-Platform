
import streamlit as st

from utils.auth import register_user
from utils.ui import load_global_style, page_header


st.set_page_config(
    page_title="Register | careertech.ai",
    page_icon="🎓",
    layout="wide"
)

load_global_style()

left, right = st.columns([1.05, 1], gap="large")

with left:
    page_header(
        "Create Your Account",
        "Start building your career with AI-powered guidance.",
        "🚀"
    )

    st.markdown("""
    ### Join careertech.ai

    Get access to:

    - AI-based career recommendations
    - Resume and job matching
    - Personalized skill-gap analysis
    - Learning roadmaps
    - Course recommendations
    - Learning progress tracking
    """)

with right:
    st.subheader("📝 Student Registration")

    with st.form("careertech_register_form"):
        full_name = st.text_input(
            "Full Name",
            placeholder="Enter your full name"
        )

        email = st.text_input(
            "Email Address",
            placeholder="you@example.com"
        )

        password = st.text_input(
            "Create Password",
            type="password",
            help="Use at least 8 characters."
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Create Account",
            type="primary",
            use_container_width=True
        )

    if submitted:
        if not full_name.strip() or not email.strip():
            st.warning("Please fill in all required fields.")

        elif len(password) < 8:
            st.warning("Password must contain at least 8 characters.")

        elif password != confirm_password:
            st.error("Passwords do not match.")

        else:
            success, message = register_user(
                full_name,
                email,
                password
            )

            if success:
                st.success(message)
                st.info("You can now log in using your registered email.")
            else:
                st.error(message)

    st.page_link(
        "pages/2_Login.py",
        label="Already have an account? Login"
    )

    st.page_link(
        "app.py",
        label="Back to dashboard"
    )
