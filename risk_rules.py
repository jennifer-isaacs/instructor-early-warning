"""
Rules that decide whether a student is "at risk".

Kept separate from the web page so the logic is easy to read, test, and change.
Every rule returns a plain-English reason when it fires, so instructors
can see exactly WHY a student was flagged (no black box).
"""

import math

import pandas as pd

# Default thresholds. The app lets the instructor adjust these.
DEFAULTS = {
    "max_missing": 2,       # flag if this many or more assignments are missing
    "min_average": 70,      # flag if average of submitted work is below this
    "decline_points": 10,   # flag if recent average dropped this many points vs. early average
    "window": 3,            # how many assignments count as "early" and "recent"
}


def _pct_below(value):
    """
    Show an average that is BELOW a threshold, rounded DOWN to one decimal place,
    dropping a trailing ".0" (65.0 -> "65", 69.5 -> "69.5", 69.96 -> "69.9").
    Normal rounding could turn 69.5% into "70% (below 70%)", which reads wrong.
    """
    return f"{math.floor(value * 10) / 10:.1f}".removesuffix(".0")


def check_student(scores, settings=DEFAULTS):
    """
    Apply every rule to one student's scores.

    scores:   a pandas Series of assignment scores in order (NaN = missing)
    returns:  a list of reason strings (empty list = not at risk)
    """
    reasons = []
    submitted = scores.dropna()
    window = settings["window"]

    # Rule 1: Missing work
    missing = scores.isna().sum()
    if missing >= settings["max_missing"]:
        missing_names = ", ".join(scores[scores.isna()].index)
        reasons.append(f"Missing {missing} assignments ({missing_names})")

    # Rule 2: Low average (only counts work that was turned in)
    if len(submitted) > 0:
        avg = submitted.mean()
        if avg < settings["min_average"]:
            reasons.append(f"Low average: {_pct_below(avg)}% on submitted work (below {settings['min_average']}%)")

    # Rule 3: Declining performance (first few submitted vs. last few submitted)
    if len(submitted) >= window * 2:
        early = submitted.iloc[:window].mean()
        recent = submitted.iloc[-window:].mean()
        drop = early - recent
        if drop >= settings["decline_points"]:
            reasons.append(f"Declining: recent average {recent:.0f}% vs. early {early:.0f}% (down {drop:.0f} pts)")

    return reasons


def risk_level(num_reasons):
    """Turn the number of triggered rules into a simple label."""
    if num_reasons >= 2:
        return "High"
    if num_reasons == 1:
        return "Medium"
    return "On track"


def flag_students(gradebook, settings=DEFAULTS):
    """
    Run the rules over a whole gradebook.

    gradebook: DataFrame with student_id, student_name, then one column per assignment
    returns:   DataFrame with one row per student and their risk level + reasons
    """
    assignment_cols = [c for c in gradebook.columns if c not in ("student_id", "student_name")]
    scores = gradebook[assignment_cols].apply(pd.to_numeric, errors="coerce")

    rows = []
    for i, student in gradebook.iterrows():
        student_scores = scores.loc[i]
        reasons = check_student(student_scores, settings)
        rows.append({
            "student_id": student["student_id"],
            "student_name": student["student_name"],
            "average": round(student_scores.mean(), 1),
            "missing": int(student_scores.isna().sum()),
            "risk_level": risk_level(len(reasons)),
            "reasons": "; ".join(reasons) if reasons else "-",
        })

    return pd.DataFrame(rows)
