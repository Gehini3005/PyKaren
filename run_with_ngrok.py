"""
Optional helper: run PyKaren locally and expose it publicly via ngrok,
without needing Colab or a notebook. Requires GEMINI_API_KEY (and
optionally NGROK_AUTH_TOKEN) to be set in your .env file.

Usage:
    python run_with_ngrok.py
"""

import os
import subprocess
import sys
import time

from dotenv import load_dotenv
from pyngrok import ngrok

load_dotenv()

if os.environ.get("NGROK_AUTH_TOKEN"):
    ngrok.set_auth_token(os.environ["NGROK_AUTH_TOKEN"])

subprocess.run(["pkill", "-f", "streamlit run app.py"], capture_output=True)
time.sleep(1)

log = open("streamlit.log", "w")
proc = subprocess.Popen(
    [sys.executable, "-m", "streamlit", "run", "app.py",
     "--server.port", "8501", "--server.headless", "true"],
    stdout=log, stderr=subprocess.STDOUT,
)
time.sleep(6)

public_url = ngrok.connect(8501, "http")
print("PyKaren is live at:", public_url)
print("Press Ctrl+C to stop.")

try:
    proc.wait()
except KeyboardInterrupt:
    for tunnel in ngrok.get_tunnels():
        ngrok.disconnect(tunnel.public_url)
    proc.terminate()
    print("Stopped.")
