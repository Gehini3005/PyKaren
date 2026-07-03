"""
app.py
Main entry point for PyKaren. Handles page config, session bootstrapping,
theming, sidebar navigation, and routing to each feature page.
"""

import streamlit as st

import config
import ui
import utils
import progress
import chat
import explain
import feedback
import quiz
import code_explainer
import learning_paths
import dashboard
import downloads


def render_home_page() -> None:
    ui.render_header()

    if not st.session_state.profile_set:
        st.markdown("### 👋 Welcome! Let's set up your profile")
        with st.form("profile_form"):
            name = st.text_input("What's your name?")
            level = st.selectbox("Your Python level", config.LEVELS)
            submitted = st.form_submit_button("🚀 Start Learning")
        if submitted and name.strip():
            st.session_state.student_name = name.strip()
            st.session_state.student_level = level
            st.session_state.profile_set = True
            progress.update_streak()
            st.rerun()
        return

    progress.update_streak()
    newly_awarded = progress.evaluate_badges()
    if newly_awarded:
        for key in newly_awarded:
            badge = next((b for b in config.BADGES if b.key == key), None)
            if badge:
                st.toast(f"{badge.icon} New badge earned: {badge.name}!", icon="🎉")

    st.markdown(f"### Welcome back, {st.session_state.student_name}! 🎉")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(
            f'<div class="pk-card pk-center">{ui.progress_ring(utils.progress_percentage())}'
            f'<div class="pk-ring-caption">Overall Progress</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        m1, m2 = st.columns(2)
        m3, m4 = st.columns(2)
        m1.markdown(ui.metric_card("Total XP", str(st.session_state.xp), "⚡"), unsafe_allow_html=True)
        m2.markdown(ui.metric_card("Day Streak", f"{st.session_state.streak} 🔥", "🔥"), unsafe_allow_html=True)
        m3.markdown(ui.metric_card("Topics Done", f"{len(st.session_state.completed_topics)}", "📘"), unsafe_allow_html=True)
        m4.markdown(ui.metric_card("Badges", f"{len(st.session_state.badges)}", "🎖"), unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🗺 Your Learning Path")
    learning_paths.render_learning_paths(embedded=True)

    st.markdown("---")
    downloads.render_downloads_section()


def render_achievements_page() -> None:
    st.markdown("## 🎖 Achievements")
    st.caption("Badges you unlock as you learn.")
    earned = set(st.session_state.badges)
    cols = st.columns(3)
    for i, badge in enumerate(config.BADGES):
        unlocked = badge.key in earned
        with cols[i % 3]:
            style = "" if unlocked else "opacity:0.35;filter:grayscale(1);"
            st.markdown(
                f"""
                <div class="pk-card pk-center" style="{style}">
                    <div style="font-size:2.4rem;">{badge.icon}</div>
                    <div style="font-weight:700;">{badge.name}</div>
                    <div class="pk-metric-label">{badge.description}</div>
                    <div style="margin-top:6px;font-size:0.75rem;color:var(--text-muted);">
                        {'✅ Unlocked' if unlocked else '🔒 Locked'}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_progress_page() -> None:
    st.markdown("## 🏆 Progress")
    st.caption("A closer look at everything you've accomplished.")
    dashboard.render_dashboard_page()
    st.markdown("---")
    st.markdown("### 🗺 Learning Paths")
    learning_paths.render_learning_paths(embedded=True)
    st.markdown("---")
    downloads.render_downloads_section()


def render_settings_page() -> None:
    st.markdown("## ⚙ Settings")
    with st.form("settings_form"):
        name = st.text_input("Name", value=st.session_state.student_name)
        level = st.selectbox(
            "Level", config.LEVELS,
            index=config.LEVELS.index(st.session_state.student_level),
        )
        submitted = st.form_submit_button("💾 Save changes")
    if submitted:
        st.session_state.student_name = name.strip() or st.session_state.student_name
        st.session_state.student_level = level
        st.success("Settings saved!")

    st.markdown("---")
    st.markdown("#### Danger Zone")
    if st.button("🔄 Reset all progress"):
        for key in [
            "xp", "streak", "completed_topics", "badges", "quiz_scores",
            "chat_history", "current_quiz", "quiz_answers", "quiz_submitted",
        ]:
            if key in st.session_state:
                del st.session_state[key]
        utils.init_session_state()
        st.success("Progress reset. Refresh to see the change.")

    if not config.GEMINI_API_KEY:
        st.warning(
            "No GEMINI_API_KEY detected in the environment. AI features "
            "won't work until it's set."
        )


PAGES = {
    "home": render_home_page,
    "tutor": chat.render_tutor_page,
    "explain": explain.render_explain_page,
    "reallife": explain.render_reallife_page,
    "explain_code": code_explainer.render_explain_code_page,
    "debug_code": code_explainer.render_debug_code_page,
    "improve_code": code_explainer.render_improve_code_page,
    "quiz": quiz.render_quiz_page,
    "dashboard": dashboard.render_dashboard_page,
    "progress": render_progress_page,
    "achievements": render_achievements_page,
    "settings": render_settings_page,
}


def main() -> None:
    st.set_page_config(
        page_title=f"{config.APP_NAME} - {config.APP_TAGLINE}",
        page_icon=config.APP_ICON,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    utils.init_session_state()
    ui.load_css()

    selected_page = ui.render_sidebar()

    if selected_page != "home":
        ui.render_header()

    page_fn = PAGES.get(selected_page, render_home_page)
    page_fn()


if __name__ == "__main__":
    main()
