import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from uuid import uuid4
from app.audit_logger import log_event
from app.privacy import mask_pii
from app.human_review import get_review_status, PENDING_REVIEW

import ollama
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Streamlit Ollama Chatbot",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)


def extract_model_names(models_info: list) -> tuple:
    """
    Extracts the model names from the models information.

    :param models_info: A dictionary containing the models' information.

    Return:
        A tuple containing the model names.
    """

    return tuple(model["name"] for model in models_info["models"])


def main():
    """
    The main function that runs the application.
    """
    st.subheader("Streamlit Ollama Chatbot", divider="red", anchor=False)
    st.caption(
        "AI-generated responses may contain errors. "
        "Sensitive decisions require human review."
    )


    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # required, but unused
    )

    models_info = ollama.list()
    available_models = extract_model_names(models_info)

    if available_models:
        selected_model = st.selectbox(
            "Pick a model available locally on your system ↓", available_models
        )

    else:
        st.warning("You have not pulled any model from Ollama yet!", icon="⚠️")
        st.page_link("https://ollama.com/library", label="Pull model(s) from Ollama", icon="🦙")

    message_container = st.container(height=500, border=True)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        avatar = "🤖" if message["role"] == "assistant" else "😎"
        with message_container.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])

    if prompt := st.chat_input("Enter a prompt here..."):
        request_id = str(uuid4())
        log_event("USER_REQUEST_RECEIVED", request_id)

        original_prompt = prompt
        prompt = mask_pii(prompt)

        if original_prompt != prompt:
            log_event("PII_MASKED", request_id)
            log_event("GOVERNANCE_CONTROL_TRIGGERED", request_id)
            st.info("PII detected and masked.")

        review_status = get_review_status(prompt)

        if review_status == PENDING_REVIEW:
            log_event("HUMAN_REVIEW_REQUESTED", request_id)
            log_event("GOVERNANCE_CONTROL_TRIGGERED", request_id)
            st.warning("Status: PENDING_REVIEW")
            st.info("This request requires human review.")
            return

        try:
            st.session_state.messages.append(
                {"role": "user", "content": prompt})

            message_container.chat_message("user", avatar="😎").markdown(prompt)

            with message_container.chat_message("assistant", avatar="🤖"):
                with st.spinner("Give i a moment..."):
                    stream = client.chat.completions.create(
                        model=selected_model,
                        messages=[
                            {"role": m["role"], "content": m["content"]}
                            for m in st.session_state.messages
                        ],
                        stream=True,
                    )
                # stream response
                response = st.write_stream(stream)
                log_event("AI_RESPONSE_GENERATED", request_id)
            st.session_state.messages.append(
                {"role": "assistant", "content": response})

        except Exception as e:
            log_event("AI_RESPONSE_FAILED", request_id)
            st.error("AI response failed.", icon="⛔️")


if __name__ == "__main__":
    main()