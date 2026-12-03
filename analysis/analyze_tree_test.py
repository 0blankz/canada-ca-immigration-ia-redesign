"""Re-score the Canada.ca tree test with a corrected answer key.

The tree-testing tool scored 20 of 30 attempts as successful (67%).
Reading the individual click paths showed that the answer key for two
tasks listed only the parent category, so three participants who chose a
correct page *inside* that category were marked as failures.

This script:
  1. Recomputes the outcome of every attempt with the corrected key.
  2. Prints success, outcome type and first-click results per task.
  3. Counts which wrong categories pulled people off course.

Usage:  python analysis/analyze_tree_test.py
Only the Python standard library is needed.
"""

import csv
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "tree-test-results.csv"

TASKS = {
    1: "Study permit runs out in two months; want to keep studying",
    2: "Sister lives overseas; want her to move here for good",
    3: "Employer needs a nine-digit number (SIN) before first paycheque",
    4: "Wallet stolen with proof of permanent status (PR card) inside",
    5: "Moved here last month; want to start earning money",
}

# Answer key used by the tool (what was originally scored as correct).
ORIGINAL_KEY = {
    1: {"Study and Work"},
    2: {
        "Live in Canada Permanently > Sponsor your spouse or Family Members",
        "Bring your family to Canada",
        "Bring your family to Canada > Sponsor your spouse or Family Member",
    },
    3: {
        "Settling in Canada",
        "Settling in Canada > Get a Social Insurance Number (SIN)",
    },
    4: {"Citizenship and PR card"},
    5: {
        "Settling in Canada",
        "Settling in Canada > Find newcomer services in Canada",
        "Settling in Canada > Look for a job",
    },
}

# Correct pages the original key left out.
MISSING_FROM_KEY = {
    1: {"Study and Work > Extend your study permit or your status"},
    4: {
        "Citizenship and PR card > Get, renew or replace a PR card",
        "IRCC Applications > Renew or Replace a PR Card",
    },
}

CORRECTED_KEY = {t: ORIGINAL_KEY[t] | MISSING_FROM_KEY.get(t, set()) for t in TASKS}

# Top-level menu of the tree that was tested (the team's P2 redesign).
TOP_LEVEL = {
    "Special measures", "Most Requested", "IRCC Applications", "Visit Canada",
    "Study and Work", "Live in Canada Permanently", "Bring your family to Canada",
    "Refugees and Asylum", "Settling in Canada", "Citizenship and PR card",
    "Passports", "Frauds and Scams", "Inadmissibility, enforcement and appeals",
}

# Top-level categories that lead to at least one correct answer.
CORRECT_CATEGORIES = {
    t: {answer.split(" > ")[0] for answer in CORRECTED_KEY[t]} for t in TASKS
}


def outcome(success: bool, backtracked: bool) -> str:
    return f"{'indirect' if backtracked else 'direct'}_{'success' if success else 'failure'}"


def main() -> None:
    with DATA.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for r in rows:
        r["task"] = int(r["task"])
        r["backtracked"] = r["backtracked"] == "1"
        r["success_original"] = r["final_answer"] in ORIGINAL_KEY[r["task"]]
        r["success"] = r["final_answer"] in CORRECTED_KEY[r["task"]]
        r["outcome"] = outcome(r["success"], r["backtracked"])
        r["first_click_ok"] = r["first_click"] in CORRECT_CATEGORIES[r["task"]]

    n = len(rows)
    orig = sum(r["success_original"] for r in rows)
    corr = sum(r["success"] for r in rows)
    print("CANADA.CA TREE TEST: RE-SCORED")
    print("=" * 60)
    print(f"Participants: {len({r['participant'] for r in rows})}   Attempts: {n}")
    print(f"Success as scored by the tool:  {orig}/{n} ({orig / n:.0%})")
    print(f"Success with corrected key:     {corr}/{n} ({corr / n:.0%})")

    rescored = [r for r in rows if r["success"] and not r["success_original"]]
    print(f"\nAttempts re-scored as successes ({len(rescored)}):")
    for r in rescored:
        print(f"  {r['participant']} task {r['task']}: {r['final_answer']}")

    totals = Counter(r["outcome"] for r in rows)
    print("\nOutcomes (corrected):")
    for k in ("direct_success", "indirect_success", "direct_failure", "indirect_failure"):
        print(f"  {k:<17} {totals[k]:>2}")
    fc = sum(r["first_click_ok"] for r in rows)
    print(f"  First click into a correct category: {fc}/{n}")

    print("\nPER TASK")
    print("-" * 60)
    by_task = defaultdict(list)
    for r in rows:
        by_task[r["task"]].append(r)
    for t, attempts in sorted(by_task.items()):
        k = len(attempts)
        s = sum(a["success"] for a in attempts)
        f1 = sum(a["first_click_ok"] for a in attempts)
        avg_t = sum(float(a["time_seconds"]) for a in attempts) / k
        firsts = Counter(a["first_click"] for a in attempts).most_common()
        print(f"Task {t}: {TASKS[t]}")
        print(f"  success {s}/{k}   first-click {f1}/{k}   avg time {avg_t:.1f}s")
        print("  first clicks: " + ", ".join(f"{c} ({x})" for c, x in firsts))

    # Which categories pulled people off course?
    # A detour is a top-level category the participant opened that did not
    # lead to their correct answer, or the category they wrongly ended in.
    print("\nDETOURS: categories that pulled people off course")
    print("-" * 60)
    detours = defaultdict(Counter)
    for r in rows:
        visited = {s.strip() for s in r["path"].split(">")} & TOP_LEVEL
        final_top = r["final_answer"].split(" > ")[0]
        if r["success"]:
            wrong = visited - {final_top}
        else:
            wrong = (visited - CORRECT_CATEGORIES[r["task"]]) | {final_top}
        for cat in wrong:
            detours[cat][r["task"]] += 1
    for cat, tasks in sorted(detours.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        detail = ", ".join(f"task {t} ({c})" for t, c in sorted(tasks.items()))
        print(f"  {cat:<28} {len(tasks)} of 5 tasks: {detail}")


if __name__ == "__main__":
    main()
