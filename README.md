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

## Check-in message drafts (Claude API)

Below the flagged list, click **Draft messages with Claude**. Claude (`claude-opus-5-5`) writes a short, supportive message for each flagged student that names the specific issue and suggests one next step. You edit each draft and mark it **Approved** or **Skipped**. **Nothing is ever sent.** You can download the approved messages as a CSV and send them yourself.

The page times your review and estimates the time saved: approved messages × 4 minutes, minus your review time.

### Add your API key

1. Get a key at https://platform.claude.com (Settings → API keys).
2. Open `.env` in this folder (copy `.env.example` to `.env` if it's missing).
3. Paste the key after the `=`: `ANTHROPIC_API_KEY=sk-ant-...`, then save.

`.env` is in `.gitignore`, so the key never gets committed or pushed to GitHub.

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
- `message_drafts.py`: the Claude prompt and API call that draft check-in messages
- `review_screen.py`: the review screen (edit, approve/skip, timer, download)
- `eval.py`: tests the message drafts on 15 fixed students (plus 3 bad examples to check the grader) and writes `eval_results.md`. Run `.venv/bin/python eval.py` after changing the prompt; it costs about $0.35.
- `.env.example`: template for your API key (copy it to `.env`, which is git-ignored)
