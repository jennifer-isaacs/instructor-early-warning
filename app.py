"""
Instructor Early Warning - Streamlit web page.

Upload a gradebook CSV and see which students are at risk, and why.

Run:  streamlit run app.py
"""

import os

import pandas as pd
import streamlit as st

from review_screen import render_review
from risk_rules import DEFAULTS, flag_students

st.set_page_config(page_title="Instructor Early Warning", layout="wide")
st.title("Instructor Early Warning")
st.write(
    "Upload a gradebook CSV to find students who may need a check-in. "
    "Each flag shows the rule that triggered it."
)

# --- Sidebar: let the instructor tune the rules ---
st.sidebar.header("Flagging rules")
settings = {
    "max_missing": st.sidebar.number_input(
        "Flag if missing at least N assignments", 1, 10, DEFAULTS["max_missing"]),
    "min_average": st.sidebar.slider(
        "Flag if average is below (%)", 0, 100, DEFAULTS["min_average"]),
    "decline_points": st.sidebar.slider(
        "Flag if recent average drops by at least (pts)", 1, 50, DEFAULTS["decline_points"]),
    "window": DEFAULTS["window"],
}
st.sidebar.caption(
    f"Decline compares the first {DEFAULTS['window']} submitted assignments "
    f"with the last {DEFAULTS['window']}. Blank cells count as missing."
)

# --- Upload ---
uploaded = st.file_uploader(
    "Gradebook CSV (columns: student_id, student_name, A1, A2, ...)", type="csv")

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_gradebook.csv")

if uploaded is not None:
    st.session_state.use_sample = False  # an uploaded file always wins over the sample
elif not st.session_state.get("use_sample"):
    st.info("Upload a gradebook CSV to begin, or try the app with a sample class of 40 "
            "made-up students.")
    if st.button("Try it with sample data", type="primary"):
        st.session_state.use_sample = True
        st.rerun()
    st.stop()

if uploaded is not None:
    gradebook = pd.read_csv(uploaded)
else:
    gradebook = pd.read_csv(SAMPLE_FILE)
    st.success("Showing the sample gradebook: 40 made-up students, 10 assignments. "
               "Upload your own CSV above to replace it.")

required = {"student_id", "student_name"}
if not required.issubset(gradebook.columns):
    st.error("The CSV needs `student_id` and `student_name` columns, followed by assignment columns.")
    st.stop()

results = flag_students(gradebook, settings)

# --- Summary numbers ---
high = (results["risk_level"] == "High").sum()
medium = (results["risk_level"] == "Medium").sum()
col1, col2, col3 = st.columns(3)
col1.metric("Students", len(results))
col2.metric("High risk (2+ flags)", high)
col3.metric("Medium risk (1 flag)", medium)

# --- At-risk list, highest risk first ---
st.subheader("Flagged students")
order = {"High": 0, "Medium": 1, "On track": 2}
flagged = (
    results[results["risk_level"] != "On track"]
    .sort_values(by="risk_level", key=lambda s: s.map(order))
)

if flagged.empty:
    st.success("No students are flagged with the current rules.")
else:
    st.dataframe(
        flagged, hide_index=True, width="stretch",
        column_config={"reasons": st.column_config.TextColumn("Why flagged", width="large")},
    )
    # --- Draft and review check-in messages (never sent automatically) ---
    render_review(flagged)

# --- Everything else, for reference ---
with st.expander("All students"):
    st.dataframe(results, hide_index=True, width="stretch")

with st.expander("Raw gradebook"):
    st.dataframe(gradebook, hide_index=True, width="stretch")
