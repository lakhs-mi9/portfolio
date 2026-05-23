import streamlit as st
import os


def render_contact(profile):
    st.subheader("📬 Contact")

    col1, col2 = st.columns(2)

    with col1:
        if profile.get("linkedin"):
            st.link_button("LinkedIn", profile["linkedin"])

        if profile.get("github"):
            st.link_button("GitHub", profile["github"])

    with col2:
        st.markdown(f"📧 {profile.get('email', 'placeholder@email.com')}")
        st.markdown(f"📍 {profile.get('location', 'India')}")

    resume_path = profile.get("resume_path", "assets/resume.pdf")

    if os.path.exists(resume_path):
        with open(resume_path, "rb") as file:
            st.download_button(
                label="Download Resume",
                data=file,
                file_name="Lakshmi_Prasanna_Resume.pdf",
                mime="application/pdf"
            )
    else:
        st.info("Resume placeholder not added yet.")


        