from pathlib import Path
from typing import Dict, List
import streamlit as st
from .config import SOCIALS, SETTINGS

ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"

ASSETS_DIR.mkdir(exist_ok=True)

@st.cache_data(show_spinner=False)
def get_file_bytes(path: Path):
    return path.read_bytes() if path.exists() else None

@st.cache_data(show_spinner=False)
def svg_icon(name: str) -> str:
    icons = {
        "github": """
        <svg width='18' height='18' viewBox='0 0 24 24' fill='currentColor' xmlns='http://www.w3.org/2000/svg'>
          <path d='M12 .5a12 12 0 00-3.79 23.4c.6.11.82-.26.82-.57v-2.2c-3.34.73-4.04-1.61-4.04-1.61-.55-1.38-1.34-1.75-1.34-1.75-1.1-.75.08-.74.08-.74 1.22.09 1.87 1.25 1.87 1.25 1.08 1.86 2.83 1.32 3.52 1.01.11-.79.42-1.32.77-1.62-2.66-.3-5.46-1.33-5.46-5.9 0-1.3.47-2.36 1.24-3.19-.12-.3-.54-1.5.12-3.13 0 0 1-.32 3.3 1.22a11.45 11.45 0 016 0c2.3-1.54 3.3-1.22 3.3-1.22.66 1.63.24 2.83.12 3.13.77.83 1.24 1.89 1.24 3.19 0 4.58-2.8 5.6-5.47 5.9.43.37.81 1.1.81 2.22v3.29c0 .31.21.68.82.56A12 12 0 0012 .5z'/>
        </svg>
        """,
        "linkedin": """
        <svg width='18' height='18' viewBox='0 0 24 24' fill='currentColor' xmlns='http://www.w3.org/2000/svg'>
          <path d='M4.98 3.5C4.98 4.88 3.86 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1 4.98 2.12 4.98 3.5zM.5 8h4V24h-4V8zm7 0h3.8v2.2h.05c.53-1 1.83-2.2 3.77-2.2 4.03 0 4.77 2.65 4.77 6.1V24h-4v-6.9c0-1.65-.03-3.77-2.3-3.77-2.29 0-2.64 1.79-2.64 3.65V24h-4V8z'/>
        </svg>
        """,
        "globe": """
        <svg width='18' height='18' viewBox='0 0 24 24' fill='currentColor' xmlns='http://www.w3.org/2000/svg'>
          <path d='M12 2a10 10 0 100 20 10 10 0 000-20zm7.93 9h-3.17a15.36 15.36 0 00-1.18-5.01A8.02 8.02 0 0119.93 11zM12 4c.93 0 2.43 2.1 3.12 6H8.88C9.57 6.1 11.07 4 12 4zM4.07 11h3.17c.24-1.89.71-3.62 1.18-5.01A8.02 8.02 0 004.07 11zM7.24 13H4.07a8.02 8.02 0 004.35 5.01A15.36 15.36 0 017.24 13zM12 20c-.93 0-2.43-2.1-3.12-6h6.24C14.43 17.9 12.93 20 12 20zm3.41-1.99A8.02 8.02 0 0019.93 13h-3.17c-.24 1.89-.71 3.62-1.18 5.01z'/>
        </svg>
        """,
    }
    return icons.get(name, "")

def badge(text: str):
    st.markdown(
        f"<span style='padding:.25rem .5rem; border:1px solid #ddd; border-radius:999px; font-size:.8rem; margin-right:.35rem'>{text}</span>",
        unsafe_allow_html=True,
    )

def render_avatar(path_str: str, size: int = 160):
    path = Path(path_str)
    if not path.is_absolute():
        # Resolve relative to assets dir
        path = ASSETS_DIR / Path(path_str).name
    if path.exists() and path.stat().st_size > 0:
        st.image(str(path), width=size)
    else:
        st.warning(f"Profile photo not found: {path}")
        st.markdown(
            f"""
            <div style='width:{size}px;height:{size}px;background:#eee;border-radius:50%;
                 display:flex;align-items:center;justify-content:center;font-weight:700;
                 font-size:{int(size*0.28)}px;'>
                AY
            </div>
            """,
            unsafe_allow_html=True,
        )

