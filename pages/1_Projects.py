import streamlit as st
from core.data import PROJECTS
from textwrap import shorten
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(page_title="Projects — Avinash Portfolio", page_icon="📦", layout="wide")

sidebar_profile()

# ---------- Lightweight CSS for attractive cards ----------
st.markdown("""
<style>
/* grid tweaks */
.project-card { 
  border: 1px solid #e9e9ef; 
  border-radius: 14px; 
  padding: 16px 16px 12px; 
  background: #fff; 
  box-shadow: 0 2px 10px rgba(0,0,0,0.04);
  transition: transform .15s ease, box-shadow .15s ease;
  min-height: 270px; /* equal-ish height */
  display: flex; 
  flex-direction: column;
}
.project-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 22px rgba(0,0,0,0.08);
}
.card-cover {
  border-radius: 10px;
  height: 140px;
  background: linear-gradient(135deg, #f2f6ff 0%, #f7f9fc 100%);
  display:flex; align-items:center; justify-content:center;
  color:#6b7280; font-weight:600;
  margin-bottom: 12px; 
  overflow: hidden;
}
.card-title { font-size: 1.05rem; font-weight: 700; margin: 2px 0 0; }
.card-meta { color:#6b7280; font-size: .86rem; margin-bottom: 8px; }
.card-summary { color:#111827; font-size: .93rem; line-height: 1.35rem; }
.tags { margin-top: 8px; }
.tag { 
  display:inline-block; margin: 4px 6px 0 0; padding: .20rem .55rem; 
  border: 1px solid #e5e7eb; border-radius: 999px; font-size: .78rem; color:#374151;
  background: #fafafa;
}
.btn-row { margin-top: auto; display:flex; gap:8px; flex-wrap: wrap; }
a.card-btn {
  text-decoration: none; padding: .4rem .7rem; border-radius: 8px; 
  border: 1px solid #e5e7eb; font-size: .85rem;
  background: #f9fafb;
}
a.card-btn:hover { background:#eef2ff; border-color:#c7d2fe; }
</style>
""", unsafe_allow_html=True)

st.title("Projects")
st.caption("Production-grade work across Generative AI, RAG, and ML.")

# ---------- Render helper ----------
def project_tile(p: dict):
    title = p.get("title", "Project")
    role = p.get("role", "")
    period = p.get("period", "")
    summary = p.get("summary", "")
    # keep summary tight on card
    clipped = shorten(summary, width=180, placeholder="…")
    tags = p.get("tags", [])
    links = p.get("links", {})
    cover = p.get("cover")  # optional: path/url to an image
    
    # Card header / cover
    if cover:
        st.markdown(f"""
        <div class="project-card">
          <div class="card-cover"><img src="{cover}" style="width:100%;height:100%;object-fit:cover" /></div>
          <div class="card-title">{title}</div>
          <div class="card-meta">{role} · {period}</div>
          <div class="card-summary">{clipped}</div>
          <div class="tags">{"".join([f"<span class='tag'>{t}</span>" for t in tags])}</div>
          <div class="btn-row">
            {"".join([f"<a class='card-btn' href='{v}' target='_blank'>{k}</a>" for k,v in links.items()])}
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # fallback gradient cover with emoji
        st.markdown(f"""
        <div class="project-card">
          <div class="card-cover">🚀</div>
          <div class="card-title">{title}</div>
          <div class="card-meta">{role} · {period}</div>
          <div class="card-summary">{clipped}</div>
          <div class="tags">{"".join([f"<span class='tag'>{t}</span>" for t in tags])}</div>
          <div class="btn-row">
            {"".join([f"<a class='card-btn' href='{v}' target='_blank'>{k}</a>" for k,v in links.items()])}
          </div>
        </div>
        """, unsafe_allow_html=True)

# ---------- Grid layout ----------
cols_per_row = 3  # try 3 for desktop; Streamlit stacks nicely on small screens
for i in range(0, len(PROJECTS), cols_per_row):
    row = PROJECTS[i:i+cols_per_row]
    cols = st.columns(len(row), vertical_alignment="top")
    for col, project in zip(cols, row):
        with col:
            project_tile(project)
