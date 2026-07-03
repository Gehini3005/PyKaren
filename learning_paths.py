"""
learning_paths.py
Renders the structured Beginner / Intermediate / Advanced learning paths and
lets students mark topics complete directly from the path view.
"""

import streamlit as st

import config
import utils


def render_learning_paths(embedded: bool = False) -> None:
    if not embedded:
        st.markdown("## 🗺 Learning Paths")
        st.caption("Follow a structured path or jump to any topic you like.")

    for path_name, topics in config.LEARNING_PATHS.items():
        done = sum(1 for t in topics if t in st.session_state.completed_topics)
        with st.expander(f"{path_name}  ·  {done}/{len(topics)} completed", expanded=(path_name == st.session_state.student_level)):
            cols = st.columns(2)
            for i, topic in enumerate(topics):
                is_done = topic in st.session_state.completed_topics
                with cols[i % 2]:
                    checked = st.checkbox(
                        f"{'✅' if is_done else '⬜'} {topic}",
                        value=is_done,
                        key=f"path_{path_name}_{topic}",
                    )
                    if checked and not is_done:
                        utils.mark_topic_complete(topic)
                        st.rerun()
