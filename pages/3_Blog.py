import streamlit as st
from core.data import BLOG
from core.ui import sidebar_profile, project_card, hero_intro



st.set_page_config(page_title="Blog — Avinash Portfolio", page_icon="📝")

# Sidebar (profile + socials + resume)
sidebar_profile()

st.title("Writing & Posts")
for post in BLOG:
    with st.container(border=True):
        st.subheader(post["title"])
        st.caption(post["date"])
        st.write(post["teaser"])
        if post.get("link"):
            st.link_button("Read", post["link"])
