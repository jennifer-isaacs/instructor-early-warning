"""
Generate a synthetic gradebook CSV for the Instructor Early Warning demo.

Creates 40 fake students x 10 assignments (scores 0-100).
A blank cell means the assignment was never submitted.

Each student is given a hidden "pattern" so the data looks realistic:
  - steady:    consistent scores, rarely misses work
  - declining: starts strong, scores slide down over the term
  - missing:   decent scores but skips several assignments
  - low:       consistently struggling
  - mixed:     declining AND starting to miss work late in the term

Run:  python generate_gradebook.py
Output: sample_gradebook.csv
"""

import csv
import random

NUM_STUDENTS = 40
NUM_ASSIGNMENTS = 10
OUTPUT_FILE = "sample_gradebook.csv"

FIRST_NAMES = [
    "Ava", "Ben", "Chloe", "Diego", "Emma", "Farah", "Gabe", "Hana", "Isaac", "Jada",
    "Kai", "Lena", "Mateo", "Nora", "Omar", "Priya", "Quinn", "Rosa", "Sam", "Tara",
    "Umar", "Vera", "Wes", "Ximena", "Yusuf", "Zoe", "Aiden", "Bella", "Caleb", "Dana",
    "Eli", "Fiona", "Grant", "Iris", "Jonah", "Kira", "Leo", "Maya", "Noah", "Olive",
]
LAST_NAMES = [
    "Nguyen", "Smith", "Patel", "Garcia", "Kim", "Johnson", "Lopez", "Chen", "Brown", "Okafor",
    "Davis", "Martinez", "Singh", "Wilson", "Ali", "Taylor", "Moore", "Rossi", "Clark", "Hall",
]

# How many students get each pattern (must add up to NUM_STUDENTS).
PATTERN_COUNTS = {"steady": 24, "declining": 6, "missing": 5, "low": 3, "mixed": 2}


def clamp(score):
    """Keep a score between 0 and 100 and round it to a whole number."""
    return max(0, min(100, round(score)))


def make_scores(pattern):
    """Return a list of 10 scores (None = missing) for one student's pattern."""
    scores = []
    base = random.uniform(72, 95)  # the student's "typical" score

    for i in range(NUM_ASSIGNMENTS):
        progress = i / (NUM_ASSIGNMENTS - 1)  # 0.0 at first assignment, 1.0 at last
        noise = random.gauss(0, 5)

        if pattern == "steady":
            score = base + noise
            missed = random.random() < 0.03

        elif pattern == "declining":
            drop = random.uniform(25, 40) * progress  # slides down over the term
            score = base - drop + noise
            missed = random.random() < 0.05

        elif pattern == "missing":
            score = base + noise
            missed = random.random() < 0.35

        elif pattern == "low":
            score = random.uniform(50, 66) + noise
            missed = random.random() < 0.15

        else:  # mixed: declining, and missing work more often late in the term
            drop = random.uniform(20, 35) * progress
            score = base - drop + noise
            missed = random.random() < (0.05 + 0.45 * progress)

        scores.append(None if missed else clamp(score))

    return scores


def main():
    random.seed(42)  # same "random" data every run, so results are reproducible

    patterns = [p for p, count in PATTERN_COUNTS.items() for _ in range(count)]
    random.shuffle(patterns)

    names = random.sample(
        [f"{first} {last}" for first in FIRST_NAMES for last in LAST_NAMES],
        NUM_STUDENTS,
    )

    header = ["student_id", "student_name"] + [f"A{i}" for i in range(1, NUM_ASSIGNMENTS + 1)]

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for n, (name, pattern) in enumerate(zip(names, patterns), start=1):
            scores = make_scores(pattern)
            row = [f"S{n:03d}", name] + ["" if s is None else s for s in scores]
            writer.writerow(row)

    print(f"Wrote {NUM_STUDENTS} students x {NUM_ASSIGNMENTS} assignments to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
