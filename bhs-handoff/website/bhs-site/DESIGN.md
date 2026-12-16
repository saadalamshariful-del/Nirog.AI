# Design record: Bio Health Sciences preview

Written 16 December 2026 under the pharma-3d-website and pharma-access-health-tools skills. It records the concept, the checks
run against the design floor, the ideas held back, and the decisions the company must make.

## Concept Card
- **Idea:** Access, opened. A medicine pot unscrews as you scroll and the site opens behind it.
- **Metaphor:** the pot is the company's own pack; the lid coming off is the site opening to partners and patients.
- **Signature:** the capsule-pot scroll scene on the home page, wearing the real BHS label (logo, green and blue wave).
- **Emotion in the first three seconds:** calm and exact, a pack you could pick up.
- **Motion verb:** unscrews and pours. Hover and press stay small colour and surface changes.
- **Screenshot frame:** the lid lifting away with the pot tilted, headline "The global wing opens".
- **Anchor (real fact):** the BHS label and the hexagonal pot concept supplied by the company. Nothing else is invented.

## Material inventory
- Real: logo, Osimo bottle, Xlimo-T syringe, Xlimo-R carton (pipeline only), silver hexagonal pot concept, capsule-pot poster, facts quoted from biopharmabd.com (see README).
- Absent, shown as placeholders: certificates, market statuses, partner names, CRO name, milestone years, patient stories, CEO quote.

## Checks run (16 December 2026, Chromium 1440 and 390 px)
- Design floor, rules 1 to 15: no `transition: all`, no `100vw` outside the dialog width, `overflow-x: clip`, tokens only, no tracked all-caps labels, no middle-dot strings, no purple gradients. One backdrop blur on the sticky header (kept; it carries legibility over the hero).
- Fixed after viewing on screen: desktop nav wrapped and clipped its button (now one line, collapses to a menu below 1240 px); hero heading lines touched (line height 1.05); product cards stretched to the tallest image (fixed 4:3 image box).
- All 15 pages: no script errors, no failed requests, no sideways scroll at 1440 and 390 px.
- Not yet done: Lighthouse and axe-core runs, a throttled phone cold-load, real iPhone and Android devices, the fresh-critic loop.

## Idea backlog (idea engine, section 21)
Chosen and built: **tool** health guides with a local reminder and diary (breast health, back pain and sciatica); **micro delight** the 404 "This cavity is empty" (already present).
Held back, with reasons:
- Market globe with an equal sortable table: needs Regulatory to confirm every market status first.
- Verify-a-pack as a seal-peel moment: good fit for the capsule verb, needs a decision on real batch data.
- Stability-conditions colour shift (30 C, 75% RH): needs the company's own stability facts.
- Dossier fan-out by CTD module: needs the sample dossier index approved for public view.
- Frame-sequence low tier for the hero: add once the Blender source for the pour is available.

## Health guides: scope and limits
Unbranded and apart from product pages. They never name a BHS medicine. The patient side only informs, reminds and records; no score, no risk number, no photo upload, nothing leaves the device. The twelve drawings are original line drawings, not the fruit-in-a-carton card of Know Your Lemons.
Clinician side (BI-RADS reference, red-flag screen, referral letters), imaging AI and licensed questionnaires (STarT Back, Oswestry) are not built. Every sentence needs clinician and MLR review; the medical reviewer slot is empty on purpose.

## Open decisions for the client
1. Does the company want an unbranded health-information area at all? (Medical Affairs, Regulatory, Legal.)
2. Medical reviewer, review dates, and the national guideline each market quotes.
3. Which certificates may be claimed; first named-patient countries; payment route; data region; languages.
4. Real patient stories to replace the three fictional sample videos.
