"""
quiz.py
Implements the Quiz Generator page: generates MCQs via Gemini, renders them,
grades them, and updates progress/XP.
"""

import streamlit as st

import config
import prompts
import utils
import progress


def render_quiz_page() -> None:
    st.markdown("## 🎯 Quiz Time")
    st.caption("Test your knowledge with an AI-generated quiz.")

    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        topic = st.selectbox("Quiz topic", options=utils.get_all_topics())
    with col2:
        num_q = st.slider("Questions", min_value=3, max_value=10, value=5)
    with col3:
        st.write("")
        st.write("")
        generate = st.button("🎲 Generate Quiz", use_container_width=True)

    if generate:
        with st.spinner("PyKaren is writing your quiz..."):
            prompt = prompts.quiz_prompt(topic, st.session_state.student_level, num_q)
            raw = utils.call_gemini(prompt)
            data = utils.extract_json(raw)
        if not data or "questions" not in data:
            st.error(
                "PyKaren had trouble generating a valid quiz this time. "
                "Please try again."
            )
        else:
            st.session_state.current_quiz = {"topic": topic, "questions": data["questions"]}
            st.session_state.quiz_answers = {}
            st.session_state.quiz_submitted = False
            st.rerun()

    quiz = st.session_state.get("current_quiz")
    if not quiz:
        st.info("Generate a quiz above to get started!")
        return

    st.markdown(f"### Quiz: {quiz['topic']}")
    questions = quiz["questions"]

    with st.form("quiz_form"):
        for i, q in enumerate(questions):
            st.markdown(f"**{i + 1}. {q['question']}**")
            options = q.get("options", {})
            labels = [f"{k}) {v}" for k, v in options.items()]
            key_map = {f"{k}) {v}": k for k, v in options.items()}
            choice = st.radio(
                "Choose one:", labels, key=f"q_{i}", label_visibility="collapsed"
            )
            st.session_state.quiz_answers[i] = key_map.get(choice)
            st.markdown("")
        submitted = st.form_submit_button("📤 Submit Quiz")

    if submitted:
        st.session_state.quiz_submitted = True

    if st.session_state.quiz_submitted:
        _grade_and_show(quiz, questions)


def _grade_and_show(quiz, questions) -> None:
    correct_count = 0
    st.markdown("---")
    st.markdown("### 📊 Results")
    for i, q in enumerate(questions):
        student_ans = st.session_state.quiz_answers.get(i)
        correct_ans = q.get("correct_answer")
        is_correct = student_ans == correct_ans
        if is_correct:
            correct_count += 1
            utils.add_xp(config.XP_PER_ACTION["quiz_question_correct"])
            st.success(f"Q{i + 1}: Correct! ✅  {q.get('explanation', '')}")
        else:
            st.error(
                f"Q{i + 1}: Not quite. You chose {student_ans or '—'}, "
                f"correct answer is {correct_ans}. {q.get('explanation', '')}"
            )

    total = len(questions)
    pct = round((correct_count / total) * 100, 1) if total else 0.0
    st.markdown(f"## Score: {correct_count} / {total}  ({pct}%)")

    if pct >= 80:
        st.balloons()
        st.success("🏆 Excellent work! You're a Quiz Champion candidate!")

    already_logged = any(
        s["topic"] == quiz["topic"] and s["score"] == correct_count and s["total"] == total
        for s in st.session_state.quiz_scores
    )
    if not already_logged:
        st.session_state.quiz_scores.append(
            {"topic": quiz["topic"], "score": correct_count, "total": total, "pct": pct}
        )
        progress.evaluate_badges()

    if st.button("🔄 Try another quiz"):
        st.session_state.current_quiz = None
        st.session_state.quiz_submitted = False
        st.rerun()
