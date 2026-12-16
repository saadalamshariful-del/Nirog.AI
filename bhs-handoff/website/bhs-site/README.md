# Bio Health Sciences (BHS) website preview (16 Dec 2026)

Static site, no build step to view. Open it through a local server (ES modules do not load from file://):

    cd bhs-site && python3 -m http.server 8080      # then open http://localhost:8080

Edit pages in tools/build.py (data at the top: products, portal product lists, English and Spanish strings),
then run `python3 tools/build.py` to regenerate every HTML file.

## Round 3 (16 Dec): SEO, GEO, newsroom
- SEO: every page has a canonical link, Open Graph and Twitter tags, hreflang between the US (en-US) and Paraguay (es-PY) portals,
  breadcrumbs and schema.org JSON-LD (Organization with parent, WebSite, AboutPage + Person for the CEO, ItemList of Drug
  with prescriptionStatus, FAQPage on partners and both portals, MedicalWebPage, SoftwareApplication for Nirog.AI, NewsArticle).
  sitemap.xml and robots.txt are generated. SITE in tools/build.py is https://bhsplc.com.
  Preview stays noindex and robots.txt disallows all: switch both at launch (see the comments).
- GEO (AI search): llms.txt summary, a dated fact sheet on about.html, a partner FAQ, short checkable statements.
- Newsroom: newsroom.html (releases, media kit with logo, colours, pack shots, boilerplate, media contact slot) and
  press/2026-12-31-bhs-launch.html, a DRAFT launch release, embargoed and marked for CEO and legal approval; the CEO quote is a slot.
- Privacy summary page; portal FAQs (payment, lead time); "Have these ready" checklist on the request pages; news teaser on home.
- Hero: js/hero.min.js is one minified bundle (three + addons + Lenis + hero, 852 KB, 221 KB gzipped) built by tools/bundle.mjs;
  edit js/hero.js, then rebuild the bundle. The import map is gone.

## Round 5 (16 Dec): mascot version 2
- Alam found version 1 too simple. Redesigned from mascot-design principles (strong silhouette, readable face, a prop that tells the brand story):
  plus-shaped tuft, big eyes with highlights, moving brows, cheeks, open-mouth expressions, white collar, BHS badge, courier bag
  (shipping medicines across borders; it never shows medicine), mitten hands, shoes, body split along the logo's swoosh.
- Poses: rest, wave, point (wink), cheer, think; mascot-avatar; mascot-turnaround (front, 3/4, side, back); mascot.glb (42.8k triangles, about 790 KB).
- 404 now uses think. mascot.html shows all poses, the turnaround and design notes. Not yet seen in a real browser.

## Round 4b (16 Dec): mascot version 1
- Plus (working name): the logo's figure (green head, green-to-blue swoosh body) on the logo's cross, modelled in Blender
  by tools/build_mascot.py (bpy 5.2.3). Renders: mascot/mascot-rest|point|wave (PNG + WebP, transparent), mascot-avatar, mascot.glb (11.4k triangles).
- Used on the portal welcome (wave), My medicines (point), health tech patient tools, 404 (rest), media kit, and mascot.html
  (3D turntable from js/mascot.min.js, poses, where it appears and never appears, voice).
- DESIGN-IDEAS.md lists further ideas for the developer.

## Round 4 (16 Dec): checked on screen, design fixes, health guides
- First look in a real browser (Chromium, 1440 and 390 px): fixed the desktop nav (wrapped and clipped, now collapses below 1240 px), the hero h1 line height and the product card image sizing in css/bhs.css.
- New Health guides (unbranded, apart from products): guides.html, breast-health.html, back-pain.html, js/guides.js. A monthly calendar reminder and check log, and a pain diary with a print view; all kept in localStorage, nothing sent. Drawings are original. Needs medical and MLR review before launch; reviewer slots are empty.
- DESIGN.md holds the Concept Card, checks run, idea backlog and open decisions.
- Still noindex; Xlimo-R is still pipeline only.

## Pages
Company site (B2B): newsroom, privacy, press/, index (scroll capsule-pot hero with the BHS label), about, portfolio (filter + product details),
partners (ways to partner, steps, market table slot, business enquiry), stories (patient video slots),
health-tech (Nirog.AI, verify a pack, BSA and creatinine clearance calculators, partner portal), patients (portal hub), 404.
Patient portals: us/ (English) and py/ (Spanish), each with index (medicines, how it works, country rules, questions),
request (six-step physician request), my-care (dose reminders, refill planner, order tracking, side-effect report).

## Rules kept
- No invented facts: Bio Pharma history, certificates, leadership, market statuses, contacts are [brackets] or yellow Placeholder boxes.
- Patient story videos (video/story-1..3.mp4 + .vtt) are FICTIONAL SAMPLES made with ffmpeg from the pot poster, labelled on screen, in captions and on the page. Replace with real, consented, MLR-reviewed stories before launch (STORIES in tools/build.py).
- Bio Pharma facts on home and about come only from biopharmabd.com/manufacturing/quality-control and Alam's screenshot of it (read 16 Dec 2026): since 1999 (site description), GLP QC lab and its instruments, cleanroom and utilities, QMS reviews, six BE products at a US-FDA-approved CRO, MD and CEO Dr Lokiat Ullah (parent). BHS CEO Monjurul Alam (Alam, 17 Dec). Certificates, milestone years, CRO name and accepting regulators stay placeholders.
- Xlimo-R (retatrutide) is shown only as a pipeline item on the company site, never in a portal and never orderable.
- Every portal product carries an editable availability note (US: FDA personal importation and patents).
- Portal product lists live in PORTAL_PRODUCTS in tools/build.py for the company to set.
- Calculators show formula, inputs and units; device and HCP-gate caveats stay on the page.
- Nothing is sent anywhere. Forms validate and say they are a preview. Reminders, refills and the dose grid stay in localStorage.

## Demo values
Order tracking: reference BHS-DEMO, code 123456. Verify a pack: BHS-DEMO-0001.

## Checked here
jsdom checks on all 14 pages: no script errors, one h1, labels and error slots, links, anchors and assets, copy rules,
wizard validation, reminders, refill date, tracking demo, calculators (BSA 1.82 m2 at 170 cm/70 kg; CrCl 78 mL/min),
pipeline filter, product dialog, no pipeline product in the portals. Colour contrast of the main pairs is 4.7:1 or better.
Real browser (Chromium via Playwright, 16 Dec 2026): all 20 pages at 1440 and 390 px, no console errors or failed requests, no sideways scroll.
axe-core 4.x (WCAG 2.0 to 2.2 A and AA plus best practices) on all 20 pages at both sizes: 0 violations after the round 5 fixes
(heading order via aria-level, keyboard-reachable scrolling tables, a landmark around the portal bar).
Lighthouse on all 20 pages, mobile and desktop: accessibility 100 and best practices 100 everywhere; performance 99 to 100 on every page
except the home page (68 mobile, 73 desktop, because the 3D hero costs 650 ms to 3.4 s of main-thread time in this software-rendered
headless browser; measure on a real phone). SEO scores 69 on purpose: the preview is noindex.
Hosting items still open: gzip or brotli, cache headers, minified CSS and JS (Lighthouse flags them only because python http.server serves raw files).
NOT checked: real iPhone and Android devices, a throttled cold load on real hardware, the fresh-critic pass.

## Images
From the client's uploads: logo in two versions (flat, and gradient on a transparent background made from the JPG), Osimo bottle,
Xlimo-T pre-filled syringe (cropped clear of a share-button overlay) and Xlimo-T carton, Xlimo-R carton in silver and in purple
(pipeline only; shown in the Xlimo-R product details, never in a portal, never orderable), silver hex-pot concept, capsule-pot poster.
The share buttons on the Xlimo-T carton and the purple Xlimo-R carton were painted out by interpolating across them; clean originals
would be better. The gradient logo's edge is rough on dark backgrounds, so use it on light ones until a vector or high-resolution file arrives.
Not used yet: the white hex pot (the screenshot cuts off its base and a button covers its edge) and the team photo (waiting for Alam to say where it goes).
Cards show the first pack image (Xlimo-T: the carton); product dialogs add a second one (Xlimo-T: the syringe) when a product has img2 and alt2 in PRODUCTS (tools/build.py).

## Round 6 (16 Dec): mascot merged into the cloud project
- Merged the website channel's site (mascot version 2, mascot page, DESIGN-IDEAS.md, js/mascot*.js, tools/build_mascot.py) with this project's
  health guides, nav and card fixes, carton and logo images, accessibility fixes and Lighthouse and axe notes (three-way merge of tools/build.py, css/bhs.css and README.md).
- mascot.html and the 8 pages that carry the mascot: axe 0 violations at 1440 and 390 px, no console errors, 3D viewer loads on desktop and phone.
- The mascot sits in page headers only, never next to a medicine pack or claim. Final name still to be chosen. Still noindex; Xlimo-R still pipeline only.

## Round 7 (16 Dec): sites structure, US site as the global patient access site
- The company site now points to four sites, each with its own shell: BHS Patient Access (us/, English, the official named-patient access site run
  from the United States; py/ is the Spanish portal for Paraguay), the new BHS Partner Portal (b2b/: overview, catalogue, partner access request)
  and the new BHS Health Tech site (healthtech/, built from the former health-tech.html body; health-tech.html is now a short overview).
  Folders now, each can move to its own subdomain at launch. The home page has a guide line with the mascot pointing to the three doors.
- The English patient site says it serves physicians in other countries, with each country's rules deciding what is sent. The US corporate office
  is only a placeholder ("to be confirmed"): the company has not confirmed it. hreflang for us/ is now "en" (was en-US).
- Partner Portal catalogue shows Xlimo-R only in a separate "In development" table: no request or order button, development partnering only.
  Xlimo-R is still absent from both patient portals.
- Checked: axe 0 violations and no console errors on the 8 changed pages at 1440 and 390 px; verify-a-pack and the partner form work.
