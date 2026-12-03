# Tree test analysis

**Analyst:** Ibraheem Ahmad · **Tool:** TreeTestr · **Participants:** 6 · **Tasks:** 5 · **Attempts:** 30

## Why a tree test

The card sort told us how people *group* content. It couldn't tell us whether our new *labels* would make sense. A tree test strips away visual design and shows participants only the menu text, so it isolates whether the labels lead people to the right place.

## Scoring correction

TreeTestr reported 20 of 30 attempts as successful (67%). When I read each participant's click path, three "failures" had actually landed on a correct page. The answer key for two tasks listed only the parent category and left out specific pages inside it:

| Participant | Task | Final answer | Original score |
|---|---|---|---|
| P6 | 1. Study permit | Study and Work > Extend your study permit or your status | Failure |
| P4 | 4. Stolen PR card | Citizenship and PR card > Get, renew or replace a PR card | Failure |
| P6 | 4. Stolen PR card | IRCC Applications > Renew or Replace a PR Card | Failure |

With the corrected key: **23 of 30 successful (77%)**, made up of 17 direct successes, 6 indirect successes, 1 direct failure and 6 indirect failures. First clicks went to a correct category in 24 of 30 attempts.

## Results by task

| Task | Success | First click correct | Avg time | Top first clicks |
|---|---|---|---|---|
| 1. Study permit running out | 4/6 | 6/6 | 15.2s | Study and Work (6) |
| 2. Sponsor sister | 4/6 | 6/6 | 14.5s | Bring your family to Canada (5), Live in Canada Permanently (1) |
| 3. Get a SIN | 5/6 | 4/6 | 17.4s | Settling in Canada (4), Most Requested (1), IRCC Applications (1) |
| 4. Replace stolen PR card | 6/6 | 4/6 | 25.2s | Citizenship and PR card (4), Special measures (1), Passports (1) |
| 5. Start earning money | 4/6 | 4/6 | 17.9s | Settling in Canada (4), Study and Work (2) |

## Findings

### Fix: "Live in Canada Permanently" became a catch-all

It was the correct category for only one task, but people ended up in or passed through it in **4 of 5 tasks**:
- Task 1: two people went to Study and Work, then ended in Live in Canada Permanently.
- Task 2: two people reached the correct sponsorship page under Bring your family to Canada, then switched to it.
- Tasks 3 and 4: one person passed through it on each.

People read "Live in Canada Permanently" as "anything about living in Canada." **Decision:** rename it to "Apply for Permanent Residence."

### Fix: "Study and Work" pulls in job seekers

On the job task, 2 of 6 clicked Study and Work first, and one picked "Open Work permit" as their answer. The word "Work" suggests finding a job, not getting a permit. **Decision:** rename it to "Study and Work Permits."

### Fix: duplicate family sponsorship page

5 of 6 went to Bring your family to Canada first, but 2 of them then moved to the duplicate sponsorship page under Live in Canada Permanently. Two pages with near-identical names made people doubt which was real. **Decision:** keep the page under Bring your family to Canada and cross-link to it from the permanent residence section.

### Explain: PR card in two places

One participant found PR card replacement through IRCC Applications after trying Passports and Live in Canada Permanently. The second route acted as a useful safety net. **Decision:** keep it as a deliberate cross-link.

### Validate: Settling in Canada

For both the SIN and job tasks, 4 of 6 first clicks went to Settling in Canada, and 9 of 12 attempts succeeded. This supported our riskiest card-sort decision: moving SIN and job search out of department silos. It isn't instant, though. One person tried five categories (28.5 seconds) before finding it, and another picked the right item, then switched to a neighbouring page on both tasks.

### Validate: Citizenship and PR card

All 6 participants found PR card replacement, and 4 of 6 went straight to this category.

## Limitations

- Six participants is a small sample. Each person is about 17% of a task's result, and several findings rest on two people.
- Most participants were students recruited through personal connections, not newcomers still learning English.
- None of the tasks tested filing taxes.

We planned to check these trends in think-aloud sessions and a second tree test with recruited newcomers.

## Reproduce

```bash
python analysis/analyze_tree_test.py
```
