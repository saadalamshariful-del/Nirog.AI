const fs = require('fs'); const { chromium } = require('playwright');
const pages = require('./pages.json'); const res = {};
(async () => {
  const lighthouse = (await import('lighthouse')).default; const { launch } = await import('chrome-launcher');
  const chrome = await launch({ chromePath: chromium.executablePath(), chromeFlags: ['--headless=new','--no-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader'] });
  for (const mode of ['mobile','desktop']) {
    for (const pg of pages) {
      const cfg = { extends: 'lighthouse:default', settings: { onlyCategories: ['performance','accessibility','best-practices','seo'], formFactor: mode, screenEmulation: mode === 'desktop' ? { mobile:false,width:1350,height:940,deviceScaleFactor:1,disabled:false } : undefined, throttlingMethod: 'simulate' } };
      if (mode === 'desktop') { cfg.settings.throttling = { rttMs:40, throughputKbps:10240, cpuSlowdownMultiplier:1, requestLatencyMs:0, downloadThroughputKbps:0, uploadThroughputKbps:0 }; }
      try {
        const r = await lighthouse('http://localhost:8080/' + pg, { port: chrome.port, logLevel: 'error', output: 'json' }, cfg);
        const l = r.lhr, a = l.audits;
        res[mode + ':' + pg] = {
          scores: Object.fromEntries(Object.entries(l.categories).map(([k, v]) => [k, Math.round(v.score * 100)])),
          fcp: a['first-contentful-paint'].displayValue, lcp: a['largest-contentful-paint'].displayValue, tbt: a['total-blocking-time'].displayValue, cls: a['cumulative-layout-shift'].displayValue, si: a['speed-index'].displayValue,
          weight: a['total-byte-weight'].displayValue,
          failed: Object.values(a).filter(x => x.score !== null && x.score < 0.9 && x.scoreDisplayMode !== 'manual' && x.scoreDisplayMode !== 'notApplicable' && x.scoreDisplayMode !== 'informative').map(x => x.id + ' (' + Math.round(x.score*100) + ')')
        };
      } catch (e) { res[mode + ':' + pg] = { error: String(e).slice(0, 200) }; }
      fs.writeFileSync('lh-results.json', JSON.stringify(res, null, 1)); console.log(mode, pg, JSON.stringify(res[mode + ':' + pg].scores || res[mode + ':' + pg].error));
    }
  }
  await chrome.kill(); console.log('lh done');
})();
