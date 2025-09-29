import streamlit as st
from core.data import CASE_STUDIES
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(page_title="Case Studies — Avinash Portfolio", page_icon="📚", layout="wide")

# Sidebar (profile + socials + resume)
sidebar_profile()

# ---------- Minimal CSS for polished cards ----------
st.markdown("""
<style>
.cs-card { 
  border: 1px solid #e9e9ef; border-radius: 14px; background:#fff;
  padding: 16px 16px 12px; min-height: 280px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.04);
  transition: transform .15s ease, box-shadow .15s ease;
  display:flex; flex-direction:column;
}
.cs-card:hover { transform: translateY(-2px); box-shadow: 0 6px 22px rgba(0,0,0,0.08); }
.cs-title { font-size:1.05rem; font-weight:700; margin-bottom:6px; }
.cs-block { margin: 6px 0 4px; }
.cs-label { color:#6b7280; font-size:.80rem; font-weight:600; text-transform:uppercase; letter-spacing:.02em; }
.cs-text { color:#111827; font-size:.93rem; line-height:1.35rem; }
.cs-tags { margin-top: 10px; }
.cs-tag { display:inline-block; margin: 4px 6px 0 0; padding:.20rem .55rem; border:1px solid #e5e7eb; border-radius:999px; font-size:.78rem; color:#374151; background:#fafafa; }
.cs-footer { margin-top:auto; color:#6b7280; font-size:.8rem; }
.cs-emoji { margin-right:6px; }
.cs-toolbar { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px; }
.cs-chip { padding:.25rem .6rem; border:1px solid #e5e7eb; border-radius:999px; font-size:.82rem; background:#fff; cursor:pointer; }
.cs-chip.active { background:#eef2ff; border-color:#c7d2fe; }
</style>
""", unsafe_allow_html=True)

st.title("Case Studies")
st.caption("Problem → Approach → Impact, shipped to production.")

# ---------- Optional: quick filter by stack keyword ----------
all_tags = sorted({t for cs in CASE_STUDIES for t in cs.get("stack", [])})
tag_cols = st.columns(min(5, max(1, len(all_tags))))
active = st.session_state.get("cs_active_tag", "")

def chip(label, col, active_label):
    with col:
        is_active = (label == active_label)
        if st.button(label, key=f"chip_{label}", help="Filter by tag", use_container_width=False):
            st.session_state["cs_active_tag"] = "" if is_active else label
        st.markdown(f"<div class='cs-chip {'active' if is_active else ''}'></div>", unsafe_allow_html=True)

if all_tags:
    st.write("**Filter by stack:**")
    for i, t in enumerate(all_tags):
        chip(t, tag_cols[i % len(tag_cols)], active)

filtered = [cs for cs in CASE_STUDIES if not active or active in cs.get("stack", [])]

# ---------- Card renderer ----------
def case_study_tile(cs: dict):
    title = cs.get("title", "Case Study")
    problem = cs.get("problem", "")
    approach = cs.get("approach", "")
    impact = cs.get("impact", "")
    stack = cs.get("stack", [])

    st.markdown(f"""
    <div class="cs-card">
      <div class="cs-title">📚 {title}</div>
      <div class="cs-block">
        <div class="cs-label"><span class="cs-emoji">❓</span>Problem</div>
        <div class="cs-text">{problem}</div>
      </div>
      <div class="cs-block">
        <div class="cs-label"><span class="cs-emoji">🛠️</span>Approach</div>
        <div class="cs-text">{approach}</div>
      </div>
      <div class="cs-block">
        <div class="cs-label"><span class="cs-emoji">🎯</span>Impact</div>
        <div class="cs-text">{impact}</div>
      </div>
      <div class="cs-tags">
        {"".join([f"<span class='cs-tag'>{t}</span>" for t in stack])}
      </div>
      <div class="cs-footer">Case study • {', '.join(stack) if stack else 'AI / Data'}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------- Grid layout (side-by-side tiles) ----------
cols_per_row = 2  # set 3 for denser layout on desktop
for i in range(0, len(filtered), cols_per_row):
    row = filtered[i:i+cols_per_row]
    cols = st.columns(len(row), vertical_alignment="top")
    for col, cs in zip(cols, row):
        with col:
            case_study_tile(cs)
