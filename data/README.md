# Tree test data

`tree-test-results.csv` has one row per task attempt: 6 participants × 5 tasks = 30 rows. It was exported from TreeTestr on 2026-11-25 and trimmed to the columns needed for analysis. Participant initials were replaced with P1–P6.

| Column | Meaning |
|---|---|
| `participant` | Anonymized ID (P1–P6) |
| `task` | Task number (1–5); prompts are listed below |
| `outcome_as_scored` | Outcome as the tool scored it with the **original** answer key: `direct_success`, `indirect_success`, `direct_failure`, `indirect_failure` |
| `first_click` | Top-level category clicked first |
| `final_answer` | Where the participant said they would find the answer |
| `backtracked` | 1 if they went back up the tree at least once |
| `time_seconds` | Time spent on the task |
| `path` | Every click in order; `[back]` means they returned to Home |

**Outcome types**
- *Direct success*: correct answer, no backtracking
- *Indirect success*: correct answer after backtracking
- *Direct failure*: wrong answer, no backtracking (a sign of a misleading label)
- *Indirect failure*: wrong answer after backtracking

**Tasks**
1. Your study permit runs out in two months and you want to keep studying here.
2. Your sister lives overseas and you'd like her to move here for good.
3. You landed last week and your employer says you need a nine-digit number before your first paycheque.
4. Your wallet was stolen and your proof of permanent status was inside.
5. You moved here last month and want to start earning money.

Note: `outcome_as_scored` reflects the original answer key, which left out three correct pages. The script in `analysis/` re-scores every attempt with the corrected key.
