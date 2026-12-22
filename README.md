# Magnifico Consultancy website, version 2.0

Static website for www.magnificoconsultancy.com on GitHub Pages.

## Structure
```
src/config.mjs            contact details, form address, counters
src/content/              text of services, industries and articles
src/legacy/               kept content: guides, calculators, claim check, videos
src/dashboard.html        frame of the demonstration dashboard
src/build.mjs             templates; writes all pages to the root folder
src/images.py             grades images and writes all sizes
src/film.sh               joins the film frames into the hero film
src/render/               3D scenes (Blender, Python)
assets/                   css, js, fonts, images, video, logos, posters
*.html                    GENERATED. Do not edit by hand
CNAME, robots.txt         domain and search settings. Do not delete
logo.png, archivo.woff2   still used by the weekly LinkedIn task. Do not delete
```
The brief suggested a `public/` folder. GitHub Pages serves the root here, so the same folders are in `assets/`.

## Install and build
You need Node 20 or newer. There are no packages to install.
```bash
node src/build.mjs
```
## See it on your computer
```bash
python3 -m http.server 8000
```
Then open http://localhost:8000.

## Test
```bash
node src/check.mjs
```
Needs Playwright. It checks links, errors, sideways scroll at six widths, metadata, the form (simulated), the dashboard and reduced motion.

## Publish
1. Work on a branch and build.
2. Merge to `main`. GitHub Pages publishes it in one or two minutes.
3. To go back to the old site, restore the branch `backup-before-2.0`.

## Change things
- **Phone, email, form:** `src/config.mjs`.
- **A new article:** add a block in `src/content/articles.mjs`, then build. Menu lists, sitemap and "read next" update themselves.
- **A new service or industry:** add a block in `src/content/services.mjs` or `industries.mjs`.
- **A real Magnifico project:** add it to `CASES` in `src/build.mjs` only with the client's written permission, and never mix it with the founder's earlier experience.

## Images
Render or place a 16:9 picture as `NAME.png` in a folder, then:
```bash
python3 src/images.py FOLDER NAME
```
This writes AVIF, WebP and JPG in four sizes and the sharing picture. See `ASSET-GUIDE.md`.

## Replace the hero film
1. Export 1920 × 1080, 12 to 15 seconds, no sound, first and last frame alike.
2. Save as `assets/video/hero-engineering.mp4` (H.264) and `hero-engineering.webm` (VP9), 5 to 12 MB at most.
3. Replace the picture `offshore` too, because it is shown while the film loads and on phones.
Phones, data saver and reduced-motion visitors get the picture only.

## Search and visitor numbers
- **Search Console:** put the verification code in `searchConsole`.
- **Visitor counter:** put the GoatCounter site code in `goatcounter`. It sets no cookies. Then add one sentence to the privacy page.
- **Google Analytics 4:** put the ID in `ga4`. Consent starts as "denied", so a consent banner and new privacy text are needed before full use.

## Later
Arabic version, client case studies, more articles, and photographs of real work with permission.
