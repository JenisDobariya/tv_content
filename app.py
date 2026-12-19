from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Office screen", layout="wide", initial_sidebar_state="collapsed")

# Hide Streamlit's own header, menu and footer, and remove the page padding
st.markdown(
    """
    <style>
    header, footer, #MainMenu, [data-testid="stHeader"], [data-testid="stToolbar"] {display:none !important;}
    .block-container {padding:0 !important; max-width:100% !important;}
    iframe {border:0;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).parent.joinpath("daybreak-tv.html").read_text(encoding="utf-8")

# Set height to match your TV browser window (1080 works for a 1920x1080 screen)
components.html(html, height=1080, scrolling=False)
