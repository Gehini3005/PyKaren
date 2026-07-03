"""
explain.py
Implements the "Explain Concept" and "Real-life Example" pages.
"""

import streamlit as st

import config
import prompts
import utils
import progress


def render_explain_page() -> None:
    st.markdown("## 📚 Explain a Concept")
    st.caption("Pick or type any Python topic and PyKaren will break it down simply.")

    col1, col2 = st.columns([2, 1])
    with col1:
        all_topics = utils.get_all_topics()
        topic = st.selectbox(
            "Choose a topic (or type your own below)",
            options=["-- custom topic --"] + all_topics,
        )
        custom_topic = st.text_input("Or type a custom topic", placeholder="e.g. recursion")
    with col2:
        st.write("")
        st.write("")
        go = st.button("✨ Explain it!", use_container_width=True)

    final_topic = custom_topic.strip() if custom_topic.strip() else (
        topic if topic != "-- custom topic --" else ""
    )

    if go:
        if not final_topic:
            st.warning("Please choose or type a topic first.")
        else:
            with st.spinner(f"PyKaren is preparing an explanation of '{final_topic}'..."):
                prompt = prompts.explain_concept_prompt(final_topic, st.session_state.student_level)
                result = utils.call_gemini(prompt)
            st.markdown("---")
            st.markdown(result)
            utils.add_xp(config.XP_PER_ACTION["explain_concept"])
            if final_topic in utils.get_all_topics():
                if st.button(f"✅ Mark '{final_topic}' as completed"):
                    utils.mark_topic_complete(final_topic)
                    st.success(f"Great job! '{final_topic}' marked complete. +25 XP")
                    st.rerun()


def render_reallife_page() -> None:
    st.markdown("## 🌍 Real-life Example")
    st.caption("See how a Python concept shows up in the real world.")

    all_topics = utils.get_all_topics()
    topic = st.selectbox("Choose a topic", options=all_topics, key="reallife_topic")
    go = st.button("🌍 Show me a real-life example!")

    if go:
        with st.spinner("PyKaren is thinking of a good example..."):
            prompt = prompts.real_life_example_prompt(topic, st.session_state.student_level)
            result = utils.call_gemini(prompt)
        st.markdown("---")
        st.markdown(result)
        utils.add_xp(config.XP_PER_ACTION["real_life_example"])
