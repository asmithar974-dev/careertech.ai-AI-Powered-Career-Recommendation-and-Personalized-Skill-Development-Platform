
import streamlit as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.career_recommender import CareerRecommender
from utils.ui import load_global_style, page_header

st.set_page_config(
    page_title="Career Recommendation",
    page_icon="🎯",
    layout="wide"
)

load_global_style()

page_header(
    "Career Recommendation",
    "Discover technology careers that match your technical skills.",
    "🎯"
)

recommender = CareerRecommender()

available_skills = sorted(
    recommender.encoder.classes_.tolist()
)

st.subheader("Your Technical Skills")

selected_skills = st.multiselect(
    "Select the skills you know",
    available_skills,
    placeholder="Search and select skills..."
)

top_n = st.select_slider(
    "Number of recommendations",
    options=[3, 5, 7, 10],
    value=5
)

if st.button("Generate Career Recommendations"):

    if not selected_skills:
        st.warning("Please select your skills first.")

    else:
        results = recommender.recommend(
            selected_skills,
            top_n
        )

        st.divider()
        st.subheader("Recommended Technology Careers")

        for number, result in enumerate(results, 1):

            with st.container(border=True):

                st.markdown(
                    f"### {number}. {result['career']}"
                )

                col1, col2 = st.columns(2)

                col1.metric(
                    "Skill Coverage",
                    f"{result['skill_coverage']}%"
                )

                col2.metric(
                    "Skill Similarity",
                    f"{result['similarity']}%"
                )

                st.write("**Skills you already know**")

                if result["matched_skills"]:
                    st.success(
                        ", ".join(result["matched_skills"])
                    )
                else:
                    st.info("No matching skills yet.")

                st.write("**Skills to develop**")

                if result["missing_skills"]:
                    st.warning(
                        ", ".join(result["missing_skills"])
                    )
                else:
                    st.success("All listed skills matched!")

                st.progress(
                    result["skill_coverage"] / 100
                )
