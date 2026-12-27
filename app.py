import uuid
import streamlit as st
from agent.workflow import ask_agent
from database.db import get_items
from pipeline.voice import speech_to_text, text_to_speech

st.set_page_config(page_title="Health Voice Assistant", page_icon="🩺")

state = st.session_state
state.setdefault("thread_id", str(uuid.uuid4()))
state.setdefault("messages", [])

with st.sidebar:
    st.title("🩺 Health Assistant")
    if st.button("➕ New chat", use_container_width=True):
        state.thread_id = str(uuid.uuid4())
        state.messages = []

if not state.messages:
    st.title("How can I help you today?")
    st.caption("Type or tap the mic. General health information only, not a diagnosis.")

for role, message in state.messages:
    with st.chat_message(role):
        st.markdown(message)

prompt = st.chat_input("Message your assistant...", accept_audio=True)

if prompt:
    text = prompt.text
    if prompt.audio:
        with st.spinner("Listening..."):
            text = speech_to_text(prompt.audio.getvalue())

    if text:
        with st.chat_message("user"):
            st.markdown(text)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply = ask_agent(text, state.thread_id)
            st.markdown(reply)
        state.messages += [("user", text), ("assistant", reply)]
        st.audio(text_to_speech(reply), format="audio/mp3", autoplay=True)

with st.sidebar:
    st.divider()
    st.subheader("Your reminder and notes")
    
    items = get_items()

    if not items:
        st.info("Nothing saved yet.")
    else:
        for item in items:
            st.write(f"-> {item['kind']} :- {item['content']}")