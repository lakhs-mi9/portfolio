import streamlit as st


def render_techstack(skills_data):
    st.subheader("Tech Stack")

    for category, skills in skills_data.items():
        st.markdown(f"### {category}")

        chips = ""
        for s in skills:
            chips += f"<span class=\"skill-chip\">{s}</span>"

        st.markdown(chips, unsafe_allow_html=True)
