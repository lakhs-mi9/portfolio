# Lakshmi Prasanna – AI/ML Portfolio

A premium recruiter-grade AI portfolio built using Streamlit.

## Features

- Premium UI
- AI/ML portfolio showcase
- Expandable projects
- Dynamic JSON-driven content
- AI recruiter chatbot
- Resume download
- Responsive design
- Easy deployment

---

## Tech Stack

- Python
- Streamlit
- OpenAI API
- JSON
- Custom CSS

---

## Setup

### 1. Clone project

```bash
git clone <repo-url>
cd portfolio
```

### 2. Create virtual environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add OpenAI key

Create:

```text
.streamlit/secrets.toml
```

Add:

```toml
OPENAI_API_KEY="your-key"
```

---

### 5. Run

```bash
streamlit run app.py
```

---

## Deployment

### Streamlit Cloud

1. Push code to GitHub
2. Login to Streamlit Cloud
3. Deploy repo
4. Add secrets in app settings

---

### Render

Create:

```yaml
buildCommand: pip install -r requirements.txt
startCommand: streamlit run app.py --server.port $PORT
```

---

## Update Portfolio Content

Edit JSON files:

- data/profile.json
- data/projects.json
- data/experience.json
- data/skills.json

No code changes required.

---

## AI Chatbot

Modes:

### FAQ Mode
Free local chatbot

### AI Mode
Powered by OpenAI