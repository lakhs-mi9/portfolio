import streamlit as st


def load_css():
    st.markdown("""
    <style>

    /* Global */
    html {
        scroll-behavior: smooth;
    }

    body {
        background: linear-gradient(180deg, #020617, #0f172a);
        color: white;
        font-family: 'Inter', sans-serif;
    }

    .main {
        padding-top: 1rem;
    }

    section {
        animation: fadeUp 1s ease;
    }

    /* Navbar */
    .nav-bar {
        position: sticky;
        top: 0;
        z-index: 9999;
        display: flex;
        justify-content: center;
        gap: 2rem;
        padding: 1rem;
        background: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(15px);
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }

    .nav-bar a {
        color: white;
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .nav-bar a:hover {
        color: #38bdf8;
        transform: translateY(-2px);
    }

    /* Section spacing */
    .section-container {
        padding: 5rem 2rem;
        margin-bottom: 3rem;
    }

    /* Premium cards */
    .glass-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.08);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        transition: all 0.4s ease;
    }

    .glass-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 40px rgba(56,189,248,0.25);
    }

    /* Hero */
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-subtitle {
        font-size: 1.4rem;
        color: #cbd5e1;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 999px;
        padding: 0.7rem 1.8rem;
        border: none;
        background: linear-gradient(90deg, #38bdf8, #6366f1);
        color: white;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(56,189,248,0.4);
    }

    /* Skill chips */
    .skill-chip {
        display: inline-block;
        padding: 0.6rem 1rem;
        margin: 0.4rem;
        border-radius: 999px;
        background: rgba(56,189,248,0.15);
        color: #38bdf8;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .skill-chip:hover {
        background: #38bdf8;
        color: white;
        transform: scale(1.05);
    }

    /* Timeline cards */
    .timeline-card {
        border-left: 4px solid #38bdf8;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        background: rgba(255,255,255,0.05);
        border-radius: 18px;
        transition: all 0.3s ease;
    }

    .timeline-card:hover {
        transform: translateX(8px);
        box-shadow: 0 8px 24px rgba(56,189,248,0.2);
    }

    /* Project cards */
    .project-card {
        padding: 2rem;
        border-radius: 24px;
        background: rgba(255,255,255,0.05);
        transition: all 0.4s ease;
        border: 1px solid rgba(255,255,255,0.08);
    }

    .project-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 12px 32px rgba(99,102,241,0.3);
    }

    /* Chatbot */
    .chatbot-box {
        padding: 2rem;
        border-radius: 24px;
        background: rgba(56,189,248,0.08);
        border: 1px solid rgba(56,189,248,0.2);
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #94a3b8;
        margin-top: 4rem;
        border-top: 1px solid rgba(255,255,255,0.08);
    }

    /* Animations */
    @keyframes fadeUp {
        from {
            opacity: 0;
            transform: translateY(40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-thumb {
        background: #38bdf8;
        border-radius: 10px;
    }

    ::-webkit-scrollbar-track {
        background: #0f172a;
    }

    /* Mobile responsive */
    @media (max-width: 768px) {
        .hero-title {
            font-size: 2.4rem;
        }

        .nav-bar {
            gap: 1rem;
            flex-wrap: wrap;
            padding: 0.8rem;
        }

        .nav-bar a {
            font-size: 0.9rem;
        }
    }

    </style>
    """, unsafe_allow_html=True)