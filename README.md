# Instructor Early Warning

Spot students who are falling behind, and get a ready-to-edit check-in message for each one.

## The problem

Instructors know a short, personal note can turn a struggling student around. But finding those students in a gradebook and writing a thoughtful message to each one takes time most instructors don't have, especially with 100+ students. So the notes often don't get written.

## Who it's for

College and high school instructors who keep a gradebook and want to reach out early, before a missed assignment turns into a failed course.

## How it works

1. **Upload a gradebook CSV.** Clear, adjustable rules flag students who have 2+ missing assignments, an average below 70%, or a 10-point drop between their early and recent work. Each flag says exactly why. No black box.
2. **Draft messages.** For each flagged student, Claude writes a short, warm check-in. It names the specific issue (for example, "A4 and A7 haven't come in yet"), avoids shaming, and suggests one concrete next step.
3. **Review and approve.** The instructor edits each draft and marks it Approved or Skipped, then downloads the approved messages to send.

## Key design decision: AI drafts, the instructor approves

The app never sends anything. There is no send button and no connection to email or the school's learning management system (LMS). Messages to students carry the instructor's name and trust, and the instructor knows context a gradebook doesn't, like a family emergency or a conversation after class. So AI handles the slow part (the first draft), and a person makes every decision about what goes out.

## Eval results

`eval.py` tests the drafts on 15 fixed students, including tricky cases:
- a student missing every assignment
- a small dip just over the threshold
- submitted zeros that must not be called "missing"
- long, single and hyphenated names

Each draft is scored on four items. Code checks handle what code can check: word count, the right missing-assignment count, and no invented assignment numbers. A separate Claude model grades tone, accuracy and the next step.

| Rubric item | Pass rate |
|---|---|
| Names the specific issue accurately | 15/15 |
| Warm tone, no shaming | 15/15 |
| One concrete next step | 15/15 |
| Under 120 words | 15/15 |

To confirm the grader isn't a rubber stamp, three deliberately bad messages run through it:
- one with a shaming tone
- one with the wrong assignment count
- one with no next step that is too long

The grader caught all three. The eval also caught a real bug: an average of 69.5% displayed as "70% (below 70%)", which led a draft to tell a student they were "at 70%." It's fixed. Full report: [eval_results.md](eval_results.md).

## Time saved

Writing a thoughtful message from scratch takes about 4 minutes. For the 16 students flagged in the sample gradebook, that's about an hour. The review screen times how long the instructor actually spends reviewing. It shows the estimate live: approved messages × 4 minutes, minus review time.

## Run it locally

You need Python 3.9+ and a Claude API key from https://platform.claude.com.

```bash
git clone https://github.com/jennifer-isaacs/instructor-early-warning.git
cd instructor-early-warning
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env        # then paste your key after ANTHROPIC_API_KEY=
.venv/bin/streamlit run app.py
```

Open the page, click **Try it with sample data** (40 made-up students), and click **Draft messages with Claude**. To re-run the eval: `.venv/bin/python eval.py` (about $0.35).

Your key stays in `.env`, which is git-ignored.

## Deploy (Streamlit Community Cloud)

Point the app at `app.py`. Under **Advanced settings**, choose **Python 3.12**, which the pinned `requirements.txt` was checked against. Python can't be changed after deploying without redeploying. Then add this under **Secrets**:

```toml
ANTHROPIC_API_KEY = "sk-ant-..."
```

The app uses Streamlit secrets when deployed and falls back to `.env` locally. To limit cost, each browser session can generate at most 20 drafts, counting redrafts (`MAX_DRAFTS_PER_SESSION` in `review_screen.py`). A visitor could start a new session to get more, so also set a monthly spend limit on the API key in the Claude Console.

## What I'd build next

- **Test with real instructors.** Measure actual review time and whether students reply, instead of relying on the 4-minute estimate.
- **Check the grader against people.** Have instructors label a few dozen drafts and compare their judgments with the grader's.
- **Import from an LMS.** Pull gradebooks straight from Canvas or similar instead of uploading a CSV.
- **Send from the app, with one click per message.** Keep the approval step and add a confirmed send.
- **Add context.** Let the instructor add a note per student, like "was out sick last week," so drafts can reflect it.

## Files

| File | What it does |
|---|---|
| `app.py` | The Streamlit page: upload, flagged list, review screen |
| `risk_rules.py` | Flagging rules, kept separate so they're easy to read and change |
| `message_drafts.py` | The Claude prompt and API call |
| `review_screen.py` | Edit, approve/skip, review timer, download |
| `eval.py` | The eval described above |
| `generate_gradebook.py` | Creates the fake sample gradebook |
