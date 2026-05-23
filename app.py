import streamlit as st
from utils.styles import load_css
from utils.data_loader import load_json

# Section imports
from sections.hero import render_hero
from sections.summary import render_summary
from sections.experience import render_experience
from sections.projects import render_projects
from sections.techstack import render_techstack
from sections.chatbot import render_chatbot
from sections.contact import render_contact

# Page config
st.set_page_config(
    page_title="Lakshmi Prasanna | AI/ML Engineer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load premium CSS
load_css()

# Hide Streamlit default menu/footer
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
[data-testid="collapsedControl"] {display:none;}
section[data-testid="stSidebar"] {display:none;}
</style>
""", unsafe_allow_html=True)

# Sticky Navbar
st.markdown("""
<div class="nav-bar">
    <a href="#hero">Home</a>
    <a href="#about">About</a>
    <a href="#experience">Experience</a>
    <a href="#projects">Projects</a>
    <a href="#skills">Skills</a>
    <a href="#chatbot">AI Assistant</a>
    <a href="#contact">Contact</a>
</div>
""", unsafe_allow_html=True)

# Hero
st.markdown('<div id="hero"></div>', unsafe_allow_html=True)
profile = load_json("data/profile.json")
experience_data = load_json("data/experience.json")
projects_data = load_json("data/projects.json")
skills_data = load_json("data/skills.json")
faq_data = load_json("data/chatbot_faq.json")

render_hero(profile)

# About
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
render_summary(profile)

# Experience
st.markdown('<div id="experience"></div>', unsafe_allow_html=True)
render_experience(experience_data)

# Projects
st.markdown('<div id="projects"></div>', unsafe_allow_html=True)
render_projects(projects_data)

# Skills
st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
render_techstack(skills_data)

# Chatbot
st.markdown('<div id="chatbot"></div>', unsafe_allow_html=True)
render_chatbot(profile, faq_data)

# Contact
st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
render_contact(profile)

# Footer
st.markdown("""
<div class="footer">
    <p>© 2026 Lakshmi Prasanna | AI / ML Engineer | Built with Streamlit ❤️</p>
</div>
""", unsafe_allow_html=True)