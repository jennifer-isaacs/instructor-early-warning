"""
Draft check-in messages with the Claude API.

Kept separate from the web page so the prompt and API call are easy to find and change.
This module only WRITES DRAFTS. It never sends anything to students. Sending is
always a manual step the instructor takes outside this app.

The API key comes from Streamlit secrets when deployed, or the .env file locally. See get_client().
"""

import os
from concurrent.futures import ThreadPoolExecutor

import anthropic
from dotenv import dotenv_values

MODEL = "claude-opus-5-5"

SYSTEM_PROMPT = """You help a college instructor write short check-in messages to students \
who may be falling behind. You write the draft; the instructor reviews and edits it before \
anything is sent.

Each message must:
- Be warm, supportive, and written in the instructor's voice (first person).
- Name the specific issue using the facts given (for example, "I noticed A4 and A7 \
haven't been turned in"). Use only the facts provided. Never invent details.
- Avoid shaming, guilt, or alarm. Do not use words like "failing", "at risk", "flagged", \
"concerned about your grade", or "disappointed". Do not mention any warning system.
- Suggest exactly ONE concrete next step (for example, come to office hours this week, \
reply with a time to meet, or turn in one missing assignment this week). Do not invent dates.
- Be 60 to 110 words. Plain text, no subject line, no bullet points.
- Start with "Hi <first name>," and end with the instructor's sign-off if one is given.

Return only the message text."""


def _key_from_streamlit_secrets():
    """Deployed (Streamlit Community Cloud): the key is set in the app's Secrets settings."""
    try:
        import streamlit as st
        return st.secrets.get("ANTHROPIC_API_KEY")
    except Exception:  # no secrets configured (the normal case when running locally)
        return None


def _key_from_env_file():
    """Local: the key is in the git-ignored .env file. Re-read on every call, so a
    newly pasted key works without restarting the app."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    return dotenv_values(path).get("ANTHROPIC_API_KEY")


def get_client():
    """
    Create the API client. Looks for the key in this order:
      1. Streamlit secrets (when deployed)
      2. the .env file (when running locally)
      3. an ANTHROPIC_API_KEY environment variable
    Raises a clear error if none is set.
    """
    for source in (_key_from_streamlit_secrets, _key_from_env_file,
                   lambda: os.environ.get("ANTHROPIC_API_KEY")):
        key = (source() or "").strip()
        if key:
            return anthropic.Anthropic(api_key=key)
    raise RuntimeError(
        "No API key found. Locally: open the .env file in this project, paste your key "
        "after ANTHROPIC_API_KEY=, save it, then click the button again. Deployed: add "
        "ANTHROPIC_API_KEY to the app's Secrets in Streamlit settings."
    )


def _build_request(student_name, reasons, instructor_name, course_name):
    first_name = str(student_name).split()[0]
    facts = "\n".join(f"- {r}" for r in reasons)
    lines = [
        f"Student first name: {first_name}",
        f"Course: {course_name or '(not given)'}",
        f"Instructor sign-off: {instructor_name or '(none, end without a name)'}",
        "What the gradebook shows:",
        facts,
    ]
    return "\n".join(lines)


def draft_message(client, student_name, reasons, instructor_name="", course_name=""):
    """
    Ask Claude for one draft.

    reasons: list of plain-English reason strings from risk_rules.check_student
    returns: (draft_text, error_text). One of them is always empty.
    """
    try:
        response = client.beta.messages.create(
            model=MODEL,
            max_tokens=2000,
            output_config={"effort": "medium"},
            # If Claude's safety check ever declines a request, the API retries it
            # on a fallback model automatically instead of returning nothing.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            system=SYSTEM_PROMPT,
            messages=[{
                "role": "user",
                "content": _build_request(student_name, reasons, instructor_name, course_name),
            }],
        )
    except anthropic.AuthenticationError:
        return "", "The API key was rejected. Check the key in your .env file."
    except anthropic.RateLimitError:
        return "", "Rate limited by the API. Wait a minute and click Redraft."
    except anthropic.APIStatusError as e:
        return "", f"API error ({e.status_code}): {e.message}"
    except anthropic.APIConnectionError:
        return "", "Could not reach the Claude API. Check your internet connection."

    if response.stop_reason == "refusal":
        return "", "Claude declined to draft this one. Please write it yourself."

    text = "".join(b.text for b in response.content if b.type == "text").strip()
    if not text:
        return "", "The draft came back empty. Click Redraft."
    return text, ""


def draft_all(students, instructor_name="", course_name="", on_progress=None):
    """
    Draft messages for many students at once (a few in parallel, to save time).

    students: list of dicts with student_id, student_name, reasons (list of str)
    returns:  dict of student_id -> (draft_text, error_text)
    """
    client = get_client()
    results = {}

    def work(s):
        return s["student_id"], draft_message(
            client, s["student_name"], s["reasons"], instructor_name, course_name)

    with ThreadPoolExecutor(max_workers=4) as pool:
        for done, (sid, result) in enumerate(pool.map(work, students), start=1):
            results[sid] = result
            if on_progress:
                on_progress(done, len(students))
    return results
