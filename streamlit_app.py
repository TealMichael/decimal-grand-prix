"""Decimal Grand Prix 1.1. The entire season runs in the browser."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Decimal Grand Prix", page_icon="🏁", layout="wide")
st.html("""
<style>
[data-testid="stAppViewContainer"], [data-testid="stApp"] { background: #0b0e19; }
[data-testid="stHeader"] { display: none; }
[data-testid="stMainBlockContainer"] { padding: 0; max-width: none; }
[data-testid="stMainBlockContainer"] iframe {
    display: block;
    width: 100%;
    height: 100vh !important;
    height: 100dvh !important;
    border: none;
}
</style>
""")
# Only the two fixed method names are accepted. No learner data is sent to Python.
game = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
method = st.query_params.get("method")
if method in ("box", "standard"):
    game = game.replace("<body>", f'<body data-method="{method}">', 1)
st.iframe(game, height=820, alt="Decimal Grand Prix game")
