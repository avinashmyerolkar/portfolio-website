import os
from datetime import datetime
import streamlit as st
from core.config import SETTINGS
from core.data import HERO, PROJECTS, PROFILE
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(
    page_title=SETTINGS["page_title"],
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Sidebar (profile + socials + resume)
sidebar_profile()

# Home — Rich Intro with Photo
hero_intro(PROFILE, HERO)

st.markdown("---")
st.markdown("### Featured Projects")
for p in PROJECTS[:2]:
    project_card(p)

st.markdown("---")
st.caption(f"© {datetime.now().year} • Avinash M. Yerolkar • Built with Streamlit")
