// Render guide.html to PDF and page previews. Usage: node build.js [previewDir]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const here = __dirname;
  const repo = path.resolve(here, '../../..');
  const out = path.join(repo, 'public/downloads/nhf-world-aids-day-2026-guide.pdf');
  const previews = process.argv[2];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto('file://' + path.join(here, 'guide.html'), { waitUntil: 'networkidle' });
  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (previews) {
    const n = await page.locator('section.page').count();
    for (let i = 0; i < n; i++) {
      await page.locator('section.page').nth(i).screenshot({ path: path.join(previews, `p${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await browser.close();
  console.log('wrote', out);
})();
