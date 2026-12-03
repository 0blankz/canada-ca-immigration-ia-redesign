# Information architecture

## Approach

The current Canada.ca section is organized by **government program and department**. Our redesign organizes it by **what a newcomer is trying to do**. The card sort produced the task-based groups; the tree test told us which labels to fix.

## What changed after the tree test

| Tested label (P2) | Final label (P3) | Why |
|---|---|---|
| Live in Canada Permanently | **Apply for Permanent Residence** | Became a catch-all; people ended up there in 4 of 5 tasks |
| Study and Work | **Study and Work Permits** | "Work" attracted people looking for a job |
| Sponsor your spouse or Family Members (under PR section) | **Cross-link** to Bring your family to Canada | Duplicate page confused people about which was real |
| Renew or Replace a PR Card (under IRCC Applications) | **Kept as a cross-link** | Gave one participant a working second route |

Categories the tree test supported and we kept as-is: Settling in Canada, Citizenship and PR Cards, Bring your family to Canada, Visit Canada.

## Final top-level structure

```mermaid
graph TD
    H[Immigration and citizenship]
    H --> SM[Special measures]
    H --> MR[Most requested]
    H --> IA[IRCC applications]
    H --> VC[Visit Canada]
    H --> SW["Study and Work Permits ✎"]
    H --> PR["Apply for Permanent Residence ✎"]
    H --> BF[Bring your family to Canada]
    H --> RA[Refugees and asylum]
    H --> SC[Settling in Canada]
    H --> CP[Citizenship and PR Cards]
    H --> PP[Passports]
    H --> FS[Frauds and scams]
    H --> IE[Inadmissibility, enforcement and appeals]

    PR -. cross-link .-> BF
    IA -. cross-link .-> CP

    style SW fill:#fff4cc,stroke:#b8860b
    style PR fill:#fff4cc,stroke:#b8860b
```

✎ = renamed after the tree test. Dotted lines are cross-links that replace duplicate pages.

## Key second-level pages

**Settling in Canada** (tasks from a newcomer's first month, pulled out of department silos)
- Pre-arrival services · Find newcomer services · Look for a job · Learn English or French · Housing · Get a Social Insurance Number (SIN) · Benefits and taxes for newcomers

**Study and Work Permits** (study and work permits combined after all 5 card-sort participants grouped them together)
- Get a study permit · Find a school · Extend your study permit or status · Work while you study · Open work permit · Extend your work permit · Post-graduation work permit (PGWP) · International Experience Canada

**Bring your family to Canada**
- Sponsor your spouse or family member · Super visas · International adoption · PR or citizenship for an adopted child

**Citizenship and PR Cards**
- Apply for citizenship · Take the test · Ceremony and oath · Proof of citizenship · Get, renew or replace a PR card · PR travel document · Understand your PR status · Record trips outside Canada
