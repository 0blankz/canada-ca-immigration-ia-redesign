# Accessibility review of the prototype

**Prototype:** [20-screen, medium-fidelity clickable redesign](https://claude.ai/artifact/7G51TeWBiFsP6G3PoQGLsx) built in Claude Design (home page, 13 section pages, search results, and content pages for three task flows).

**Task flows**
- **A. Sponsor your sister:** Home → Bring your family to Canada → Sponsor family to live in Canada permanently → Sponsor your brother, sister or other relative
- **B. Get a SIN:** Home → Settling in Canada → Get a SIN (or via Search → results → Get a SIN)
- **C. Find free language classes:** Home → Settling in Canada → Learn English or French → Find free language classes near you

Every screen shows where the user is with a highlighted navigation item, a heading that matches the link they clicked, and breadcrumbs.

## Review scope

We ran four checks on the home page and every screen of Flow A (screens 01, 07, 08, 09).

| Check | Method | Result | Next step |
|---|---|---|---|
| **Headings** | Wrote out each screen's heading outline from the code; compared each H1 to the link that leads to it | One H1 per screen, no skipped levels | Make link text on screen 08 match screen 09's H1 exactly; fix the duplicated browser tab title on the home page |
| **Keyboard order** | Numbered Tab stops on screen 08 and compared them with the layout | Tab order matches the visual order (header → breadcrumbs → side menu → content → footer). With the skip link, the task link is 6 presses away. **Issue:** Enter in the search box does nothing because Search is a link, not a form button | Wrap search in a form with a real submit button; point the logo at Canada.ca; make the skip-link target focusable |
| **Link wording** | Read every link and button out of context | No "click here" or "read more"; "Français" is marked as French for screen readers. **Issues:** choice links on screen 08 include their descriptions inside the link; some placeholder links | Move descriptions out of the link text (`aria-describedby`); replace placeholders |
| **Text contrast** | Calculated every text/background pair with the WCAG 2.2 formula (target 4.5:1, SC 1.4.3) | All pairs pass AA: body text 17.2:1, grey text 8.9:1, header/buttons 15.1:1; card borders 3.5:1 pass the 3:1 rule (SC 1.4.11). **Issue:** search hint uses the browser default colour | Give the hint its own colour (#4a4a4a, 8.9:1) or show the example as visible text outside the box |

## Remaining barrier

The side menu still says "IRCC Applications." Screen reader users who navigate by links hear it without context, and people learning English may not know the acronym. A clearer label would be "Your immigration applications (IRCC)."

## Limitations

A code-level review confirms structure, colour and keyboard order. It doesn't show whether real users can finish the tasks or how a screen reader actually announces the pages. Next, we'd test with newcomers still learning English and with screen reader (NVDA, VoiceOver), keyboard-only and low-vision users, starting with the SIN flow because it depends on the search box.
