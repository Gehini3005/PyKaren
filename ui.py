"""
ui.py
All shared UI chrome: CSS injection, sidebar, header, metric/progress
components, and the student-profile modal.
"""

import os
import streamlit as st

import config


def load_css() -> None:
    theme = config.THEMES[st.session_state.get("theme", "dark")]
    css_path = os.path.join(config.ASSETS_DIR, "styles.css")
    css = ""
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css = f.read()

    vars_css = f"""
    <style>
    :root {{
        --bg: {theme['bg']};
        --bg-secondary: {theme['bg_secondary']};
        --card: {theme['card']};
        --card-border: {theme['card_border']};
        --text: {theme['text']};
        --text-muted: {theme['text_muted']};
        --accent1: {theme['accent1']};
        --accent2: {theme['accent2']};
        --accent-gradient: {theme['accent_gradient']};
        --success: {theme['success']};
        --warning: {theme['warning']};
        --danger: {theme['danger']};
    }}
    {css}
    </style>
    """
    st.markdown(vars_css, unsafe_allow_html=True)


def render_header() -> None:
    st.markdown(
        f"""
        <div class="pk-header">
            <div class="pk-header-left">
                <span class="pk-logo">{config.APP_ICON}</span>
                <div>
                    <div class="pk-title">{config.APP_NAME}</div>
                    <div class="pk-subtitle">{config.APP_TAGLINE}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str, icon: str = "✨") -> str:
    return f"""
    <div class="pk-metric-card">
        <div class="pk-metric-icon">{icon}</div>
        <div class="pk-metric-value">{value}</div>
        <div class="pk-metric-label">{label}</div>
    </div>
    """


def progress_ring(percentage: float, size: int = 140) -> str:
    radius = (size / 2) - 12
    circumference = 2 * 3.14159265 * radius
    offset = circumference * (1 - percentage / 100)
    center = size / 2
    return f"""
    <svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" class="pk-ring">
        <circle cx="{center}" cy="{center}" r="{radius}" class="pk-ring-bg" stroke-width="12" fill="none"/>
        <circle cx="{center}" cy="{center}" r="{radius}" class="pk-ring-fg" stroke-width="12" fill="none"
            stroke-dasharray="{circumference}" stroke-dashoffset="{offset}"
            transform="rotate(-90 {center} {center})"/>
        <text x="50%" y="50%" class="pk-ring-text" dominant-baseline="middle" text-anchor="middle">
            {percentage}%
        </text>
    </svg>
    """


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            f'<div class="pk-sidebar-brand">{config.APP_ICON} <b>{config.APP_NAME}</b></div>',
            unsafe_allow_html=True,
        )
        if st.session_state.student_name:
            st.markdown(
                f"<div class='pk-sidebar-user'>👋 {st.session_state.student_name} "
                f"· {st.session_state.student_level}</div>",
                unsafe_allow_html=True,
            )
        st.markdown("---")

        labels = [f"{item['icon']}  {item['label']}" for item in config.NAV_ITEMS]
        keys = [item["key"] for item in config.NAV_ITEMS]
        current_index = keys.index(st.session_state.current_page) if st.session_state.current_page in keys else 0

        choice = st.radio("Navigate", labels, index=current_index, label_visibility="collapsed")
        selected_key = keys[labels.index(choice)]
        st.session_state.current_page = selected_key

        st.markdown("---")
        st.progress(min(1.0, utils_progress_percentage() / 100))
        st.caption(f"Overall progress: {utils_progress_percentage()}%  ·  XP: {st.session_state.xp}")

        theme_choice = st.toggle("🌙 Dark mode", value=(st.session_state.theme == "dark"))
        st.session_state.theme = "dark" if theme_choice else "light"

    return selected_key


def utils_progress_percentage() -> float:
    # local import to avoid a circular import at module load time
    import utils
    return utils.progress_percentage()
