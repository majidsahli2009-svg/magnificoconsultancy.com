# Implementation report, Magnifico 3.0
23 December 2026. Branch `claude/magnifico-3-0`. Published to `main` on 23 December 2026 with the owner's approval.

## What changed
- **Menu:** 7 links and about 30 sub-links became 5 links, one button and one short list. The logo is Home. Calculators, templates and videos moved to "Resources" in the footer.
- **Home page:** 13 sections became 7, plus one line of transition. 329 words in place of 884, dashboard not counted. Desktop height 12,221 to about 7,270 pixels, phone 16,657 to about 8,590.
- **Dashboard:** second section after the hero. New: play button, one-sentence verdict, milestone forecast, a run from week 8 to 24 when it comes into view. The charts are now in the page before any script runs, so "The dashboard needs JavaScript" is gone.
- **Capabilities:** four equal cards with technical drawings.
- **Industries:** four groups. All seven industry pages stay.
- **Experience:** five cards with the same five fields, clearly marked as the founder's work before Magnifico.
- **About:** one opening, leadership, approach, quality and governance. Vision, mission, philosophy and values removed.
- **Service pages:** one order for all: headline, problem, what we provide, what you receive, example, steps, industries, questions, contact.
- **Industry pages:** each has its own list of deliverables.
- **Signature:** tangled lines that settle into order, with the critical path in orange. Orange is used only for critical work and delay.
- **Disclaimers:** one footer line and small asterisks.

## Files changed
`src/build.mjs`, `src/dashboard.html`, `src/content/services.mjs`, `src/content/industries.mjs`, `src/config.mjs`, `src/check.mjs`, `assets/css/site.css`, `assets/js/site.js`, `assets/js/dashboard.js`, the documents and all generated pages. New: `src/prerender.mjs`, `src/dashboard-static.html`. No address changed, so no redirect is needed. `CNAME`, `robots.txt`, DNS, the form address and downloads are untouched.

## Test results
| Test | Result |
|---|---|
| 41 pages at 1440, 1280, 1024, 768, 430, 390 and 360 pixels: errors, missing files, sideways scroll | Pass |
| Links, titles, descriptions, canonical, headings, structured data | Pass |
| Form: empty, wrong, correct, offline | Pass, with a **simulated** answer from Formspree |
| Dashboard: numbers, filter, play, pause, and content without scripts | Pass |
| Film: plays, pauses, not loaded with reduced motion | Pass |
| axe-core accessibility scan, 41 pages at 1440 and 390 pixels | 0 violations |
| Lighthouse home page, phone | 100 performance, 100 accessibility, 100 best practices, 100 SEO |
| Lighthouse, 5 pages, phone and desktop (before the last header fix) | Performance 96 to 100, SEO 100 |
| LCP / CLS | 0.2 to 1.4 s / 0 |
| Slowest interaction, home page, processor slowed 4 times | 112 ms |

Lighthouse and interaction times are from a local test server, not from the live site.

**Not tested:** a real enquiry, Safari, Firefox and Edge, real phones, a screen reader, Core Web Vitals of real visitors.

## Scores
Design scores are the builder's own opinion. An independent review should confirm them.

| Area | Score | Evidence |
|---|---|---|
| Brand identity | 9 | One signature and one colour rule on every page |
| Typography | 9 | Three typefaces, sizes inside the brief's ranges |
| Layout and alignment | 9 | One width (1,248 px), one grid, seven widths checked |
| Colour | 9 | Brief's palette; contrast scan passes |
| Imagery | 8 | Consistent, but computer-generated. Real photographs would be stronger |
| Video | 8 | Four scenes, 12 s, light. Computer-generated |
| Animation | 9 | Short, purposeful, off with reduced motion |
| Home content, conciseness | 9 | 63% fewer words |
| Services | 9 | Outcome, scope and deliverables on every page |
| Industries | 9 | Own challenge, drivers and deliverables on every page |
| Experience | 8 | Honest and clear. No published client project yet |
| Technology | 9 | Working critical path calculation |
| Navigation | 9 | 5 links |
| Mobile | 9 | Checked in a browser at 430, 390 and 360 px, not on real phones |
| Accessibility | 9 | 0 violations; no screen reader test |
| SEO | 9 | Lighthouse 100; ranking not measured |
| Performance | 9 | Targets met locally; live data missing |
| Conversion | NOT TESTED | Needs real visitors and one real enquiry |
| Security | 9 | No packages, no secrets, form fields checked. No outside audit |
| Consistency | 9 | All pages come from one generator |

