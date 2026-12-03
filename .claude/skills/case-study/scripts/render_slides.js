// Usage: node render_slides.js <folder> [file.html] -> writes one PNG per slide section into <folder>.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + process.argv[2] + '/' + (process.argv[3] || 'slides.html')); await p.waitForTimeout(1500);
  const names = { s1: "challenge", s2: "what-i-built", s3: "compliance-checkout", s4: "results" }; // section ids in the HTML
  for (const [id, n] of Object.entries(names)) await p.locator('#' + id).screenshot({ path: `${process.argv[2]}/${n}.png` });
  await b.close();
})();
