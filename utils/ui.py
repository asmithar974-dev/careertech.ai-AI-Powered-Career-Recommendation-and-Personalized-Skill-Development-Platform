
import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def load_global_style():
    css_file = BASE_DIR / "assets" / "style.css"

    if css_file.exists():
        css = css_file.read_text(encoding="utf-8")

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


def page_header(title, subtitle, icon="🚀"):
    st.markdown(
        f"""
        <div class="career-page-header" style="
            padding: 25px;
            border-radius: 18px;
            background: linear-gradient(
                120deg,
                #191735,
                #5141C9
            );
            margin-bottom: 25px;
        ">
            <h1>
                {icon} {title}
            </h1>
            <p style="
                font-size: 16px;
                margin-bottom: 0;
            ">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def metric_card(title, value, description=""):
    st.markdown(
        f"""
        <div style="
            background: white;
            padding: 20px;
            border: 1px solid #E8E5F5;
            border-radius: 15px;
        ">
            <p style="color: #77758F; margin: 0;">
                {title}
            </p>
            <h2 style="color: #5141C9; margin: 8px 0;">
                {value}
            </h2>
            <small style="color: #77758F;">
                {description}
            </small>
        </div>
        """,
        unsafe_allow_html=True
    )
