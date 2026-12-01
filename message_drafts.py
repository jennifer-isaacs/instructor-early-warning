"""
Draft check-in messages with the Claude API.

Kept separate from the web page so the prompt and API call are easy to find and change.
This module only WRITES DRAFTS. It never sends anything to students. Sending is
always a manual step the instructor takes outside this app.

Your API key is read from the .env file (ANTHROPIC_API_KEY=...). See README.md.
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


def get_client():
    """Create the API client. Raises a clear error if the key is missing."""
    # Re-read .env every time, so a newly pasted key works without restarting the app.
    key = dotenv_values(os.path.join(os.path.dirname(__file__), ".env")).get("ANTHROPIC_API_KEY")
    if key:
        os.environ["ANTHROPIC_API_KEY"] = key.strip()
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise RuntimeError(
            "No API key found. Open the .env file in this project and paste your key "
            "after ANTHROPIC_API_KEY=, save it, then click the button again."
        )
    return anthropic.Anthropic()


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
