# Mac handoff: redesign the Plus mascot with Gemini, then rebuild it in Blender

Written 16 Dec 2026 for a Claude Code session on Alam's Mac. The cloud session could not reach Gemini (no key) or the Mac,
so this part of the work moves to the Mac.

## Get the project
    git clone https://github.com/saadalamshariful-del/Nirog.AI.git
    cd Nirog.AI && git checkout claude/exciting-pascal-xmdf92
    cd bhs-handoff/website/bhs-site && python3 -m http.server 8080      # preview at http://localhost:8080
(Or unzip bhs-for-mac.zip, which holds the same website/ folder.) Build all pages with `python3 tools/build.py` after any change to tools/build.py.

## State of the site (all on this branch)
Company site plus three sibling sites: BHS Patient Access (us/ English, official named-patient access site run from the United States; py/ Spanish),
BHS Partner Portal (b2b/), BHS Health Tech (healthtech/). Health guides, mascot page (mascot.html), 20+ pages. axe: 0 violations; Lighthouse 100 for
accessibility and best practices. See README.md "Round 4" to "Round 7" and DESIGN.md.

## Rules that stay
- Keep noindex on every page and robots.txt Disallow all until launch.
- Xlimo-R (retatrutide) is pipeline only: never orderable, never in the patient portals.
- No invented facts: placeholders stay in [brackets] or yellow boxes. The US corporate office is "to be confirmed".
- The mascot never appears next to a prescription medicine, its pack or any claim, never holds a pill or syringe, and never gives medical advice. Final name still open ("Plus" is a working name).
- Send Google only what is needed: the current Plus renders (mascot/*.png) and text prompts. Nothing else from the company.

## The task
1. Make Plus cooler with Gemini. Use Gemini CLI (see website/skills/gemini-cli-delegate/SKILL.md) or Gemini in Chrome. Ask for a character sheet, a pose sheet and an extras sheet
   (prompts below). Save the images you like in mascot-concepts/ (new folder in bhs-site, committed).
2. Rebuild it in Blender from those concepts: edit tools/build_mascot.py (Blender 5.x, or `pip install bpy==5.2.3` on Python 3.13). It builds the current v2 character,
   renders the poses and exports mascot.glb. Keep real scale, clean geometry, materials named by role, Principled BSDF only (see website/skills/pharma-3d-website/SKILL.md, sections 10 and 11).
3. Additional stuff to add (Alam asked for "additional stuff"; confirm the list with him): more poses (walking, thumbs up, holding a tablet or phone showing a tick, sitting on the cross),
   an expression sheet, outfit and prop variants (courier bag, cap, sneakers, a sealed parcel with no medicine label, a globe), a simple rig and a short wave loop, a sticker set, and a smaller head-only avatar.
4. Export: PNG and WebP renders (transparent, 600 px), mascot-avatar, mascot-turnaround, mascot.glb (compress with gltf-transform meshopt, keep it under about 1 MB). Replace the files in mascot/.
5. Update the site: tools/build.py (mascot() helper, mascot_page() poses and notes), js/mascot.js if the model changes (rebuild with `node tools/bundle.mjs . js/mascot.js`), README.md and DESIGN-IDEAS.md.
6. Check: `python3 tools/build.py`, then tools/qa (axe and Lighthouse), and look at mascot.html, us/index.html and the 404 page in a browser at 1440 and 390 px.
7. Commit to claude/exciting-pascal-xmdf92 and push. Do not open a pull request unless Alam asks.

## Prompts for Gemini (edit freely)
Character sheet: "3D-rendered friendly mascot character for a global generic-medicines company, Bio Health Sciences. The character is the figure from the company logo: a round green head with a small blue plus-shaped tuft, a body split by a flowing swoosh from green to blue, standing on a green and blue medical cross. Make it a cooler, more modern collectible-toy look: glossy soft materials, expressive large eyes, confident pose, rounded proportions, sneakers, a small courier bag. White studio background, front, three-quarter and side views. No pills, no syringes, no text."
Pose sheet: "Same character, six poses on a transparent-looking light background: waving hello, pointing to the side with a wink, cheering with both arms up, thinking with a hand on the chin, thumbs up, and walking forward."
Extras sheet: "Same character with optional extras: a sealed plain parcel, a globe, a tablet showing a green tick, a cap, a visor, a sticker-style head-only avatar. No medicines, no packs, no logos other than the plus cross."
