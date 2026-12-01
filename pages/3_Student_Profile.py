
import streamlit as st

from utils.profile import get_profile, save_profile
from utils.ui import load_global_style, page_header


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Profile | careertech.ai",
    page_icon="👨‍🎓",
    layout="wide"
)

load_global_style()


# ==========================================
# LOGIN VERIFICATION
# ==========================================

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to access your profile.")
    st.stop()

user = st.session_state.get("user", {})
user_id = user.get("user_id")

if not user_id:
    st.error("User ID not found. Please log in again.")
    st.stop()


# ==========================================
# PAGE HEADER
# ==========================================

page_header(
    "Student Profile",
    "Manage your academic details, technical skills and career interests.",
    "👨‍🎓"
)

# Display success message after rerun
if st.session_state.pop("profile_save_success", False):
    st.success("Your profile has been saved successfully!")

st.success(f"Welcome, {user.get('full_name', 'Student')}!")


# ==========================================
# LOAD EXISTING PROFILE
# ==========================================

try:
    profile = get_profile(user_id)

except Exception as error:
    st.error(f"Unable to load your profile: {error}")
    st.stop()

if not profile:
    profile = {}


# ==========================================
# PROFILE OVERVIEW
# ==========================================

st.subheader("📋 Profile Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Degree",
        profile.get("degree") or "Not added"
    )

with col2:
    st.metric(
        "Department",
        profile.get("department") or "Not added"
    )

with col3:
    st.metric(
        "Graduation Year",
        profile.get("graduation_year") or "Not added"
    )

st.divider()


# ==========================================
# PROFILE FORM
# ==========================================

st.subheader("✏️ Edit Your Profile")

technical_options = [
    "Python",
    "SQL",
    "MySQL",
    "NumPy",
    "Pandas",
    "Matplotlib",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "NLP",
    "Generative AI",
    "FastAPI",
    "Streamlit"
]

programming_options = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript"
]

career_options = [
    "AI Engineer",
    "Machine Learning Engineer",
    "Data Scientist",
    "Data Analyst",
    "Data Engineer",
    "Software Developer"
]


# Convert saved comma-separated values into lists
def get_saved_options(value, available_options):
    if not value:
        return []

    return [
        item.strip()
        for item in str(value).split(",")
        if item.strip() in available_options
    ]


with st.form("student_profile_form"):

    # Academic Information
    st.markdown("### 🎓 Academic Information")

    col1, col2 = st.columns(2)

    with col1:
        college = st.text_input(
            "College Name",
            value=profile.get("college_name") or ""
        )

        degree = st.text_input(
            "Degree",
            value=profile.get("degree") or "B.Tech"
        )

    with col2:
        department = st.text_input(
            "Department",
            value=profile.get("department") or ""
        )

        graduation_year = st.number_input(
            "Graduation Year",
            min_value=2020,
            max_value=2035,
            value=int(profile.get("graduation_year") or 2027)
        )

    st.divider()

    # Technical Information
    st.markdown("### 💻 Technical Information")

    technical_skills = st.multiselect(
        "Technical Skills",
        options=technical_options,
        default=get_saved_options(
            profile.get("technical_skills"),
            technical_options
        )
    )

    programming_languages = st.multiselect(
        "Programming Languages",
        options=programming_options,
        default=get_saved_options(
            profile.get("programming_languages"),
            programming_options
        )
    )

    st.divider()

    # Career Interests
    st.markdown("### 🎯 Career Interests")

    career_interests = st.multiselect(
        "Select Your Preferred Careers",
        options=career_options,
        default=get_saved_options(
            profile.get("career_interests"),
            career_options
        )
    )

    education_details = st.text_area(
        "Education Details",
        value=profile.get("education_details") or "",
        height=120,
        placeholder="Enter your academic achievements or education details..."
    )

    submitted = st.form_submit_button(
        "💾 Save Profile",
        type="primary",
        use_container_width=True
    )


# ==========================================
# SAVE PROFILE TO MYSQL
# ==========================================

if submitted:

    profile_data = {
        "college_name": college.strip(),
        "degree": degree.strip(),
        "department": department.strip(),
        "graduation_year": int(graduation_year),
        "technical_skills": ", ".join(technical_skills),
        "programming_languages": ", ".join(programming_languages),
        "career_interests": ", ".join(career_interests),
        "education_details": education_details.strip()
    }

    try:
        save_profile(user_id, profile_data)

        st.session_state["profile_save_success"] = True

        st.rerun()

    except Exception as error:
        st.error(f"Unable to save profile: {error}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "careertech.ai | AI-Powered Career Recommendation "
    "& Personalized Skill Roadmap Platform"
)