## Missing, only the owner can supply
1. Portrait of the founder. 2. A real project with the client's written permission. 3. Real P6 or Power BI screens without client data. 4. One real enquiry, to confirm that mail arrives at info@magnificoconsultancy.com.

## Publish, after approval
```bash
git checkout main
git merge --no-ff -m "Publish Magnifico 3.0" claude/magnifico-3-0
git push origin main
```
To go back: `git revert -m 1 HEAD` on `main`, then push.

---

# Version 3.1
23 December 2026. Published to `main` on 23 December 2026 with the owner's approval.

**Finding:** the latest text review read a stored copy of the home page and the Technology page from 22 December, and the new version of other pages. The quoted lines ("The dashboard needs JavaScript", "Uncertainty isn't", seven industry cards) are not in the live files. All 41 pages have the same header and footer; `src/check.mjs` now tests this.

**Changed**
- Missing spaces in the page code between headline lines and in the footer, so text readers and search engines read separate sentences
- Hero: line with service and city; buttons "Discuss a project" and "Try the live demo"
- One line for each sector, line drawings for the five project environments, three articles on the home page
- Bracket that shows which steps repeat in every reporting period
- Dashboard: loading message, error message with the fixed week 24 view, and tests for both the error state and a browser without scripts
- Contact form: "Project type" removed, "Independent schedule review" added
- Content security rule: no plug-ins, forms can be sent only to this site and Formspree

**Not taken over:** orange buttons (orange means critical path or delay), new typefaces (the two reviews disagree; Manrope stays), a top menu with 7 or 8 links (5 links and one button; the logo is Home).

**Tests:** 41 pages at 7 widths, all passed. axe-core on 82 page views: 0 violations. Lighthouse home page: phone 97/100/100/100, desktop 100/100/100/100. LCP 1.5 s and 0.4 s, CLS 0, slowest interaction 112 ms with a processor slowed 4 times. All on a local test server.

**Still open, owner only:** one real enquiry, a founder photograph, a real project with written permission.

# Version 3.2
23 December 2026. Branch `claude/magnifico-3-2`.
- The dashboard's loading and error messages were hidden in the page code, so text crawlers read them as if the dashboard had failed. They are now written by the style sheet only when needed.
- Progress figures show one decimal, so planned, actual and variance agree. A new test checks variance and SPI for every week from 2 to 50.

# Version 3.3
23 December 2026. Branch `claude/magnifico-3-3`.
- "Why Magnifico" on the About page, six points, and the heading "We exist to make project decisions easier" is back
- Two new sample documents, calculated from the demonstration programme: a monthly progress report and a schedule health check. Linked from Services, Experience and the dashboard
- Enquiry form: "Country" is now "Project location", "Project type" is back as an optional field; privacy text updated
- Not taken over: the line about ISO certification (the reviews disagree) and a photograph or biography, which the owner has to supply

# Version 3.4
28 December 2026. Branch `claude/magnifico-3-4`. At the owner's request the site speaks as a company: names, degrees, certificates and job titles of the founder are removed from all pages and from the sample delay report. Company facts take their place. Nothing about size, staff, offices or client projects was invented, and the pages still say that the experience shown was gained by the leadership before Magnifico.
