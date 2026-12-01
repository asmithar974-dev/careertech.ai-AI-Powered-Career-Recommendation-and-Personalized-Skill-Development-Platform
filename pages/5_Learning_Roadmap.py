
import streamlit as st

from utils.profile import get_profile
from utils.ui import load_global_style, page_header
from src.skill_gap import CAREER_SKILLS, analyze_skill_gap


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Learning Roadmap | careertech.ai",
    page_icon="🗺️",
    layout="wide"
)

load_global_style()

page_header(
    "Personalized Learning Roadmap",
    "Follow a structured learning plan based on your career goal and skill gaps.",
    "🗺️"
)


# ==========================================
# LOGIN VERIFICATION
# ==========================================

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to access your learning roadmap.")
    st.stop()

user = st.session_state.get("user")

if not user:
    st.error("User information not found. Please log in again.")
    st.stop()

# Get user ID from login information
if isinstance(user, dict):
    user_id = user.get("user_id") or user.get("id")
else:
    user_id = (
        getattr(user, "user_id", None)
        or getattr(user, "id", None)
    )

if not user_id:
    st.error(
        "User ID is missing from your login information. "
        "Please check the user ID returned by your authentication module."
    )
    st.stop()


# ==========================================
# LOAD STUDENT PROFILE
# ==========================================

try:
    profile = get_profile(user_id)

except Exception as error:
    st.error(f"Unable to load your profile: {error}")
    st.stop()

if not profile:
    st.warning("Please complete your Student Profile first.")
    st.stop()

saved_skills = profile.get("technical_skills") or ""

if isinstance(saved_skills, str):
    student_skills = [
        skill.strip()
        for skill in saved_skills.split(",")
        if skill.strip()
    ]
else:
    student_skills = list(saved_skills)

if not student_skills:
    st.warning(
        "No technical skills found. "
        "Please add your technical skills in Student Profile."
    )
    st.stop()


# ==========================================
# CAREER SELECTION
# ==========================================

st.divider()

st.subheader("🎯 Choose Your Career Goal")

career_options = list(CAREER_SKILLS.keys())

career = st.selectbox(
    "Select your target career",
    career_options,
    key="roadmap_career"
)


# ==========================================
# SKILL GAP ANALYSIS
# ==========================================

try:
    result = analyze_skill_gap(student_skills, career)

except Exception as error:
    st.error(f"Skill analysis failed: {error}")
    st.stop()

missing_skills = result["missing_skills"]
available_skills = result["available_skills"]
total_skills = result["total_skills"]


# ==========================================
# SKILL OVERVIEW
# ==========================================

st.divider()

st.subheader("📊 Your Skill Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Required Skills", total_skills)

with col2:
    st.metric("Skills You Have", len(available_skills))

with col3:
    st.metric("Skills to Learn", len(missing_skills))

st.progress(
    result["skill_coverage"] / 100,
    text=f"Current Skill Coverage: {result['skill_coverage']}%"
)


# ==========================================
# LEARNING PLAN
# ==========================================

st.divider()

st.subheader("📚 Your Personalized Learning Plan")

if not missing_skills:

    st.success(
        "Congratulations! You have all the skills listed "
        "for this career in your Student Profile."
    )

    st.info(
        "Continue practising through projects and real-world applications."
    )

    st.stop()


st.write(
    "Your missing skills are arranged into a weekly learning plan. "
    "Complete the activities and mark each skill as finished."
)

weeks = st.slider(
    "Choose your learning duration (weeks)",
    min_value=2,
    max_value=12,
    value=6
)


# ==========================================
# DISTRIBUTE SKILLS INTO WEEKS
# ==========================================

weekly_skills = [[] for _ in range(weeks)]

for index, skill in enumerate(missing_skills):
    weekly_skills[index % weeks].append(skill)


# ==========================================
# LEARNING CONTENT
# ==========================================

