# pages/5_Talks_&_Certs.py
import base64
from pathlib import Path
import streamlit as st
from core.data import CERTS
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(page_title="Talks & Certs — Avinash Portfolio", page_icon="🎓", layout="wide")
# Sidebar (profile + socials + resume)
sidebar_profile()

st.title("Certifications")
st.caption("Inline, verifiable credentials displayed on-page.")

# ---------- CSS ----------
st.markdown("""
<style>
.cert-wrap {
  border: 1px solid #e5e7eb; border-radius: 14px; background: #fff;
  padding: 14px; margin-bottom: 18px; box-shadow: 0 2px 10px rgba(0,0,0,0.04);
  transition: transform .15s ease, box-shadow .15s ease;
}
.cert-wrap:hover { transform: translateY(-2px); box-shadow: 0 6px 22px rgba(0,0,0,0.08); }
.cert-head { display:flex; align-items:baseline; justify-content:space-between; gap:10px; margin-bottom:8px; }
.cert-title { font-weight:700; font-size:1.05rem; }
.cert-meta { color:#6b7280; font-size:.9rem; }
.btn-row { display:flex; flex-wrap:wrap; gap:8px; margin:8px 0 4px; }
a.btn, .btn { text-decoration:none; padding:.35rem .7rem; border:1px solid #e5e7eb; border-radius:8px; font-size:.85rem; background:#f9fafb; }
a.btn:hover { background:#eef2ff; border-color:#c7d2fe; }
.embed-frame { width:100%; border:none; border-radius:10px; }
</style>
""", unsafe_allow_html=True)

def embed_pdf_inline(pdf_path: Path, height: int = 620):
    """Embed a local PDF inline using a base64 data URI."""
    try:
        pdf_bytes = pdf_path.read_bytes()
        b64 = base64.b64encode(pdf_bytes).decode("utf-8")
        st.components.v1.html(
            f"<iframe class='embed-frame' height='{height}' src='data:application/pdf;base64,{b64}'></iframe>",
            height=height + 16,
            scrolling=False,
        )
    except Exception as e:
        st.warning(f"Could not embed PDF: {pdf_path.name} ({e})")
        with open(pdf_path, "rb") as f:
            st.download_button("Download PDF", f, file_name=pdf_path.name)

def render_cert(c: dict):
    name = c.get("name", "Certification")
    year = c.get("year", "")
    issuer = c.get("issuer", "")
    thumb = c.get("thumb", "")
    file_path = c.get("file", "") or thumb  # show file if provided, else thumb
    verify = c.get("verify_url", "")
    cred_id = c.get("credential_id", "")

    # Header + actions
    st.markdown(f"""
    <div class="cert-wrap">
      <div class="cert-head">
        <div>
          <div class="cert-title">🎓 {name}</div>
          <div class="cert-meta">{(issuer + " • ") if issuer else ""}{year}</div>
          {"<div class='cert-meta'>Credential ID: " + cred_id + "</div>" if cred_id else ""}
        </div>
        <div class="btn-row">
          {f"<a class='btn' href='{verify}' target='_blank'>Verify</a>" if verify else ""}
        </div>
      </div>
    """, unsafe_allow_html=True)

    # Inline render: image or PDF
    if file_path:
        p = Path(file_path)
        if p.exists():
            ext = p.suffix.lower()
            if ext in {".png", ".jpg", ".jpeg", ".webp"}:
                # Older Streamlit: avoid use_container_width
                st.image(str(p), width=430)  # adjust width if needed
            elif ext == ".pdf":
                embed_pdf_inline(p, height=620)
            else:
                st.info(f"Unsupported file type for inline render: {ext}. Showing download instead.")
                with open(p, "rb") as f:
                    st.download_button("Download attachment", f, file_name=p.name)
        else:
            st.warning(f"File not found: {file_path}")
    else:
        # Fallback: just a badge
        st.info("No certificate file attached. Add 'thumb' (image) or 'file' (pdf/image) in core/data.py.")

    # Close wrapper
    st.markdown("</div>", unsafe_allow_html=True)

# ---------- Grid (2 per row) ----------
cols_per_row = 2
for i in range(0, len(CERTS), cols_per_row):
    row = CERTS[i:i + cols_per_row]
    cols = st.columns(len(row), vertical_alignment="top")
    for col, cert in zip(cols, row):
        with col:
            render_cert(cert)

# Optional performance tip
st.caption("Note: Rendering many large PDFs inline can slow the page. Keep 3–6 highlights here and link out for more.")
