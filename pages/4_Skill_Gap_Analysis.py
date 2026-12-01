
import streamlit as st

from utils.profile import get_profile
from utils.ui import load_global_style, page_header
from src.skill_gap import CAREER_SKILLS, analyze_skill_gap


# Page configuration
st.set_page_config(
    page_title="Skill Gap Analysis | careertech.ai",
    page_icon="📊",
    layout="wide"
)

# Apply global styling
load_global_style()


# Login validation
if not st.session_state.get("logged_in", False):
    st.warning("Please log in first.")
    st.stop()

user = st.session_state.get("user", {})
user_id = user.get("user_id")

if not user_id:
    st.error("User ID not found. Please log in again.")
    st.stop()


# Page header
page_header(
    "AI Skill Gap Analysis",
    "Discover the skills you already have and identify what you need to learn for your target career.",
    "📊"
)


# Load student profile
try:
    profile = get_profile(user_id)
except Exception as error:
    st.error(f"Unable to load your profile: {error}")
    st.stop()

if not profile:
    st.warning("Please create your Student Profile first.")
    st.stop()


# Get existing student skills
saved_skills = profile.get("technical_skills") or ""

student_skills = [
    skill.strip()
    for skill in saved_skills.split(",")
    if skill.strip()
]

if not student_skills:
    st.warning(
        "No technical skills found. "
        "Please add skills in your Student Profile."
    )
    st.stop()


# Career selection
st.subheader("🎯 Select Your Target Career")

selected_career = st.selectbox(
    "Choose your desired career",
    list(CAREER_SKILLS.keys())
)


# Display current skills
st.subheader("💻 Your Existing Skills")

with st.container(border=True):
    st.write(", ".join(student_skills))


# Analyze button
if st.button(
    "🔍 Analyze My Skill Gap",
    type="primary",
    use_container_width=True
):
    result = analyze_skill_gap(
        student_skills,
        selected_career
    )

    st.session_state["skill_gap_result"] = result


# Display results
result = st.session_state.get("skill_gap_result")

if result:

    # Avoid showing an earlier career's result
    if result.get("career") != selected_career:
        st.info("Click Analyze My Skill Gap to update your results for this career.")

    else:
        st.divider()

        st.header("📊 Your Analysis Results")

        # Metric cards
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Skill Coverage",
                f"{result['skill_coverage']}%"
            )

        with col2:
            st.metric(
                "Available Skills",
                result["matched_count"]
            )

        with col3:
            st.metric(
                "Missing Skills",
                result["missing_count"]
            )

        # Progress
        st.subheader("📈 Career Skill Coverage")

        coverage = result["skill_coverage"]

        st.progress(
            min(max(coverage / 100, 0.0), 1.0)
        )

        st.caption(
            f"Target career: {result['career']}"
        )

        st.divider()

        # Matched and missing skills
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Skills You Already Have")

            if result["available_skills"]:
                for skill in result["available_skills"]:
                    st.success(f"✔️ {skill}")
            else:
                st.info("No matching skills found yet.")

        with col2:
            st.subheader("📚 Skills You Need to Learn")

            if result["missing_skills"]:
                for skill in result["missing_skills"]:
                    st.warning(f"📌 {skill}")
            else:
                st.success(
                    "You have all the skills listed "
                    "for this career in the current dataset."
                )

        st.divider()

        # Required skills
        st.subheader("📋 All Required Skills")

        with st.container(border=True):
            st.write(", ".join(result["required_skills"]))

        st.info(
            "The coverage score measures skill overlap only. "
            "It does not represent job readiness or hiring probability."
        )


st.divider()

st.caption(
    "careertech.ai | AI-Powered Career Recommendation "
    "& Personalized Skill Roadmap Platform"
)
