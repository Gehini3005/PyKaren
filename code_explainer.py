"""
code_explainer.py
Implements the "Explain My Code", "Debug My Code", and "Improve My Code"
pages, all backed by Gemini.
"""

import streamlit as st

import config
import prompts
import utils

_PLACEHOLDER = "# Paste your Python code here\nfor i in range(5):\n    print(i)\n"


def render_explain_code_page() -> None:
    st.markdown("## 💻 Explain My Code")
    st.caption("Paste your Python code and PyKaren will explain it line by line.")
    code = st.text_area("Your code", value="", height=260, placeholder=_PLACEHOLDER)
    if st.button("🔍 Explain this code"):
        if not code.strip():
            st.warning("Please paste some code first.")
        else:
            with st.spinner("PyKaren is reading your code..."):
                result = utils.call_gemini(prompts.code_explain_prompt(code))
            st.markdown("---")
            st.markdown(result)
            utils.add_xp(config.XP_PER_ACTION["code_explained"])


def render_debug_code_page() -> None:
    st.markdown("## 🛠 Debug My Code")
    st.caption("Paste code that isn't working and PyKaren will help you fix it.")
    code = st.text_area("Your code", value="", height=260, placeholder=_PLACEHOLDER, key="debug_code")
    if st.button("🐞 Find and fix bugs"):
        if not code.strip():
            st.warning("Please paste some code first.")
        else:
            with st.spinner("PyKaren is debugging your code..."):
                result = utils.call_gemini(prompts.code_debug_prompt(code))
            st.markdown("---")
            st.markdown(result)
            utils.add_xp(config.XP_PER_ACTION["code_debugged"])


def render_improve_code_page() -> None:
    st.markdown("## ✨ Improve My Code")
    st.caption("Paste working code and PyKaren will suggest ways to level it up.")
    code = st.text_area("Your code", value="", height=260, placeholder=_PLACEHOLDER, key="improve_code")
    if st.button("🚀 Suggest improvements"):
        if not code.strip():
            st.warning("Please paste some code first.")
        else:
            with st.spinner("PyKaren is polishing your code..."):
                result = utils.call_gemini(prompts.code_improve_prompt(code))
            st.markdown("---")
            st.markdown(result)
            utils.add_xp(config.XP_PER_ACTION["code_improved"])
