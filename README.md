# 🤖 PyKaren — Your Personal AI Python Tutor

PyKaren is an AI-powered Python tutoring platform built with Streamlit and
Google's Gemini API. It teaches Python interactively to beginners (ages
13-18) through concept explanations, real-life examples, quizzes, code
review, and a full conversational tutor — all wrapped in a glassmorphism,
gradient-driven UI with dark/light themes, XP, streaks, and badges.

## Running from this notebook (Google Colab / Jupyter)

1. Run every cell from top to bottom.
2. When prompted, enter your `GEMINI_API_KEY` (and optionally
   `NGROK_AUTH_TOKEN` — required by ngrok for tunnels that last more than a
   couple of minutes).
3. The final cell starts Streamlit in the background and prints a public
   ngrok URL — open that URL in your browser.

## Running locally (outside a notebook)

```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-key-here"
streamlit run app.py
```

## Project Structure

```
PyKaren/
├── app.py              # Entry point / router
├── config.py            # Constants, learning paths, XP rules, badges
├── prompts.py            # All Gemini prompt templates
├── ui.py                  # CSS, header, sidebar, cards, progress ring
├── chat.py                 # Full AI Tutor chat page
├── explain.py               # Explain Concept + Real-life Example pages
├── feedback.py                # Answer feedback checker
├── quiz.py                     # Quiz generator, grading, scoring
├── code_explainer.py            # Explain / Debug / Improve My Code
├── learning_paths.py             # Structured topic paths
├── progress.py                    # XP, streaks, badge evaluation
├── dashboard.py                    # Plotly analytics dashboard
├── downloads.py                     # Exportable reports
├── utils.py                          # Gemini wrapper, session state, helpers
├── requirements.txt
├── README.md
├── assets/styles.css
├── exports/
└── data/
```

## Environment Variables

| Variable            | Required | Purpose                              |
|----------------------|----------|---------------------------------------|
| `GEMINI_API_KEY`      | Yes      | Auth for Google Gemini API            |
| `NGROK_AUTH_TOKEN`     | Optional | Longer-lived ngrok tunnels in Colab   |

Never hardcode these — PyKaren only reads them from the environment.

## Notes

- If `GEMINI_API_KEY` is missing or invalid, every AI page shows a friendly
  in-character error instead of crashing.
- Quiz questions are requested from Gemini as strict JSON and parsed
  defensively; a failed generation simply asks the student to try again.
- All learning progress (XP, streak, completed topics, badges, quiz scores,
  chat history) lives in `st.session_state` for the duration of the session.
