"""
dashboard.py
Visual analytics dashboard using Plotly: XP growth, quiz performance, and
topic completion breakdown.
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st

import config
import utils
import progress


def render_dashboard_page() -> None:
    st.markdown("## 📈 Dashboard")
    st.caption("A visual snapshot of your learning journey so far.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total XP", st.session_state.xp)
    c2.metric("Topics Completed", f"{len(st.session_state.completed_topics)}/{len(utils.get_all_topics())}")
    c3.metric("Avg. Quiz Score", f"{progress.average_quiz_score()}%")
    c4.metric("Day Streak", f"🔥 {st.session_state.streak}")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Topic Completion by Path")
        rows = []
        for path_name, topics in config.LEARNING_PATHS.items():
            done = sum(1 for t in topics if t in st.session_state.completed_topics)
            rows.append({"Path": path_name, "Completed": done, "Remaining": len(topics) - done})
        df = pd.DataFrame(rows)
        fig = go.Figure()
        fig.add_bar(name="Completed", x=df["Path"], y=df["Completed"], marker_color="#7c4dff")
        fig.add_bar(name="Remaining", x=df["Path"], y=df["Remaining"], marker_color="rgba(255,255,255,0.15)")
        fig.update_layout(
            barmode="stack", template="plotly_dark", height=340,
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=-0.2),
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### Quiz Score History")
        scores = st.session_state.get("quiz_scores", [])
        if scores:
            df2 = pd.DataFrame(scores)
            df2["attempt"] = range(1, len(df2) + 1)
            fig2 = px.line(
                df2, x="attempt", y="pct", markers=True, hover_data=["topic"],
                template="plotly_dark",
            )
            fig2.update_traces(line_color="#00e0c6", marker=dict(size=9))
            fig2.update_layout(
                height=340, margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                yaxis_title="Score (%)", xaxis_title="Attempt",
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Take a quiz to see your score history here.")

    st.markdown("#### XP Breakdown")
    total_topics = len(utils.get_all_topics())
    labels = ["Topic XP", "Quiz XP (est.)", "Chat/Other XP (est.)"]
    topic_xp = len(st.session_state.completed_topics) * config.XP_PER_ACTION["topic_completed"]
    quiz_xp = sum(s["score"] for s in st.session_state.quiz_scores) * config.XP_PER_ACTION["quiz_question_correct"]
    other_xp = max(0, st.session_state.xp - topic_xp - quiz_xp)
    fig3 = px.pie(
        names=labels, values=[topic_xp, quiz_xp, other_xp], hole=0.55,
        color_discrete_sequence=["#7c4dff", "#00e0c6", "#ffb020"],
    )
    fig3.update_layout(
        template="plotly_dark", height=320,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig3, use_container_width=True)