def hero_intro(profile: Dict, hero: Dict):
    left, right = st.columns([6, 4], vertical_alignment="center")
    with left:
        st.title(hero.get("title", "Hello"))
        st.write(hero.get("subtitle", ""))
        st.markdown("---")
        st.markdown(f"### {profile.get('name', '')}")
        st.caption(f"{profile.get('title','')} · {profile.get('location','')}")
        for h in profile.get("highlights", []):
            st.markdown(f"- {h}")
        st.write(profile.get("about", ""))
        c1, c2, c3 = st.columns(3)
        with c1:
            st.page_link("pages/6_Contact.py", label=profile.get("cta", {}).get("Contact", "Contact"), icon="✉️")
        with c2:
            resume = (ASSETS_DIR / "AVINASH_M_YEROLKAR_SDS_Resume.pdf")
            if resume.exists():
                with open(resume, "rb") as f:
                    st.download_button(profile.get("cta", {}).get("Resume", "Download Resume"), f, file_name=resume.name)
            else:
                st.button(profile.get("cta", {}).get("Resume", "Download Resume"), disabled=True)
        with c3:
            st.link_button(profile.get("cta", {}).get("LinkedIn", "View LinkedIn"), SOCIALS["LinkedIn"])
    with right:
        #render_avatar(profile.get("photo", "assets/profilepic.jpg"), size=200)
        render_avatar("profilepic.jpg", size=200)

def project_card(p: dict):
    with st.container(border=True):
        top = st.columns([5, 2])
        with top[0]:
            st.subheader(p.get("title", "Project"))
            st.caption(f"{p.get('role', '')} · {p.get('period', '')}")
        with top[1]:
            for t in p.get("tags", []):
                badge(t)
        st.write(p.get("summary", ""))
        if p.get("highlights"):
            st.markdown("**Highlights**")
            for h in p["highlights"]:
                st.markdown(f"- {h}")
        links = p.get("links", {})
        if links:
            cols = st.columns(len(links))
            for i, (k, v) in enumerate(links.items()):
                with cols[i]:
                    st.link_button(k, v)

def case_study_card(cs: dict):
    with st.container(border=True):
        st.subheader(cs.get("title", "Case Study"))
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**Problem**")
            st.write(cs.get("problem", ""))
        with col2:
            st.markdown("**Approach**")
            st.write(cs.get("approach", ""))
        with col3:
            st.markdown("**Impact**")
            st.write(cs.get("impact", ""))
        stack = cs.get("stack", [])
        if stack:
            st.caption("Stack: " + ", ".join(stack))

def sidebar_profile():
    with st.sidebar:
        st.markdown(
            """
            <div style='display:flex; align-items:center; gap:12px;'>
                <div style='width:52px; height:52px; background:#eee; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:700;'>AY</div>
                <div>
                    <div style='font-weight:700; font-size:1rem;'>Avinash M. Yerolkar</div>
                    <div style='opacity:.8; font-size:.9rem;'>AI Engineer • Data Scientist</div>
                    <div style='opacity:.8; font-size:.85rem;'>Pune, India</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("---")
        cols = st.columns(3)
        with cols[0]:
            st.markdown(f"<a href='{SOCIALS['GitHub']}' target='_blank' style='text-decoration:none'>{svg_icon('github')} GitHub</a>", unsafe_allow_html=True)
        with cols[1]:
            st.markdown(f"<a href='{SOCIALS['LinkedIn']}' target='_blank' style='text-decoration:none'>{svg_icon('linkedin')} LinkedIn</a>", unsafe_allow_html=True)
        with cols[2]:
            st.markdown(f"<a href='{SOCIALS['Website']}' target='_blank' style='text-decoration:none'>{svg_icon('globe')} Website</a>", unsafe_allow_html=True)

        st.markdown("---")
        resume_path = ASSETS_DIR / "AVINASH_M_YEROLKAR_SDS_Resume.pdf"
        resume_bytes = get_file_bytes(resume_path)
        if resume_bytes:
            st.download_button("📄 Download Resume (PDF)", data=resume_bytes, file_name=resume_path.name)
        else:
            st.info("Place your resume at assets/Avinash_Yerolkar_Resume.pdf to enable the download button.")

def clients_logo_grid(clients: list, logos_per_row: int = 5):
    """Render a neat responsive grid of client logos."""
    if not clients:
        st.info("Add logos in assets/clients and list them in core/data.py → CLIENTS.")
        return
    for i in range(0, len(clients), logos_per_row):
        row = clients[i : i + logos_per_row]
        cols = st.columns(len(row))
        for col, c in zip(cols, row):
            with col:
                logo = Path(c.get("logo", ""))
                name = c.get("name", "Client")
                if logo.exists() and logo.stat().st_size > 0:
                    st.image(str(logo), width=160)  # <- changed here
                else:
                    st.caption("⚠️ Logo missing")
                st.caption(name)


def quick_stats(stats: List[Dict]):
    if not stats:
        return
    cols = st.columns(len(stats))
    for col, s in zip(cols, stats):
        with col:
            st.metric(label=s.get("label", "Stat"), value=s.get("value", "-"))
