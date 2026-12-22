# Implementation report, Magnifico 2.0
22 December 2026. Branch `claude/magnifico-2-0`. Published to `main` on 22 December 2026.

## What was improved
- New positioning: "Engineering intelligence. Project certainty."
- New design system: colours, three typefaces, spacing, buttons, tables and forms in one style sheet
- Home page in 13 sections, with a working demonstration dashboard
- 7 services, 7 industries, about, experience, technology, insights, contact and legal pages
- Company experience and the founder's earlier experience are clearly separated
- 11 original 3D pictures in place of one city picture
- 614 KB of 3D code removed from the home page
- All pages come from one generator, so the menu and footer are written once

## Pages
41 pages. All old addresses still work. `guides.html` now sends visitors to `insights.html`.

| Group | Files |
|---|---|
| Main | `index`, `about`, `services`, `industries`, `experience`, `technology`, `insights`, `contact` |
| Services | `primavera-p6-planning-abu-dhabi`, `project-controls-consultancy-uae`, `construction-management-support-uae`, `delay-analysis-eot-claims-uae`, `tender-programme-preparation-uae`, `digital-project-intelligence`, `power-bi-project-controls-dashboards` |
| Industries | `industry-` oil-gas, energy, infrastructure, buildings, fabrication, mep, fit-out |
| Insights and tools | 4 guides, 7 articles, `videos`, `tools`, `eot-readiness-check`, `free-planning-templates-uae` |
| Other | `privacy`, `terms`, `thank-you`, `404` |

## Files
- **New:** `src/`, `assets/`, `README.md`, `AUDIT.md`, `ASSET-GUIDE.md`, `VIDEO-PROMPTS.md`, this report, `_config.yml`, `.gitignore`
- **Moved:** the 12 story videos (two more added), to `assets/video/stories/`
- **Removed from the branch:** `city.js`, `three.min.js`, `styles.css`, old `site.js`, `city.jpg`, `film.jpg`, `film.mp4`. They stay in branch `backup-before-2.0`
- **Not touched:** `CNAME`, `robots.txt`, form address, analytics (there was none), documents for download

## Packages
None for the website. Playwright is used for tests, Blender and Pillow only to make new pictures.

## Main film
`assets/video/hero-engineering`: 12 seconds, 1920 × 1080, 24 frames a second, no sound. MP4 6.2 MB, WebM 4.7 MB. Rendered at 1280 × 720 and enlarged. Platform, fabrication hall, bridge, digital model, then the platform again. It is not loaded on phones, with data saver or with reduced motion.

## Tests
Last full run: 41 pages at 1440, 1280, 1024, 768, 390 and 360 pixels.

| Test | Result |
|---|---|
| Page errors, missing files, sideways scroll | Pass |
| 139 links inside the site | Pass |
| Title, description, canonical, one main heading, sharing picture | Pass |
| Enquiry form: empty, wrong and correct entries | Pass, with a **simulated** answer from the form service |
| Menus by mouse and keyboard, focus always visible | Pass |
| Dashboard numbers agree with the text on the page | Pass |
| Film plays and can be paused; still picture with reduced motion | Pass |

**Not tested:** a real enquiry through Formspree, Safari and Firefox, real phones, a screen reader, and Lighthouse scores on the live server. WCAG 2.2 AA was the target; no outside audit was done.

## Known limits
- The reference websites (Jacobs, AECOM, Accenture, McKinsey, Arup) could not be opened from the build machine
- Files cannot be attached to the enquiry form. The page asks visitors to send them by email or WhatsApp
- The site has no visitor counter until an account code is added
- The pictures are computer-generated and the footer says so

## Decisions for the owner
1. Send one real enquiry after publishing and confirm that it arrives.
2. Check that info@magnificoconsultancy.com receives mail. The site shows this address.
3. Decide whether the founder's name and photograph appear on the About page. They do not today.
4. Give the GoatCounter code if visitor numbers are wanted.
5. Confirm the experience page: every line comes from the CV, without employer or client names.
6. Ask a lawyer to read the privacy page and the terms.

## Publish
```bash
git checkout main
git merge --no-ff -m "Publish Magnifico 2.0" claude/magnifico-2-0
git push origin main
```
To go back, if the merge is still the last commit on `main`:
```bash
git checkout main && git revert -m 1 HEAD && git push origin main
```
The old version is also kept in branch `backup-before-2.0`.
