"""
feedback.py
Implements a standalone "Feedback Checker" utility, used by the quiz engine
and available for any free-form question/answer pair.
"""

import streamlit as st

import config
import prompts
import utils


def check_feedback(question: str, correct_answer: str, student_answer: str) -> str:
    """Returns PyKaren's feedback text for a given Q/A pair."""
    prompt = prompts.feedback_prompt(question, correct_answer, student_answer)
    result = utils.call_gemini(prompt)
    utils.add_xp(config.XP_PER_ACTION["feedback_checked"])
    return result


def render_feedback_widget(question: str, correct_answer: str) -> None:
    """A small reusable widget: student types an answer, gets AI feedback."""
    student_answer = st.text_area("Your answer", key=f"fb_{hash(question)}")
    if st.button("✅ Check my answer", key=f"fb_btn_{hash(question)}"):
        if not student_answer.strip():
            st.warning("Type an answer first!")
            return
        with st.spinner("PyKaren is checking your answer..."):
            result = check_feedback(question, correct_answer, student_answer)
        st.markdown(result)
