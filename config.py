"""
config.py
Central configuration for PyKaren: API keys, model settings, constants,
learning paths, XP rules, and badge definitions.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, List

try:
    # Locally, python-dotenv loads variables from a .env file (which is
    # git-ignored and never committed) into the environment. On Streamlit
    # Community Cloud this is a harmless no-op since secrets are already
    # injected as real environment variables, and no .env file exists there.
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


# ---------------------------------------------------------------------------
# API KEYS (loaded ONLY from environment variables - never hardcoded)
# ---------------------------------------------------------------------------
GEMINI_API_KEY: str = os.environ.get("GEMINI_API_KEY", "")
NGROK_AUTH_TOKEN: str = os.environ.get("NGROK_AUTH_TOKEN", "")

# ---------------------------------------------------------------------------
# APP METADATA
# ---------------------------------------------------------------------------
APP_NAME: str = "PyKaren"
APP_TAGLINE: str = "Your Personal AI Python Tutor"
APP_ICON: str = "🤖"
GEMINI_MODEL: str = "gemini-2.5-flash"

# ---------------------------------------------------------------------------
# STUDENT LEVELS
# ---------------------------------------------------------------------------
LEVELS: List[str] = ["Beginner", "Intermediate", "Advanced"]

# ---------------------------------------------------------------------------
# LEARNING PATHS
# ---------------------------------------------------------------------------
LEARNING_PATHS: Dict[str, List[str]] = {
    "Beginner": [
        "Variables", "Data Types", "Input", "Output", "Operators",
        "If Statements", "Loops", "Functions", "Lists", "Tuples", "Dictionaries",
    ],
    "Intermediate": [
        "File Handling", "Modules", "Packages", "Exceptions",
        "OOP", "Lambda Functions", "Comprehensions",
    ],
    "Advanced": [
        "Decorators", "Generators", "Context Managers",
        "Async Programming", "APIs", "SQLite", "Testing", "Optimization",
    ],
}

# ---------------------------------------------------------------------------
# XP RULES
# ---------------------------------------------------------------------------
XP_PER_ACTION: Dict[str, int] = {
    "explain_concept": 10,
    "real_life_example": 10,
    "quiz_question_correct": 15,
    "feedback_checked": 5,
    "code_explained": 10,
    "code_debugged": 15,
    "code_improved": 15,
    "topic_completed": 25,
    "chat_message": 2,
}

XP_PER_LEVEL: int = 150  # XP required to advance a "student level ring"

# ---------------------------------------------------------------------------
# BADGES / ACHIEVEMENTS
# ---------------------------------------------------------------------------
@dataclass
class Badge:
    key: str
    name: str
    description: str
    icon: str
    condition: str  # human-readable condition, checked in progress.py


BADGES: List[Badge] = [
    Badge("python_beginner", "Python Beginner", "Completed your first topic", "🐣",
          "complete >= 1 topic"),
    Badge("loop_master", "Loop Master", "Mastered loops through practice", "🔁",
          "completed 'Loops' topic"),
    Badge("function_expert", "Function Expert", "Mastered functions", "🧩",
          "completed 'Functions' topic"),
    Badge("quiz_champion", "Quiz Champion", "Scored 80%+ on a quiz", "🏆",
          "quiz score >= 80%"),
    Badge("python_explorer", "Python Explorer", "Completed 5+ topics", "🧭",
          "complete >= 5 topics"),
]

# ---------------------------------------------------------------------------
# THEME COLORS
# ---------------------------------------------------------------------------
THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#0f1117",
        "bg_secondary": "#161925",
        "card": "rgba(255, 255, 255, 0.06)",
        "card_border": "rgba(255, 255, 255, 0.10)",
        "text": "#f5f6fa",
        "text_muted": "#9aa0ac",
        "accent1": "#7c4dff",
        "accent2": "#00e0c6",
        "accent_gradient": "linear-gradient(135deg, #7c4dff 0%, #00e0c6 100%)",
        "success": "#33d17a",
        "warning": "#ffb020",
        "danger": "#ff5c72",
    },
    "light": {
        "bg": "#f6f7fb",
        "bg_secondary": "#ffffff",
        "card": "rgba(255, 255, 255, 0.75)",
        "card_border": "rgba(15, 17, 23, 0.08)",
        "text": "#161925",
        "text_muted": "#5b6270",
        "accent1": "#6c3ff2",
        "accent2": "#00b39a",
        "accent_gradient": "linear-gradient(135deg, #6c3ff2 0%, #00b39a 100%)",
        "success": "#1e9e5a",
        "warning": "#c98200",
        "danger": "#e1435c",
    },
}

# ---------------------------------------------------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------------------------------------------------
NAV_ITEMS: List[Dict[str, str]] = [
    {"key": "home", "label": "Home", "icon": "🏠"},
    {"key": "tutor", "label": "AI Tutor", "icon": "💬"},
    {"key": "explain", "label": "Explain Concept", "icon": "📚"},
    {"key": "reallife", "label": "Real-life Example", "icon": "🌍"},
    {"key": "explain_code", "label": "Explain My Code", "icon": "💻"},
    {"key": "debug_code", "label": "Debug My Code", "icon": "🛠"},
    {"key": "improve_code", "label": "Improve My Code", "icon": "✨"},
    {"key": "quiz", "label": "Quiz", "icon": "🎯"},
    {"key": "dashboard", "label": "Dashboard", "icon": "📈"},
    {"key": "progress", "label": "Progress", "icon": "🏆"},
    {"key": "achievements", "label": "Achievements", "icon": "🎖"},
    {"key": "settings", "label": "Settings", "icon": "⚙"},
]

DATA_DIR = "data"
EXPORTS_DIR = "exports"
ASSETS_DIR = "assets"
