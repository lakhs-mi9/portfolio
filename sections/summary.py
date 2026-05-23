import streamlit as st


def render_summary(profile):
    st.subheader("About Me")

    st.markdown(
        f"""
        <div class="card">
            <p>{profile.get('summary', '')}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
