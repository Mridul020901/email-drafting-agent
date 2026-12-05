import streamlit as st

from email_agent.agent import EmailDraftingAgent
from email_agent.config import OPENROUTER_MODEL

st.set_page_config(page_title="MChat", page_icon="M")

st.title("MChat")
st.caption("Your email drafting assistant. Describe an email or ask for a revision.")

with st.sidebar:
    st.subheader("Email drafting")
    st.caption("MChat prepares drafts only. It never sends emails.")
    st.caption(f"Model: `{OPENROUTER_MODEL}`")
    if st.button("New email", use_container_width=True):
        if "agent" in st.session_state:
            st.session_state.agent.start_new_email()
        st.session_state.messages = []
        st.rerun()

if "agent" not in st.session_state:
    try:
        st.session_state.agent = EmailDraftingAgent()
    except RuntimeError as exc:
        st.error(f"Setup error: {exc}")
        st.info("Set OPENROUTER_API_KEY in your .env file, then restart MChat.")
        st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.info("Start by describing the email you want MChat to draft.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if message.get("is_error"):
            st.error(message["content"])
        else:
            st.markdown(message["content"])

instruction = st.chat_input("Describe the email you want to write...")
if instruction:
    st.session_state.messages.append({"role": "user", "content": instruction})
    with st.chat_message("user"):
        st.markdown(instruction)

    with st.chat_message("assistant"):
        with st.spinner("Drafting..."):
            try:
                draft = st.session_state.agent.draft(instruction)
            except Exception as exc:
                error = f"Could not generate the draft: {exc}"
                st.error(error)
                st.session_state.messages.append(
                    {"role": "assistant", "content": error, "is_error": True}
                )
            else:
                st.markdown(draft)
                st.session_state.messages.append(
                    {"role": "assistant", "content": draft}
                )
