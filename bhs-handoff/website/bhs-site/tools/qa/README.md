Quality checks used on the preview (axe-core and Lighthouse on every page, desktop and mobile).

    cd website/bhs-site && python3 -m http.server 8080 &        # serve the site
    cd tools/qa && npm i lighthouse axe-core playwright          # once
    node axe.cjs      # writes axe-results.json (needs a Chromium for Playwright: npx playwright install chromium)
    node lh.cjs       # writes lh-results.json; set the Chromium path inside lh.cjs if Playwright's is not found

Both scripts read pages.json. Results of the 16 Dec 2026 run are summarised in ../../README.md.
