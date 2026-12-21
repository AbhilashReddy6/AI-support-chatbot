import streamlit as st
import requests
from core import build_messages, load_policy
from llm import chat

st.set_page_config(page_title="AI Support Assistant", page_icon="💬")
st.title("AI Customer Support Assistant")
st.caption("Fictional store demo • Local Ollama model")
with st.sidebar:
    st.markdown("### Sample store policy")
    st.text(load_policy())
    if st.button("Clear conversation"):
        st.session_state.history = []
        st.rerun()
if "history" not in st.session_state:
    st.session_state.history = []
for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
if question := st.chat_input("Ask about returns, shipping or refunds"):
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Generating answer..."):
                answer = chat(build_messages(st.session_state.history, question, load_policy()))
            st.write(answer)
            st.session_state.history.extend([{"role": "user", "content": question}, {"role": "assistant", "content": answer}])
        except (requests.RequestException, KeyError, ValueError):
            st.error("Could not reach the model. Start Ollama and pull llama3.2:3b.")
