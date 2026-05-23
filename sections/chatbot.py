import streamlit as st
import json
import openai


def local_chatbot(question, faq_data):
    question = question.lower()

    for item in faq_data:
        if item["question"].lower() in question:
            return item["answer"]

    return "Thanks for your question! Please contact Lakshmi directly for detailed discussion."


def openai_chatbot(question, profile):
    try:
        client = openai.OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

        prompt = f"""
        You are Lakshmi Prasanna's AI portfolio assistant.

        Profile:
        {json.dumps(profile)}

        Answer recruiter questions professionally.

        Question: {question}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": question},
            ]
        )

        return response.choices[0].message.content

    except Exception:
        return "OpenAI chatbot unavailable. Using FAQ mode instead."


def render_chatbot(profile, faq_data):
    st.subheader("Chat with Lakshmi AI")

    mode = st.radio(
        "Choose chatbot mode",
        ["FAQ Mode", "AI Mode"]
    )

    user_input = st.text_input(
        "Ask about experience, projects, skills..."
    )

    if st.button("Ask"):
        if user_input:
            with st.spinner("Thinking..."):
                if mode == "FAQ Mode":
                    answer = local_chatbot(user_input, faq_data)
                else:
                    answer = openai_chatbot(user_input, profile)

                st.success(answer)