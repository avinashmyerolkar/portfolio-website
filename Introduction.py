import pathlib
import streamlit as st
from core.data import PROFILE, CLIENTS
from core.ui import render_avatar, clients_logo_grid, quick_stats, ASSETS_DIR
from core.ui import sidebar_profile, project_card, hero_intro
from core.data import PROJECTS, PROFILE

st.set_page_config(page_title="About Me — Avinash Portfolio", page_icon="👋",layout="wide", initial_sidebar_state="expanded")

# Sidebar (profile + socials + resume)
sidebar_profile()

def show_img(path: str, *, fallback_width: int = 160):
    try:
        # Newer Streamlit supports use_container_width
        st.image(path, use_container_width=True)
    except TypeError:
        # Older versions: fall back to a fixed width
        st.image(path, width=fallback_width)

left, right = st.columns([3, 7], vertical_alignment="center")
with left:
    render_avatar("profilepic.jpg", size=200)

with right:
    st.title(PROFILE.get("name", "Avinash M. Yerolkar"))
    st.caption(f"{PROFILE.get('title','AI Engineer')} · {PROFILE.get('location','Pune, India')}")
    st.write(PROFILE.get("about", ""))

quick_stats(PROFILE.get("stats", []))

st.markdown("---")

# c1, c2, c3 = st.columns(3)
# with c1:
#     st.page_link("pages/6_Contact.py", label="Contact", icon="✉️")
# with c2:
#     resume = (ASSETS_DIR / "AVINASH_M_YEROLKAR_SDS_Resume.pdf")
#     if resume.exists():
#         with open(resume, "rb") as f:
#             st.download_button("📄 Download Resume", f, file_name=resume.name)
#     else:
#         st.button("📄 Download Resume", disabled=True)
# with c3:
#     from core.config import SOCIALS
#     st.link_button("🔗 LinkedIn", SOCIALS["LinkedIn"])

# st.markdown("---")
st.subheader("Clients & Companies I’ve worked with")
clients_logo_grid(CLIENTS, logos_per_row=5)

st.markdown("---")
st.subheader("What I’m great at")
for h in PROFILE.get("highlights", []):
    st.markdown(f"- {h}")

st.info("Tip for recruiters: Explore the Projects and Case Studies pages from the sidebar for deeper dives, metrics, and links to code.")
