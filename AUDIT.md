# Audit of the website before version 2.0
Checked on 22 December 2026, at commit `abd9852` (branch `backup-before-2.0`).

| # | Area | What was found | Decision |
|---|---|---|---|
| 1 | Technology | Plain HTML, CSS and JavaScript. No framework, no build step | **Keep static.** Add a small generator without packages |
| 2 | Structure | 18 pages and all assets in the root folder | **Improve.** Source in `src/`, assets in `assets/`, pages stay in the root so old addresses work |
| 3 | Code | Header and footer copied by hand into every page, scripts inside pages | **Replace** with shared templates |
| 4 | Components | Buttons, tables, forms, diagonal cut corner | **Keep** the cut corner as the brand signature, rebuild the rest |
| 5 | Logo and images | Good logo. One film and one city picture used everywhere | **Keep** the logo. **Replace** images with an original set |
| 6 | Navigation | 7 links, no dropdowns, no About, Industries or Experience | **Replace** |
| 7 | Content | Clear and honest, aimed at small contractors only | **Keep** the substance, widen the positioning |
| 8 | Phone layout | Works, no sideways scroll | **Keep** this standard |
| 9 | SEO | Titles, descriptions, canonicals, sitemap, basic schema | **Keep** addresses. **Improve** titles, schema and internal links |
| 10 | Form | Formspree form `xnjlakew`, 4 fields, tested only with simulated answers | **Keep** the address. Add fields and checks |
| 11 | Hosting | GitHub Pages from `main` | **Keep** |
| 12 | Domain | `CNAME` = www.magnificoconsultancy.com | **Keep, not touched** |
| 13 | Performance | 614 KB of three.js on the home page, 2 MB film, JPG only | **Replace** with AVIF/WebP and a film that loads after the page |
| 14 | Accessibility | Good base. No pause button for moving pictures | **Improve** to the WCAG 2.2 AA target |
| 15 | Security | No secrets in the code. HTTPS. Form has a honeypot | **Keep** |

Also found: the LinkedIn link used the name `magnifico-consultancy`, which nobody had confirmed. It now uses the page's own number, 112817288. There was no visitor counter.

## Technical choice
A move to Next.js or React would add a build chain and hundreds of packages for a site that has no accounts, no database and few interactive parts. Static pages load faster, cost nothing on GitHub Pages and cannot break when a package changes. The generator uses only Node itself. If Magnifico later sells a logged-in product, that should be a separate application on its own subdomain.

## Design references
Jacobs, AECOM, Accenture, McKinsey and Arup were named as references. Their websites are blocked on the build machine, so they were **not** studied live. General knowledge of their style guided the direction, and nothing was copied.
