
import streamlit as st

from src.resume_parser import extract_pdf_text
from src.job_matcher import match_resume_with_job


# Page configuration
st.set_page_config(
    page_title="Job Description Matching",
    page_icon="💼",
    layout="wide"
)


# Login verification
if not st.session_state.get("logged_in", False):
    st.warning("Please login to access Job Matching.")
    st.switch_page("pages/2_Login.py")
    st.stop()


# User information
user = st.session_state["user"]

st.title("💼 Job Description Matching")

st.write(f"Welcome, {user['full_name']}!")

st.write(
    "Compare your resume with a job description "
    "and identify the skills you need to improve."
)


# Logout
if st.sidebar.button("Logout", key="job_matching_logout"):
    st.session_state.clear()
    st.switch_page("app.py")


st.divider()


# Resume upload
st.subheader("📄 Upload Your Resume")

uploaded_resume = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"],
    key="job_matching_resume"
)


# Job description
st.subheader("📝 Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder=(
        "Example: We are looking for an AI/ML Engineer "
        "with Python, SQL, Machine Learning, "
        "Deep Learning and TensorFlow skills."
    ),
    key="job_description_input"
)


# Analyze button
if st.button(
    "🔍 Analyze Job Match",
    type="primary",
    key="analyze_job_match_button"
):

    if uploaded_resume is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            # Extract resume text
            uploaded_resume.seek(0)

            resume_text = extract_pdf_text(uploaded_resume)

            if not resume_text.strip():
                st.error(
                    "No readable text found in the PDF. "
                    "Please upload a text-based PDF."
                )
                st.stop()

            # Perform job matching
            result = match_resume_with_job(
                resume_text,
                job_description
            )

            # Save results in session
            st.session_state["job_match_result"] = result

            st.success("Job matching completed successfully!")

        except Exception as error:
            st.error(f"Job matching failed: {error}")


# Display results
if "job_match_result" in st.session_state:

    result = st.session_state["job_match_result"]

    st.divider()

    st.header("📊 Job Matching Results")

    # Resume skills
    st.subheader("💻 Skills Identified from Resume")

    st.write(", ".join(result["resume_skills"]))

    # Required skills
    st.subheader("🎯 Skills Required by the Job")

    st.write(", ".join(result["required_skills"]))

    # Metrics
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Skill Coverage",
            f"{result['skill_coverage']}%"
        )

    with col2:
        st.metric(
            "Resume-Job Similarity",
            f"{result['similarity_percent']}%"
        )

    st.divider()

    # Skill gap
    st.subheader("📚 Skill Gap Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ✅ Matched Skills")

        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                st.write(f"✔️ {skill.title()}")
        else:
            st.info("No matched skills found.")

    with col2:
        st.markdown("### ❌ Missing Skills")

        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                st.write(f"🔹 {skill.title()}")
        else:
            st.success("All identified job skills are covered!")

    # Progress bar
    st.subheader("📈 Skill Coverage Progress")

    coverage = result["skill_coverage"]

    st.progress(
        min(max(coverage / 100, 0.0), 1.0)
    )

    st.caption(
        "Skill coverage = Matched required skills / "
        "Total identified required skills × 100."
    )

    st.info(
        "Resume-job similarity is a TF-IDF and cosine "
        "similarity score. It is not a hiring probability."
    )


st.divider()

st.caption(
    "AI-Powered Career Recommendation & "
    "Personalized Skill Roadmap Platform"
)
