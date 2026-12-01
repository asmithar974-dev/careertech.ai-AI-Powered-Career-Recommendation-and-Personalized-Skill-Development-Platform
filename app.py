
import streamlit as st
from pathlib import Path


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="careertech.ai | Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. LOAD CSS
# ==========================================

def load_css():
    css_path = Path(__file__).parent / "assets" / "style.css"

    if css_path.exists():
        css = css_path.read_text(encoding="utf-8")
        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


load_css()


# ==========================================
# 3. SESSION STATE
# ==========================================

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

user = st.session_state.get("user", {})

if not isinstance(user, dict):
    user = {}

student_name = (
    user.get("full_name")
    or user.get("username")
    or user.get("name")
    or "Student"
)


# ==========================================
# 4. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    # BRAND
    st.markdown(
        """
        <div style="padding: 10px 0 15px 0;">
            <h1 style="color:#7057D9; font-size:27px;">
                🎓 careertech.ai
            </h1>
            <p style="color:gray; font-size:13px;">
                AI Career Intelligence Platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    # MAIN MENU
    st.markdown("**🏠 MAIN MENU**")

    st.page_link(
        "app.py",
        label="Dashboard",
        icon="🏠"
    )

    st.divider()

    # CAREER INTELLIGENCE
    st.markdown("**🚀 CAREER INTELLIGENCE**")

    st.page_link(
        "pages/1_Career_Recommendation.py",
        label="Career Recommendation",
        icon="🎯"
    )

    st.page_link(
        "pages/2_Job_Matching.py",
        label="Job Matching",
        icon="💼"
    )

    st.divider()

    # STUDENT DEVELOPMENT
    st.markdown("**🎓 STUDENT DEVELOPMENT**")

    st.page_link(
        "pages/3_Student_Profile.py",
        label="Student Profile",
        icon="👤"
    )

    st.page_link(
        "pages/4_Skill_Gap_Analysis.py",
        label="Skill Gap Analysis",
        icon="📊"
    )

    st.page_link(
        "pages/5_Learning_Roadmap.py",
        label="Learning Roadmap",
        icon="🗺️"
    )

    st.page_link(
        "pages/6_Course_Recommendation.py",
        label="Course Recommendation",
        icon="📚"
    )

    st.page_link(
        "pages/7_Progress_Tracking.py",
        label="Progress Tracking",
        icon="📈"
    )

    st.divider()

    # ACCOUNT
    st.markdown("**👤 ACCOUNT**")

    if st.session_state["logged_in"]:

        st.success("Account Active")

        if st.button(
            "Logout",
            icon="🚪",
            use_container_width=True
        ):

            for key in list(st.session_state.keys()):
                del st.session_state[key]

            st.rerun()

    else:

        st.page_link(
            "pages/2_Login.py",
            label="Login",
            icon="🔐"
        )

        st.page_link(
            "pages/1_Register.py",
            label="Register",
            icon="📝"
        )


# ==========================================
# 5. DASHBOARD HEADER
# ==========================================

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #5145CD, #8065DC);
        padding: 30px;
        border-radius: 16px;
        margin-bottom: 25px;
    ">
        <h1 style="color:white; margin:0;">
            Welcome to careertech.ai 🚀
        </h1>
        <p style="color:#EAE7FF; font-size:16px;">
            Your AI-powered career intelligence and
            personalized learning platform.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state["logged_in"]:

    st.write(
        f"Welcome back, **{student_name}!** "
        "Continue building your career with AI-powered insights."
    )

else:

    st.write(
        "Discover suitable careers, analyze job requirements "
        "and develop the technical skills needed for your future."
    )


# ==========================================
# 6. DASHBOARD OVERVIEW
# ==========================================

st.header("📊 Dashboard Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Available Career Tools",
        "02"
    )

with col2:
    account_status = (
        "Active"
        if st.session_state["logged_in"]
        else "Guest"
    )

    st.metric(
        "Account Status",
        account_status
    )

with col3:
    st.metric(
        "Platform",
        "Ready"
    )


# ==========================================
# 7. CAREER INTELLIGENCE
# ==========================================

st.divider()

st.header("🚀 Career Intelligence")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):

        st.subheader("🎯 Career Recommendation")

        st.write(
            "Discover suitable career opportunities based "
            "on your technical skills and interests."
        )

        st.markdown("""
        - Career role suggestions
        - Skill-based matching
        - Career recommendations
        """)

        st.page_link(
            "pages/1_Career_Recommendation.py",
            label="Explore Career Recommendation",
            icon="🎯",
            use_container_width=True
        )


with col2:

    with st.container(border=True):

        st.subheader("💼 Job Matching")

        st.write(
            "Analyze your resume against job descriptions "
            "and identify relevant skills."
        )

        st.markdown("""
        - Resume PDF analysis
        - Skill extraction
        - Job matching score
        """)

        st.page_link(
            "pages/2_Job_Matching.py",
            label="Analyze Job Description",
            icon="💼",
            use_container_width=True
        )


# ==========================================
# 8. STUDENT DEVELOPMENT
# ==========================================

st.divider()

st.header("🎓 Student Development")

col1, col2 = st.columns(2)

with col1:

    with st.container(border=True):

        st.subheader("👤 Student Profile")

        st.write(
            "Manage your personal information, education "
            "and technical skills."
        )

        st.markdown("""
        - Personal details
        - Education information
        - Technical skills
        """)

        st.page_link(
            "pages/3_Student_Profile.py",
            label="Manage Student Profile",
            icon="👤",
            use_container_width=True
        )


with col2:

    with st.container(border=True):

        st.subheader("📊 Skill Gap Analysis")

        st.write(
            "Compare your existing skills with career "
            "requirements and identify missing skills."
        )

        st.markdown("""
        - Available skills
        - Missing skills
        - Skill coverage percentage
        """)

        st.page_link(
            "pages/4_Skill_Gap_Analysis.py",
            label="Analyze Skill Gap",
            icon="📊",
            use_container_width=True
        )


# ==========================================
# 9. LEARNING AND PROGRESS
# ==========================================

st.divider()

st.header("🌟 Learning and Progress")

col1, col2, col3 = st.columns(3)

with col1:

    with st.container(border=True):

        st.subheader("🗺️ Learning Roadmap")

        st.write(
            "Create a weekly learning plan for your missing skills."
        )

        st.page_link(
            "pages/5_Learning_Roadmap.py",
            label="Open Learning Roadmap",
            use_container_width=True
        )


with col2:

    with st.container(border=True):

        st.subheader("📚 Course Recommendation")

        st.write(
            "Find learning resources based on your career goals."
        )

        st.page_link(
            "pages/6_Course_Recommendation.py",
            label="Explore Courses",
            use_container_width=True
        )


with col3:

    with st.container(border=True):

        st.subheader("📈 Progress Tracking")

        st.write(
            "Monitor your learning progress and completed skills."
        )

        st.page_link(
            "pages/7_Progress_Tracking.py",
            label="Track Progress",
            use_container_width=True
        )



# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<h3 style='color:#7057D9; text-align:center;'>"
    "🎓 careertech.ai"
    "</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<div style='text-align:center;'>"
    "AI-Powered Career Recommendation and "
    "Personalized Skill Development Platform"
    "</div>",
    unsafe_allow_html=True
)

st.caption(
    "Built with Python | Streamlit | Scikit-learn | MySQL"
)

st.caption("© 2026 careertech.ai")
