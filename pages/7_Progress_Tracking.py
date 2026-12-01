
import streamlit as st

from utils.ui import load_global_style, page_header


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Progress Tracking",
    page_icon="📈",
    layout="wide"
)

load_global_style()

page_header(
    "Learning Progress Tracking",
    "Monitor your learning activities, completed skills and weekly goals.",
    "📈"
)


# ==========================================
# INTRODUCTION
# ==========================================

st.info(
    "Progress tracking module is currently under development. "
    "The values below are placeholders, not actual saved progress."
)


# ==========================================
# LEARNING PROGRESS
# ==========================================

st.subheader("📊 Learning Progress")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Skills", "0")

with col2:
    st.metric("Completed Skills", "0")

with col3:
    st.metric("Completion", "0%")


# ==========================================
# SKILL COMPLETION
# ==========================================

st.divider()

st.subheader("✅ Skill Completion")

with st.container(border=True):
    st.write("Your completed skills will appear here.")
    st.progress(0)


# ==========================================
# WEEKLY LEARNING GOALS
# ==========================================

st.subheader("🎯 Weekly Learning Goals")

with st.container(border=True):
    st.write("Your weekly learning goals will appear here.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption("careertech.ai | Personalized Career Development Platform")