learning_details = {

    "Python": (
        "Learn variables, loops, functions, OOP and file handling.",
        "Build a Python program for student marks analysis."
    ),

    "NumPy": (
        "Learn arrays, indexing, slicing and numerical operations.",
        "Create a NumPy program for statistical calculations."
    ),

    "Pandas": (
        "Learn DataFrames, filtering, grouping and data cleaning.",
        "Perform exploratory data analysis on a CSV dataset."
    ),

    "Machine Learning": (
        "Learn supervised learning, unsupervised learning and evaluation.",
        "Build a student placement prediction model."
    ),

    "Deep Learning": (
        "Learn neural networks, activation functions and backpropagation.",
        "Build a basic neural network classifier."
    ),

    "TensorFlow": (
        "Learn tensors, Keras and model training.",
        "Build an image classification model."
    ),

    "PyTorch": (
        "Learn tensors, datasets, neural networks and training loops.",
        "Build a simple image classification model."
    ),

    "SQL": (
        "Learn SELECT, JOIN, GROUP BY and subqueries.",
        "Create and query a student database."
    ),

    "Scikit-learn": (
        "Learn preprocessing, model training and evaluation.",
        "Compare two machine learning algorithms."
    ),

    "Model Deployment": (
        "Learn FastAPI, model serialization and API testing.",
        "Deploy a machine learning model using FastAPI."
    ),

    "Excel": (
        "Learn formulas, sorting, filtering and pivot tables.",
        "Create a student performance analysis report."
    ),

    "Power BI": (
        "Learn Power Query, relationships and DAX basics.",
        "Build an interactive sales dashboard."
    ),

    "Statistics": (
        "Learn mean, median, probability and hypothesis testing.",
        "Perform statistical analysis on a dataset."
    ),

    "Matplotlib": (
        "Learn line plots, bar charts, histograms and customization.",
        "Visualize a dataset using different charts."
    ),

    "Data Visualization": (
        "Learn chart selection and visual storytelling.",
        "Prepare a data visualization report."
    ),

    "MySQL": (
        "Learn database design, joins and constraints.",
        "Design a relational database for a small application."
    ),

    "ETL": (
        "Learn extract, transform and load processes.",
        "Build a Python ETL pipeline."
    ),

    "Data Warehousing": (
        "Learn fact tables, dimension tables and star schemas.",
        "Design a simple data warehouse."
    ),

    "Apache Spark": (
        "Learn Spark DataFrames and distributed processing.",
        "Process a sample dataset using PySpark."
    ),

    "Cloud Computing": (
        "Learn cloud fundamentals, storage and computing services.",
        "Deploy a small data application on a cloud platform."
    ),

    "Data Pipelines": (
        "Learn pipeline design, scheduling and data validation.",
        "Create an automated data processing pipeline."
    ),

    "Java": (
        "Learn Java syntax, OOP, arrays and collections.",
        "Build a simple Java management application."
    ),

    "Data Structures": (
        "Learn arrays, linked lists, stacks, queues and trees.",
        "Implement basic data structures in Python or Java."
    ),

    "Algorithms": (
        "Learn searching, sorting and problem-solving techniques.",
        "Solve beginner-level algorithm problems."
    ),

    "HTML": (
        "Learn page structure, forms and semantic HTML.",
        "Create a personal portfolio webpage."
    ),

    "CSS": (
        "Learn selectors, layouts, Flexbox and responsive design.",
        "Style your portfolio webpage."
    ),

    "JavaScript": (
        "Learn variables, functions, events and DOM manipulation.",
        "Create an interactive webpage."
    ),

    "Git": (
        "Learn repositories, commits, branches and GitHub.",
        "Upload a project to GitHub using Git."
    )
}


# ==========================================
# WEEKLY LEARNING SCHEDULE
# ==========================================

st.divider()

st.subheader("🗓️ Weekly Learning Schedule")

for week_index, skills in enumerate(weekly_skills):

    if not skills:
        continue

    with st.expander(
        f"Week {week_index + 1} - {', '.join(skills)}",
        expanded=(week_index == 0)
    ):

        for skill in skills:

            description, assignment = learning_details.get(
                skill,
                (
                    f"Study the fundamentals and practical applications of {skill}.",
                    f"Complete a small practical project using {skill}."
                )
            )

            st.markdown(f"### 📘 {skill}")

            st.write("**What to learn:**")
            st.write(description)

            st.write("**Practical assignment:**")
            st.write(assignment)

            st.checkbox(
                f"Mark {skill} as completed",
                key=f"roadmap_{career}_{skill}"
            )

            st.divider()


# ==========================================
# LEARNING PROGRESS
# ==========================================

st.subheader("📈 Your Learning Progress")

completed_count = sum(
    1
    for skill in missing_skills
    if st.session_state.get(
        f"roadmap_{career}_{skill}",
        False
    )
)

total_missing = len(missing_skills)

progress_percentage = (
    completed_count / total_missing * 100
    if total_missing else 0
)

st.progress(
    progress_percentage / 100,
    text=f"Learning Progress: {progress_percentage:.1f}%"
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Completed Skills", completed_count)

with col2:
    st.metric(
        "Remaining Skills",
        total_missing - completed_count
    )

if completed_count == total_missing:
    st.balloons()
    st.success(
        "Congratulations! You completed this learning roadmap."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "careertech.ai | Personalized Career Development Platform"
)
