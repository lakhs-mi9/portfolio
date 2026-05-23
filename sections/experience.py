import streamlit as st


def render_experience(experience_data):
    st.subheader("Professional Experience")

    for exp in experience_data:
        with st.expander(f"{exp['role']} | {exp['company']}"):
            st.markdown(
                f"""
                <div class="section-card">
                    <h4>{exp['role']}</h4>
                    <p><b>{exp['company']}</b> | {exp['duration']}</p>
                    <p>{exp['description']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if exp.get("highlights"):
                for item in exp["highlights"]:
                    st.markdown(f"- {item}")