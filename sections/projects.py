import streamlit as st


def render_projects(projects_data):
    """Render a list of projects. Expects `projects_data` to be an iterable of dicts."""
    st.subheader("Projects")

    if not projects_data:
        st.info("No projects to show yet.")
        return

    for project in projects_data:
        title = project.get('title', 'Project')
        description = project.get('description', '')
        tech = project.get('tech_stack', []) or []

        with st.expander(title):
            st.markdown(
                f"""
                <div class="card">
                    <h4>{title}</h4>
                    <p>{description}</p>
                    <p><b>Tech:</b> {', '.join(tech)}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
