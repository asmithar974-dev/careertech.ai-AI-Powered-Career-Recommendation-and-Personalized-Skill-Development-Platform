
import streamlit as st

from utils.ui import load_global_style, page_header


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Course Recommendation",
    page_icon="📚",
    layout="wide"
)

load_global_style()

page_header(
    "Course Recommendation",
    "Find learning resources based on your career goal and technical skills.",
    "📚"
)


# ==========================================
# INTRODUCTION
# ==========================================

st.info(
    "Course recommendation module is currently under development."
)


# ==========================================
# CAREER AND SKILL SELECTION
# ==========================================

st.subheader("🎯 Choose Your Learning Goal")

col1, col2 = st.columns(2)

with col1:
    career = st.selectbox(
        "Select your career goal",
        [
            "AI Engineer",
            "Machine Learning Engineer",
            "Data Analyst",
            "Data Scientist",
            "Data Engineer",
            "Software Developer"
        ]
    )

with col2:
    skill = st.selectbox(
        "Select a skill to learn",
        [
            "Python",
            "SQL",
            "Machine Learning",
            "Deep Learning",
            "NumPy",
            "Pandas",
            "Scikit-learn",
            "TensorFlow",
            "PyTorch"
        ]
    )


# ==========================================
# RECOMMENDATION ACTION
# ==========================================

st.divider()

st.subheader("📖 Find Learning Resources")

if st.button("Find Learning Resources", type="primary"):

    st.success("Your learning preferences have been selected.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Career Goal**")
        st.write(career)

    with col2:
        st.markdown("**Selected Skill**")
        st.write(skill)

    st.warning(
        "Course recommendations will be implemented in the next development phase."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption("careertech.ai | Personalized Career Development Platform")
