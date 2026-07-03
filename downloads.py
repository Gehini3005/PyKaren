"""
downloads.py
Generates downloadable reports: quiz results, progress summary, and full
chat history, all as Markdown/text files via st.download_button.
"""

from datetime import datetime

import streamlit as st

import config
import utils
import progress


def _quiz_report_text() -> str:
    lines = [f"# {config.APP_NAME} Quiz Report", f"Generated: {datetime.now().isoformat(timespec='seconds')}", ""]
    scores = st.session_state.get("quiz_scores", [])
    if not scores:
        lines.append("No quizzes taken yet.")
    for i, s in enumerate(scores, 1):
        lines.append(f"{i}. Topic: {s['topic']} — Score: {s['score']}/{s['total']} ({s['pct']}%)")
    return "\n".join(lines)


def _progress_report_text() -> str:
    lines = [
        f"# {config.APP_NAME} Progress Report",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        "",
        f"Student: {st.session_state.student_name or 'Unnamed'}",
        f"Level: {st.session_state.student_level}",
        f"XP: {st.session_state.xp}",
        f"Streak: {st.session_state.streak} day(s)",
        f"Overall Progress: {utils.progress_percentage()}%",
        f"Average Quiz Score: {progress.average_quiz_score()}%",
        "",
        "## Completed Topics",
    ]
    if st.session_state.completed_topics:
        lines += [f"- {t}" for t in st.session_state.completed_topics]
    else:
        lines.append("- None yet")
    lines.append("\n## Badges Earned")
    if st.session_state.badges:
        lines += [f"- {b}" for b in st.session_state.badges]
    else:
        lines.append("- None yet")
    return "\n".join(lines)


def _chat_history_text() -> str:
    lines = [f"# {config.APP_NAME} Chat History", f"Generated: {datetime.now().isoformat(timespec='seconds')}", ""]
    for msg in st.session_state.get("chat_history", []):
        who = "PyKaren" if msg["role"] == "assistant" else (st.session_state.student_name or "Student")
        lines.append(f"**{who}:** {msg['content']}\n")
    if not st.session_state.get("chat_history"):
        lines.append("No chat history yet.")
    return "\n".join(lines)


def render_downloads_section() -> None:
    st.markdown("#### 📥 Downloads")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.download_button(
            "📄 Quiz Report", data=_quiz_report_text(),
            file_name="pykaren_quiz_report.md", mime="text/markdown",
            use_container_width=True,
        )
    with c2:
        st.download_button(
            "📊 Progress Report", data=_progress_report_text(),
            file_name="pykaren_progress_report.md", mime="text/markdown",
            use_container_width=True,
        )
    with c3:
        st.download_button(
            "💬 Chat History", data=_chat_history_text(),
            file_name="pykaren_chat_history.md", mime="text/markdown",
            use_container_width=True,
        )
