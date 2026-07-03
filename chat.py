"""
chat.py
Implements the "AI Tutor" persistent-conversation page.
"""

import streamlit as st

import config
import prompts
import utils
import progress


def render_tutor_page() -> None:
    st.markdown("## 💬 AI Tutor Chat")
    st.caption(
        "Chat naturally with PyKaren. She remembers your name, level, and "
        "what you've learned so far in this session."
    )

    for msg in st.session_state.chat_history:
        avatar = "🤖" if msg["role"] == "assistant" else "🧑‍🎓"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask PyKaren anything about Python...")
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        utils.add_xp(config.XP_PER_ACTION["chat_message"])

        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(user_input)

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("PyKaren is thinking..."):
                prompt = prompts.full_tutor_prompt(
                    st.session_state.chat_history,
                    st.session_state.student_name or "student",
                    st.session_state.student_level,
                )
                reply = utils.call_gemini(prompt)
                st.markdown(reply)

        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()

    if st.session_state.chat_history:
        if st.button("🗑 Clear conversation"):
            st.session_state.chat_history = []
            st.rerun()
