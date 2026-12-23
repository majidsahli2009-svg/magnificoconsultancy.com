/* Draws the demonstration dashboard once and saves the result, so the charts are part of the page before any script runs.
   Run after changing src/dashboard.html or assets/js/dashboard.js: node src/prerender.mjs && node src/build.mjs */
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright'), S = path.dirname(fileURLToPath(import.meta.url)), b = await chromium.launch(), g = await b.newPage();
await g.setContent(fs.readFileSync(S + '/dashboard.html', 'utf8')); await g.evaluate('window.__static = 1'); await g.addScriptTag({ path: S + '/../assets/js/dashboard.js' });
fs.writeFileSync(S + '/dashboard-static.html', await g.evaluate(() => (document.getElementById('dash').classList.remove('ready'), document.getElementById('dash').outerHTML).replace(/(\d+\.\d)\d{3,}/g, '$1')) + '\n'); await b.close(); console.log('dashboard drawn');
