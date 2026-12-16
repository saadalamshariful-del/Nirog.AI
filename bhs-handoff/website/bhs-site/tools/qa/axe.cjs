const { chromium } = require('playwright'); const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const pages = require('./pages.json'); const out = {};
(async () => {
  const b = await chromium.launch();
  for (const [w,h,tag] of [[1440,900,'desktop'],[390,844,'mobile']]) {
    for (const pg of pages) {
      const p = await b.newPage({ viewport: { width: w, height: h } });
      await p.goto('http://localhost:8080/' + pg, { waitUntil: 'load' }); await p.waitForTimeout(500);
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 350) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } window.scrollTo(0, 0); });
      await p.waitForTimeout(700);
      await p.evaluate(axeSrc);
      const r = await p.evaluate(() => axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice'] } }));
      out[tag + ':' + pg] = r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length, sample: v.nodes.slice(0,3).map(n => n.target.join(' ') + ' | ' + (n.failureSummary||'').split('\n').slice(1,3).join(' ').slice(0,200)) }));
      await p.close();
    }
  }
  fs.writeFileSync('axe-results.json', JSON.stringify(out, null, 1)); await b.close(); console.log('axe done');
})();
