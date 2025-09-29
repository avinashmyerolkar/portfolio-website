import urllib.parse
import streamlit as st
from core.config import SETTINGS
from core.ui import sidebar_profile, project_card, hero_intro

st.set_page_config(page_title="Contact — Avinash Portfolio", page_icon="✉️")
# Sidebar (profile + socials + resume)
sidebar_profile()

st.title("Get in touch")
st.write("Have a role, project, or collaboration in mind? Drop a message.")

with st.form("contact_form", clear_on_submit=True):
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message", height=150)
    submitted = st.form_submit_button("Send")

if submitted:
    if not (name and email and message):
        st.error("Please fill out all fields.")
    else:
        subject = f"Portfolio Contact — {name}"
        body = f"From: {name} <{email}>\n\n{message}"
        href = f"mailto:{SETTINGS['contact_email']}?subject={urllib.parse.quote(subject)}&body={urllib.parse.quote(body)}"
        st.success("Thanks! Click below to send via your email client.")
        st.markdown(f"[📧 Open Email Draft]({href})")
