# Making Canada.ca Immigration Findable for Newcomers

**UX research and information architecture case study** · CCT 380 Human-Computer Interaction, University of Toronto Mississauga · Fall 2026 · Team 10

> Canada.ca's Immigration and Citizenship section is organized around which government department owns a service, not around what people need to do. We redesigned it for newcomers who are still learning English, using a card sort, a tree test and a clickable prototype.

**My role:** research analyst. I analyzed the card sort (5 participants) and the tree test (6 participants, 30 task attempts), found and fixed a scoring error that understated success by 10 points, and turned the findings into the Fix / Explain / Validate recommendations that shaped the final structure.

| | |
|---|---|
| **Methods** | Interviews, hybrid card sort, tree test (TreeTestr), first-click analysis, accessibility review (WCAG 2.2) |
| **Tools** | TreeTestr, Claude Design (prototype), Python (re-analysis), Google Docs/Slides |
| **Team** | Ibraheem Ahmad, Sophie Gariepy, Brandon Trickett, Tricia Quach |
| **Outcome** | Task-based IA with 2 relabelled categories and 1 de-duplicated page; 20-screen clickable prototype |
| **Prototype** | [**Try the clickable prototype →**](https://claude.ai/artifact/7G51TeWBiFsP6G3PoQGLsx) |

---

## The problem

Newcomers, international students and long-term residents use Canada.ca to do things like extend a study permit, sponsor a relative or get a Social Insurance Number (SIN). The current site:

- groups pages by department (IRCC, Service Canada, CRA), so tasks from the same first month land in three different places
- uses acronyms like **IRCC** and **GCKey** without explaining them
- has many options that sound alike

One international student we interviewed summed it up: *"There are too many things that sound like the same thing."*

## Process

```
P1  Problem            Interviews + audit of the current menu
 │
P2  Card sort          5 people sorted 20 cards → proposed task-based groups
 │
P3  Tree test          6 people × 5 tasks on the proposed menu → 30 attempts
 │
    Final IA           Relabel, de-duplicate, cross-link
 │
    Prototype          20-screen clickable prototype + accessibility review
```

### 1. Card sort (P2)

A hybrid card sort: participants could use our six categories or create their own.

- **Clear agreement:** all 5 put "Sponsor a Family Member" in the same group, and all 5 put "Extend a Study Permit" under working and studying. That led us to combine study and work permits into one section.
- **No agreement:** "Find a Job", "Apply for a SIN" and "How to File Taxes" were each spread across 4 to 5 categories. **The scatter was the finding.** People don't see these as immigration tasks at all; they're "living in Canada" tasks. We grouped them under **Settling in Canada** and cross-linked to the departments that own them.

### 2. Tree test (P3), the part I led

Six participants did five realistic tasks on a text-only version of our proposed menu (no visual design, just labels).

**I caught a scoring error.** The tool reported **67%** success. Reading individual click paths instead of the dashboard, I saw that the answer key for two tasks listed only the parent category, so three people who picked a correct page *inside* it were marked as failures. With the key corrected, success was **77% (23/30)**.

| Task | Success | First click correct |
|---|---|---|
| 1. Study permit is running out | 4/6 | 6/6 |
| 2. Bring your sister here permanently | 4/6 | 6/6 |
| 3. Employer needs your SIN | 5/6 | 4/6 |
| 4. PR card was stolen | 6/6 | 4/6 |
| 5. Start earning money | 4/6 | 4/6 |
| **Total** | **23/30 (77%)** | **24/30** |

The re-scoring is reproducible: [`analysis/analyze_tree_test.py`](analysis/analyze_tree_test.py) re-scores the anonymized data in [`data/`](data/) and prints the results in [`analysis/output.txt`](analysis/output.txt).

I grouped the findings into three buckets:

| | Finding | Evidence | Decision |
|---|---|---|---|
| **Fix** | "Live in Canada Permanently" became a catch-all | People ended up in or passed through it in **4 of 5 tasks**, even though it was only correct for one | Rename to **"Apply for Permanent Residence"** |
| **Fix** | "Study and Work" attracted job seekers | 2 of 6 clicked it first when looking for a job; 1 chose "Open Work Permit" | Rename to **"Study and Work Permits"** |
| **Fix** | Family sponsorship appeared in two places | 5 of 6 went to "Bring your family to Canada", but 2 then switched to the duplicate | Keep one page; cross-link from the other section |
| **Explain** | PR card is reachable from two sections | One person found it through "IRCC Applications" after other dead ends | Keep the second route as a deliberate cross-link |
| **Validate** | "Settling in Canada" works for SIN and jobs | 4 of 6 first clicks on each task; 9 of 12 attempts succeeded | Keep, but it isn't instant: one person tried 5 categories first |
| **Validate** | "Citizenship and PR card" works | 6 of 6 found PR card replacement | Keep |

Full write-up: [`docs/tree-test-analysis.md`](docs/tree-test-analysis.md)

### 3. Final information architecture

The final IA keeps the task-based structure from the card sort and changes only what the tree test showed was broken. See [`docs/information-architecture.md`](docs/information-architecture.md).

### 4. Prototype and accessibility

The team built a 20-screen, medium-fidelity [clickable prototype](https://claude.ai/artifact/7G51TeWBiFsP6G3PoQGLsx) in Claude Design covering three task flows (sponsor a sibling, get a SIN, find free language classes). We reviewed four screens against headings, keyboard order, link wording and colour contrast (all text passes WCAG AA). See [`docs/accessibility-review.md`](docs/accessibility-review.md).

## What I'd do next

- **Re-test the new labels.** "Apply for Permanent Residence" came from the data but hasn't been tested yet. I'd run a second tree test with 10 people still learning English, recruited through a settlement agency or LINC class, reusing the five tasks plus an Express Entry task. I'd keep the label if at least 8 of 10 find it and no more than 1 picks it for unrelated tasks.
- **Test taxes.** None of our tasks covered filing taxes, so its placement under Settling in Canada is unproven.
- **Fix the search box.** In the prototype, pressing Enter in search does nothing because Search is a link, not a form button. That affects keyboard and screen reader users on the SIN flow.

## What I learned

1. **Test the labels you inherit, not just the ones you invent.** Every new label came from the card sort, but "Live in Canada Permanently" was copied from the existing site and nobody questioned it. It turned out to be the biggest problem.
2. **A split in the data is a finding, not noise.** When cards scattered across five categories, the lack of a majority told us the category itself was wrong.
3. **Check the measuring tool before trusting the measurement.** A mistake in the answer key made our design look 10 points worse than it was. I only caught it by reading raw paths.
4. **Recruit people who match the audience.** Most of our participants were students we knew, not newcomers. Next time I'd recruit through settlement agencies or ESL classes.

## Repository contents

```
├── README.md                       ← this case study
├── docs/
│   ├── tree-test-analysis.md       ← full tree test findings (my analysis)
│   ├── information-architecture.md ← tested menu vs final menu
│   └── accessibility-review.md     ← WCAG checks on the prototype
├── data/
│   ├── tree-test-results.csv       ← 30 anonymized task attempts
│   └── README.md                   ← what each column means
└── analysis/
    ├── analyze_tree_test.py        ← re-scores the tree test (Python, no dependencies)
    └── output.txt                  ← script output
```

## Credits

Team 10, CCT 380 (Prof. Luke Russell), University of Toronto Mississauga.
Research analysis (card sort, tree test): **Ibraheem Ahmad** · Final IA schematic: Sophie Gariepy · Prototype: Brandon Trickett · Presentation: Tricia Quach.

Participant names are replaced with P1–P6. This is a student project and is not affiliated with the Government of Canada.
