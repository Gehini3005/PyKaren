"""
progress.py
Tracks XP, streaks, badge evaluation, and overall progress metrics.
"""

from datetime import date
from typing import List

import streamlit as st

import config


def evaluate_badges() -> List[str]:
    """Checks all badge conditions and awards any newly-earned badges.
    Returns the list of newly awarded badge keys."""
    newly_awarded: List[str] = []
    completed = st.session_state.get("completed_topics", [])
    scores = st.session_state.get("quiz_scores", [])
    earned = set(st.session_state.get("badges", []))

    def award(key: str):
        if key not in earned:
            earned.add(key)
            newly_awarded.append(key)

    if len(completed) >= 1:
        award("python_beginner")
    if "Loops" in completed:
        award("loop_master")
    if "Functions" in completed:
        award("function_expert")
    if any(s["pct"] >= 80 for s in scores):
        award("quiz_champion")
    if len(completed) >= 5:
        award("python_explorer")

    st.session_state.badges = list(earned)
    return newly_awarded


def update_streak() -> None:
    today = date.today().isoformat()
    last = st.session_state.get("last_active_day")
    if last is None:
        st.session_state.streak = 1
    elif last != today:
        # naive day-over-day streak bump; resets are not penalized in-session
        st.session_state.streak = st.session_state.get("streak", 1) + 1
    st.session_state.last_active_day = today


def average_quiz_score() -> float:
    scores = st.session_state.get("quiz_scores", [])
    if not scores:
        return 0.0
    return round(sum(s["pct"] for s in scores) / len(scores), 1)


def student_level_progress() -> float:
    xp = st.session_state.get("xp", 0)
    return min(100.0, round((xp % config.XP_PER_LEVEL) / config.XP_PER_LEVEL * 100, 1))
