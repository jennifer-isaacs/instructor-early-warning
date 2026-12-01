"""
Review screen for drafted check-in messages.

The instructor can edit each draft and mark it Approved or Skipped.
Nothing is ever sent from here: the only output is a CSV download of the
approved messages, which the instructor sends themselves.

Also tracks review time and estimates time saved versus writing each
approved message from scratch.
"""

import time

import pandas as pd
import streamlit as st

from message_drafts import draft_all, draft_message, get_client

MINUTES_PER_MESSAGE_FROM_SCRATCH = 4
STATUSES = ["Pending", "Approved", "Skipped"]

# The public demo pays for every draft, so each browser session gets at most this many
# (first drafts and redrafts both count). Raise it here if you run the app privately.
MAX_DRAFTS_PER_SESSION = 20


def _drafts_left():
    return MAX_DRAFTS_PER_SESSION - st.session_state.get("drafts_used", 0)


def _use_drafts(n):
    st.session_state.drafts_used = st.session_state.get("drafts_used", 0) + n


def _msg_key(sid):
    return f"msg_{sid}"


def _status_key(sid):
    return f"status_{sid}"


def _generate_drafts(flagged, instructor_name, course_name):
    """Draft a message for each flagged student (up to the session limit) and reset the timer."""
    students = [
        {
            "student_id": row.student_id,
            "student_name": row.student_name,
            "risk_level": row.risk_level,
            "reasons": row.reasons.split("; "),
        }
        for row in flagged.itertuples()
    ][:_drafts_left()]  # flagged is sorted highest risk first, so those get drafted first
    get_client()  # fails fast with a clear message if the API key is missing
    _use_drafts(len(students))
    bar = st.progress(0.0, text="Drafting messages...")
    results = draft_all(
        students, instructor_name, course_name,
        on_progress=lambda done, total: bar.progress(
            done / total, text=f"Drafted {done} of {total}"),
    )
    bar.empty()

    for s in students:
        text, error = results[s["student_id"]]
        s["error"] = error
        st.session_state[_msg_key(s["student_id"])] = text
        st.session_state[_status_key(s["student_id"])] = "Pending"

    st.session_state.drafts = students
    st.session_state.not_drafted = len(flagged) - len(students)
    st.session_state.review_started_at = time.time()
    st.session_state.review_finished_at = None


def _redraft_one(student, instructor_name, course_name):
    """Button callback: replace one draft with a fresh one."""
    if _drafts_left() <= 0:
        return
    _use_drafts(1)
    text, error = draft_message(
        get_client(), student["student_name"], student["reasons"], instructor_name, course_name)
    student["error"] = error
    if text:
        st.session_state[_msg_key(student["student_id"])] = text
    st.session_state[_status_key(student["student_id"])] = "Pending"


def _update_timer(drafts):
    """Stop the clock when every draft is decided; restart it if one goes back to Pending."""
    pending = sum(st.session_state[_status_key(d["student_id"])] == "Pending" for d in drafts)
    if pending == 0 and st.session_state.review_finished_at is None:
        st.session_state.review_finished_at = time.time()
    elif pending > 0:
        st.session_state.review_finished_at = None
    end = st.session_state.review_finished_at or time.time()
    return (end - st.session_state.review_started_at) / 60, pending


def _time_summary(drafts):
    review_min, pending = _update_timer(drafts)
    approved = sum(st.session_state[_status_key(d["student_id"])] == "Approved" for d in drafts)
    skipped = sum(st.session_state[_status_key(d["student_id"])] == "Skipped" for d in drafts)
    scratch_min = approved * MINUTES_PER_MESSAGE_FROM_SCRATCH
    saved_min = scratch_min - review_min

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Approved / Skipped / Pending", f"{approved} / {skipped} / {pending}")
    c2.metric("Your review time", f"{review_min:.1f} min",
              help="Clock started when the drafts appeared. It stops when nothing is Pending.")
    c3.metric("From scratch (estimate)", f"{scratch_min} min",
              help=f"{approved} approved messages x {MINUTES_PER_MESSAGE_FROM_SCRATCH} min each.")
    c4.metric("Time saved (estimate)", f"{saved_min:.1f} min")
    status = "Review finished, clock stopped." if pending == 0 else \
        "Clock is running. It updates each time you interact with the page."
    st.caption(status)


