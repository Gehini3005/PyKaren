"""
utils.py
Shared helper functions: session-state bootstrapping, the Gemini API
wrapper (with robust error handling), XP/badge helpers, and misc utilities.
"""

import json
import re
import time
from typing import Optional, Dict, Any, List

import streamlit as st

import config


# ---------------------------------------------------------------------------
# GEMINI CLIENT
# ---------------------------------------------------------------------------
_MODEL_CACHE: Dict[str, Any] = {"model": None, "name": None}


def _get_gemini_model():
    """Lazily configure and return a Gemini GenerativeModel instance.

    Tries the configured model first, then falls back through a short list
    of current model names, and as a last resort asks the API directly what
    it supports. This keeps PyKaren working even if Google retires a model
    name (e.g. the gemini-1.5-flash retirement)."""
    if not config.GEMINI_API_KEY:
        return None

    if _MODEL_CACHE["model"] is not None:
        return _MODEL_CACHE["model"]

    try:
        import google.generativeai as genai
        genai.configure(api_key=config.GEMINI_API_KEY)

        candidates = [
            config.GEMINI_MODEL,
            "gemini-2.5-flash",
            "gemini-2.0-flash",
            "gemini-flash-latest",
            "gemini-pro-latest",
        ]
        seen = set()
        for name in candidates:
            if not name or name in seen:
                continue
            seen.add(name)
            try:
                model = genai.GenerativeModel(name)
                model.generate_content("ping")  # cheap validation call
                _MODEL_CACHE.update(model=model, name=name)
                return model
            except Exception:
                continue

        # Last resort: ask the API what this key actually has access to
        try:
            for m in genai.list_models():
                methods = getattr(m, "supported_generation_methods", [])
                if "generateContent" in methods:
                    model = genai.GenerativeModel(m.name)
                    _MODEL_CACHE.update(model=model, name=m.name)
                    return model
        except Exception:
            pass

        return None
    except Exception:
        return None


def call_gemini(prompt: str, retries: int = 2) -> str:
    """
    Calls the Gemini API with the given prompt and robust error handling.
    Returns the text response, or a friendly, in-character error message.
    """
    if not config.GEMINI_API_KEY:
        return (
            "⚠️ **PyKaren can't reach Gemini yet!** No `GEMINI_API_KEY` was "
            "found in the environment. Please set it and restart the app."
        )

    model = _get_gemini_model()
    if model is None:
        return (
            "⚠️ **PyKaren had trouble starting up the AI engine.** Please "
            "check that `google-generativeai` is installed and your API key "
            "is valid."
        )

    last_error: Optional[Exception] = None
    for attempt in range(retries + 1):
        try:
            response = model.generate_content(prompt)
            text = getattr(response, "text", None)
            if text:
                return text.strip()
            return (
                "🤔 PyKaren generated an empty response. Could you try "
                "rephrasing your question?"
            )
        except Exception as exc:  # network errors, quota errors, etc.
            last_error = exc
            time.sleep(0.6 * (attempt + 1))

    return (
        "🚧 **PyKaren ran into a network or API issue** and couldn't get a "
        f"response after {retries + 1} tries. Details: `{last_error}`. "
        "Please check your connection or API key and try again."
    )


def extract_json(text: str) -> Optional[Dict[str, Any]]:
    """Extracts the first valid JSON object from a text blob, tolerating
    accidental markdown code fences from the model."""
    cleaned = re.sub(r"^```(json)?|```$", "", text.strip(), flags=re.MULTILINE).strip()
    try:
        return json.loads(cleaned)
    except Exception:
        pass
    match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            return None
    return None


# ---------------------------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------------------------
def init_session_state() -> None:
    defaults: Dict[str, Any] = {
        "student_name": "",
        "student_level": "Beginner",
        "profile_set": False,
        "xp": 0,
        "streak": 1,
        "last_active_day": None,
        "completed_topics": [],
        "badges": [],
        "quiz_scores": [],   # list of {"topic": str, "score": int, "total": int, "pct": float}
        "chat_history": [],  # list of {"role": "user"/"assistant", "content": str}
        "theme": "dark",
        "current_page": "home",
        "current_quiz": None,
        "quiz_answers": {},
        "quiz_submitted": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def add_xp(amount: int) -> None:
    st.session_state.xp = st.session_state.get("xp", 0) + amount


def mark_topic_complete(topic: str) -> None:
    if topic not in st.session_state.completed_topics:
        st.session_state.completed_topics.append(topic)
        add_xp(config.XP_PER_ACTION["topic_completed"])


def get_all_topics() -> List[str]:
    topics = []
    for path_topics in config.LEARNING_PATHS.values():
        topics.extend(path_topics)
    return topics


def progress_percentage() -> float:
    total = len(get_all_topics())
    if total == 0:
        return 0.0
    done = len(st.session_state.get("completed_topics", []))
    return round((done / total) * 100, 1)
