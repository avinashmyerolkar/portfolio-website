import streamlit as st
from core.data import SKILLS
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(page_title="Skills — Avinash Portfolio", page_icon="🧰", layout="wide")


# Sidebar (profile + socials + resume)
sidebar_profile()

# ---------- CSS for attractive skill cards ----------
st.markdown("""
<style>
.skill-card {
  border: 1px solid #e5e7eb; 
  border-radius: 14px; 
  background: #fff; 
  padding: 18px 16px; 
  margin-bottom: 20px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.04);
  transition: transform .15s ease, box-shadow .15s ease;
}
.skill-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 22px rgba(0,0,0,0.08);
}
.skill-title {
  font-size: 1.05rem; 
  font-weight: 700; 
  margin-bottom: 12px;
}
.skill-badge {
  display: inline-block;
  margin: 4px 6px 0 0; 
  padding: .25rem .65rem;
  border: 1px solid #e5e7eb;
  border-radius: 999px;
  font-size: .82rem; 
  color: #374151;
  background: #f9fafb;
  transition: background .15s ease;
}
.skill-badge:hover { background: #eef2ff; border-color: #c7d2fe; }
</style>
""", unsafe_allow_html=True)

st.title("Skills & Tools")
st.caption("Technologies and frameworks I use to build production-grade AI solutions.")

cols = st.columns(3)  # 3 skill sections per row
items = list(SKILLS.items())

for i, (category, tools) in enumerate(items):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="skill-card">
          <div class="skill-title">🧩 {category}</div>
          {"".join([f"<span class='skill-badge'>{tool}</span>" for tool in tools])}
        </div>
        """, unsafe_allow_html=True)
