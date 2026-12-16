# BHS website: design ideas for the developer (16 Dec 2026)

Ideas that go beyond the preview, each tied to a real BHS fact. Pick a set; the company decides.
Cost: S (a day or two), M (a week), L (more). ⚠️ means it needs a company fact or an approval first.

## Recommended set for the 31 December launch

1. **Plus as the patient guide** (S). Already in the preview as five poses, a turnaround sheet and a GLB (version 2, 16 Dec). Next: rig it in Blender (armature plus shape keys for blink, smile and brows) so the developer can play short glTF animations: a wave on portal load, a cheer when a request is sent, a blink every few seconds. Compress the GLB with meshopt before launch (about 790 KB now).
   Next: a short Lottie or SVG loop (blink, wave) for the portal welcome, with a still under reduced motion.
   Keep Plus out of product, dosing and safety messages (rules on mascot.html).
2. **Verify a pack with the camera** (M). The pack's QR opens /verify?code=… and the page shows batch, expiry
   and recall status from Nirog.AI. html5-qrcode (Apache-2.0) for scanning in the browser. ⚠️ needs the batch database.
3. **Market map as a blister tray** (M). Each market is a cavity; filled, half-filled or empty by status
   (registered, under registration, named-patient only). Table of the same data under it. ⚠️ statuses from Regulatory only.
4. **Dossier fan for partners** (S). CTD modules 1 to 5 fan out on scroll, each with what a partner receives
   after the CDA. Text only, no dossier content on the public page.
5. **CEO letter** (S). A short signed letter from Monjurul Alam on the about page and in the launch release.
   ⚠️ written and approved by him.

## Further ideas

| Idea | Where | Anchor (real fact) | Cost |
|---|---|---|---|
| Bioequivalence record as cards that flip to the reference brand | about, quality | Six BE products on biopharmabd.com | S |
| Quality lab tour: one scrolling strip of instrument photos (HPLC, GC, AAS) | about | QC lab list on biopharmabd.com ⚠️ photos | S |
| Partner login: orders, CoAs, temperature logs, dossier updates | partners | Partner portal mock on health-tech | L |
| Named-patient eligibility helper per country | portals | Country rule cards ⚠️ Regulatory content | M |
| Recall alert sign-up by batch (opt-in, email only) | portals | Nirog.AI recall-to-patient idea | M |
| Bangla and Portuguese versions | whole site | Bangladesh home, Brazil/Paraguay corridor ⚠️ translators | M |
| Event page with CPHI and congress meetings, booking slots | newsroom | BHS attends trade fairs ⚠️ dates | S |
| Careers page for the global wing | company | New company in 2026 ⚠️ roles | S |
| Sustainability page (packaging, cold chain, waste) | company | ⚠️ needs real programmes | M |
| Real patient stories (replace the fictional samples) | stories | ⚠️ consent and MLR review | M |

## Held back, and why

- Cartoon pill or syringe mascot: makes medicine look like a toy; Plus is the logo figure instead.
- Price comparisons or "cheaper than the brand" claims: comparative claims need approval and differ by market.
- A symptom checker or dosing chatbot: a medical device in most markets (see health-tech page).
- Streaks or rewards for taking medicine: pressure on patients; the reminders stay neutral.

## Build notes

- Pages: tools/build.py. Hero bundle: node tools/bundle.mjs . js/hero.js. Mascot viewer: node tools/bundle.mjs . js/mascot.js.
- Mascot: tools/build_mascot.py (pip install bpy==5.2.3; python tools/build_mascot.py OUT, then trim to 600 px squares). Poses: rest, wave, point, cheer, think; turnaround views; avatar.
  Compress the GLB with gltf-transform (meshopt) before launch; it is 214 KB now.
- SEO: switch robots.txt and the noindex meta at launch; SITE is https://bhsplc.com.
