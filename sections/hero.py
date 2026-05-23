import streamlit as st
import os


def render_hero(profile):
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown(
            f"""
            <div class="hero-section">
                <div class="hero-left">
                    <h1>{profile.get('name', '')}</h1>
                    <h3>{profile.get('role', '')}</h3>
                    <p>{profile.get('tagline', '')}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        image_path = profile.get("photo", "assets/profile.png")

        if os.path.exists(image_path):
            st.image(image_path, width=220)
        else:
            st.info("Add profile.png or set 'photo' in data/profile.json")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Experience", profile.get("experience", "4+ Years"))

    with c2:
        st.metric("Projects", profile.get("projects_count", "15+"))

    with c3:
        st.metric("AI Products", profile.get("products_count", "8+"))

    st.markdown("")

    b1, b2, b3 = st.columns(3)

    with b1:
        if profile.get("linkedin"):
            st.link_button("LinkedIn", profile["linkedin"])

    with b2:
        if profile.get("github"):
            st.link_button("GitHub", profile["github"])

    with b3:
        st.info("Recruiter Ready Portfolio")