def render_review(flagged):
    """Draw the whole 'Check-in messages' section."""
    st.subheader("Check-in messages")
    st.write(
        "Claude drafts a short, supportive message for each flagged student. "
        "**Nothing is sent automatically.** Edit each draft, then mark it Approved or "
        "Skipped. Approved messages can be downloaded so you can send them yourself."
    )

    c1, c2 = st.columns(2)
    instructor_name = c1.text_input("Sign messages as", placeholder="e.g. Professor Isaacs")
    course_name = c2.text_input("Course name (optional)", placeholder="e.g. BIO 101")

    has_drafts = "drafts" in st.session_state
    left_now = _drafts_left()
    to_draft = min(len(flagged), max(left_now, 0))
    label = f"Redraft {to_draft} messages" if has_drafts else f"Draft {to_draft} messages with Claude"
    clicked = st.button(label, type="secondary" if has_drafts else "primary", disabled=to_draft == 0)
    st.caption(f"Demo limit: {MAX_DRAFTS_PER_SESSION - left_now} of {MAX_DRAFTS_PER_SESSION} "
               "drafts used this session (redrafts count too).")
    if to_draft == 0:
        st.info("You've reached this session's draft limit. You can still edit, approve, "
                "and download the drafts below.")
    if clicked:
        try:
            _generate_drafts(flagged, instructor_name, course_name)
        except RuntimeError as e:  # missing API key
            st.error(str(e))
            return
        st.rerun()  # redraw so the button and usage counter reflect the new drafts

    if not has_drafts:
        return

    drafts = st.session_state.drafts
    if st.session_state.get("not_drafted"):
        st.info(f"Drafted the {len(drafts)} highest-risk students. "
                f"{st.session_state.not_drafted} more weren't drafted because of the "
                f"{MAX_DRAFTS_PER_SESSION}-draft demo limit.")
    current_ids = set(flagged["student_id"])
    drafted_ids = {d["student_id"] for d in drafts}
    if not drafted_ids <= current_ids or \
            len(drafted_ids) + st.session_state.get("not_drafted", 0) != len(current_ids):
        st.warning("The flagged list changed since these drafts were made. "
                   "Click **Redraft** above to match it.")

    _time_summary(drafts)

    for d in drafts:
        sid = d["student_id"]
        with st.container(border=True):
            st.markdown(f"**{d['student_name']}** ({sid}) · {d['risk_level']} risk")
            st.caption("Why flagged: " + "; ".join(d["reasons"]))
            if d["error"]:
                st.error(d["error"])
            st.text_area("Message", key=_msg_key(sid), height=160, label_visibility="collapsed")
            left, right = st.columns([3, 1])
            left.radio("Status", STATUSES, key=_status_key(sid), horizontal=True,
                       label_visibility="collapsed")
            right.button("Redraft", key=f"redraft_{sid}", on_click=_redraft_one,
                         args=(d, instructor_name, course_name), disabled=_drafts_left() <= 0)

    approved = [
        {"student_id": d["student_id"], "student_name": d["student_name"],
         "message": st.session_state[_msg_key(d["student_id"])]}
        for d in drafts if st.session_state[_status_key(d["student_id"])] == "Approved"
    ]
    st.download_button(
        f"Download {len(approved)} approved messages (CSV)",
        pd.DataFrame(approved, columns=["student_id", "student_name", "message"])
        .to_csv(index=False),
        file_name="approved_check_ins.csv", mime="text/csv", disabled=not approved,
    )
