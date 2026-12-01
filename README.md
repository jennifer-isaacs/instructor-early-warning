# Instructor Early Warning

A small Streamlit app that helps instructors spot students who may be falling behind, using simple rules you can read and explain.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python generate_gradebook.py     # creates sample_gradebook.csv
.venv/bin/streamlit run app.py
```

Then upload `sample_gradebook.csv` on the page.

## Flagging rules (defaults, adjustable in the sidebar)

| Rule | Fires when |
|---|---|
| Missing work | 2 or more assignments are blank |
| Low average | average of submitted work is below 70% |
| Declining | average of the last 3 submitted is at least 10 points below the first 3 |

1 rule triggered = **Medium** risk. 2 or more = **High** risk.

## Files

- `generate_gradebook.py`: makes fake data for 40 students and 10 assignments
- `risk_rules.py`: the flagging logic, kept apart from the UI
- `app.py`: the Streamlit page (upload, summary, flagged list)
- `sample_gradebook.csv`: the generated sample data
