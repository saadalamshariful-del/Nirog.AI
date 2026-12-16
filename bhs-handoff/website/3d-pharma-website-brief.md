# 3D Pharma Website: Design and Build Brief

**Named-patient access ordering + molecule export, with a scroll-driven capsule pot as the signature moment**

| | |
|---|---|
| Prepared for | Alam, International Marketing Division (IMD) |
| Default client | Beacon Pharmaceuticals PLC (written with `{{COMPANY}}` placeholders so it works for any pharma exporter) |
| Date | 15 Dec 2026 |
| Status | Build-ready brief, v1. A working starter kit sits next to it in `3d-pharma-kit/`. |
| Companion files | `3d-pharma-kit/` (Blender script, models, baked pour, prototype, test), `skills/pharma-3d-website/SKILL.md` (reusable skill) |

> **How to read the markers.** ✅ means I checked it on 15 Dec 2026 (a repo, a version, an API, or the kit actually running). ⚠️ means it needs a decision or a check by Regulatory Affairs, Legal or IT before it goes live. Anything without a marker is a design recommendation.

---

## Contents

1. [Vision, concept and audiences](#1-vision-concept-and-audiences)
2. [What we borrow from earlier work and from the best sites](#2-what-we-borrow-from-earlier-work-and-from-the-best-sites)
3. [Information architecture and page map](#3-information-architecture-and-page-map)
4. [Signature moment: the capsule pot](#4-signature-moment-the-capsule-pot)
5. [3D and Blender asset pipeline](#5-3d-and-blender-asset-pipeline)
6. [Tech stack](#6-tech-stack)
7. [Named Patient Access (NPA) order flow](#7-named-patient-access-npa-order-flow)
8. [B2B export flow](#8-b2b-export-flow)
9. [Design system](#9-design-system)
10. [Compliance and trust](#10-compliance-and-trust)
11. [Performance, accessibility and QA budgets](#11-performance-accessibility-and-qa-budgets)
12. [SEO, AI search and languages](#12-seo-ai-search-and-languages)
13. [Recommended skills, MCP servers, Blender tools and repos](#13-recommended-skills-mcp-servers-blender-tools-and-repos)
14. [Phased build plan](#14-phased-build-plan)
15. [Decisions needed from Alam](#15-decisions-needed-from-alam)
16. [Ready-to-paste prompt for Claude Code](#16-ready-to-paste-prompt-for-claude-code)
17. [Appendix: starter kit and verification log](#17-appendix-starter-kit-and-verification-log)
18. [Ideas bank (generated with the skill's idea engine)](#18-ideas-bank-generated-with-the-skills-idea-engine)
19. [Patient and clinician tools (web software features)](#19-patient-and-clinician-tools-web-software-features)
20. [Disease modules: breast health and sciatica](#20-disease-modules-breast-health-and-sciatica)

---

## 1. Vision, concept and audiences

### One-sentence concept

**"Access, opened."** A medicine pot unscrews as you scroll, the capsules pour out and become the doors into the site: a request for one patient on one side, supply for whole markets on the other. Scroll back up and the capsules fly home and the lid screws shut.

The pot is not decoration. It says what the company does in one gesture: it opens access to medicines that were out of reach, and every capsule leads somewhere useful.

### Two products in one site

| | **A. Named Patient Access (NPA / GPSP)** | **B. Molecule export (B2B)** |
|---|---|---|
| Who | Treating physicians and hospital pharmacists abroad; patients and caregivers (information and order tracking only) | Distributors, importers, MAH partners, CDMO/CMO and in-licensing partners, regulators, tender bodies |
| Job to be done | "Get this medicine to this named patient, legally and fast, and let me see where it is." | "Show me which molecules you can supply or license into my market, with which dossier, and how to start." |
| Core interaction | Guided request → document check → quote → payment → tracked delivery → follow-up | 3D globe of markets → market page → molecule catalogue → dossier or CDA request → partner enquiry |
| Tone | Calm, clinical, reassuring, no promotion | Confident, precise, evidence-first |
| Success metric | Complete, compliant requests per month; time from request to dispatch; drop-off per step | Qualified partner enquiries; dossier and CDA requests; markets opened |

### Secondary audiences

KOLs and conference visitors (for example BICS), job seekers, investors and journalists. They get a clean About, Quality, News and Careers area. They never see the order flow unless they choose it.

### What "best-in-class" means here

The site should score at least **7/10 on the Awwwards scale** (Design 40%, Usability 30%, Creativity 20%, Content 10%) while passing a pharma compliance (MLR) review. Usability carries 30% of that score, so a slow or confusing order form can sink a beautiful 3D site. The 3D work must make the site clearer, never slower to use.

---

## 2. What we borrow from earlier work and from the best sites

### From Alam's earlier work (past chats and sessions)

| Source | What to reuse | Why |
|---|---|---|
| **Axinix (axitinib) microsite rebuild** (Jul 2026) | A signature motif drawn from the drug's own mechanism (the branching-vessel SVG); Source Serif 4 + IBM Plex type pairing; deep navy + one warm accent on an off-white "paper" ground; a GPSP access-pathway section; numbered references; an Important Safety Information banner | It is already Beacon's most complete product-site thinking. Reuse the structure for every product page. |
| **GPSP website work and the "better named-patient platform" plan** (Dec 2026) | Physician-led requests; upload of prescription and import permit, checked before anything ships; live tracking in local languages; a licensed pharmacy or wholesaler in each country; cold-chain and GDP records; side-effect reporting; bank or escrow payment; patient-support content kept to education | That plan is the backbone of section 7. |
| **Nirog.AI** (2023 startup concept) | Pack-level QR authenticity check; ADR (side-effect) reporting; batch-linked recall alerts sent straight to affected patients; opt-in intake reminders; consented, patient-level usage data | These turn the NPA site from an order form into a trust platform (see 7.6). |
| **Webild-style animated sites** (Dec 2026) | Section-by-section scroll choreography, one strong hero per page, polished micro-interactions | Matches the motion language Alam likes, without copying any Webild template. |
| **Company-profile references** (Emerchem NB, Getwell, Aurobindo; May 2026) | Clear "by the numbers" band, vision and mission, pipeline, facilities | Content structure for About and Investors. |
| **Saved build plugins** (Astryx, Hallmark, Hairline, Unslop) | Design-system scaffolding and "anti-AI-slop" review passes | Already installed in his Claude Code on the Mac (see 13). |

### From award-winning life-science sites (Awwwards, checked 15 Dec 2026)

| Site | Score | Borrow the principle, not the look |
|---|---|---|
| **Bright Biotech** (Site of the Day, Jul 2025) | 7.23 (Dev 6.81) | A two-colour palette (#034739 deep green + #bbfd6a lime) carries the whole brand; complex science told as an interactive scrolling story; spinning 3D product icons. |
| **IntegratedBio** (Site of the Day) | 7.19 (Developer Award 7.34) | Restraint wins: two colours (#c9cbbe + #a7e26e), image-reveal scroll sections, an 8.2 performance score. Its weakest score was accessibility (5.8), so beat it there. |
| **Nova Pharmaceuticals** (Awwwards element "Homepage interaction, scroll", tagged pharmaceutical + WebGL) | n/a | A pharma homepage can carry a WebGL scroll interaction. |
| **Glyphic Biotechnologies** (Site of the Day) | not opened | Science-first storytelling for a technical buyer. |

Rule from the Awwwards skill: **borrow principles (type system, spacing rhythm, restraint, one signature idea), never another site's layout, artwork, logos or copy.**

---

## 3. Information architecture and page map

```
/                                Home: capsule-pot hero → two doors (Patient access | Partners & export)
/access                          Named Patient Access hub (what it is, who can request, how it works, FAQ)
/access/request                  Guided request flow (physician / pharmacist)        [account optional, OTP]
/access/track                    Track an order by reference + one-time code (no account needed)
/access/verify                   Verify a pack (QR scan or code entry)               [Nirog.AI]
/access/report-side-effect       Side-effect (ADR) report                            [Nirog.AI]
/access/country/[iso]            Country rules: documents needed, lead time, partner pharmacy
/partners                        Export & partnerships hub with the 3D market globe
/partners/markets/[iso]          Market page: registered products, status, partner sought
/partners/molecules              Molecule catalogue (INN, form, strengths, dossier format, status)
/partners/molecules/[inn]        Molecule detail: dossier, BE, stability, pack, request CDA
/partners/cdmo                   CDMO / CMO / contract manufacturing enquiry
/partners/in-licensing           Dossier in-licensing and out-licensing enquiry
/partners/portal                 Verified-partner area (dossier rooms, CDA status)   [login]
/quality                         Certificates (only verified ones), GMP roadmap, pharmacovigilance
/pipeline                        New and upcoming molecules (no promotional claims)
/products/[brand]                Product information pages (Axinix pattern; HCP gate where required)
/about  /news  /careers  /contact
/legal/privacy  /legal/terms  /legal/cookies  /accessibility
```

**Navigation rules**

- Two persistent primary actions in the header: **Request for a patient** and **Partner with us**.
- The capsule constellation at the end of the hero is a visual table of contents. Every capsule has a real link underneath (DOM, not canvas), so keyboard and screen-reader users get the same doors.
- Country selector and language selector live together ("Where are you and which language?"). Country drives the NPA rules shown.
- HCP gate: product pages that carry prescribing detail sit behind a simple "I am a healthcare professional" confirmation where local rules require it ⚠️.

---

## 4. Signature moment: the capsule pot

### 4.1 Storyboard (proven in the kit)

![Eight frames of the capsule-pot timeline rendered from the real page code](3d-pharma-kit/prototype/scroll-frames.png)

*Frames rendered by running the page's own `timeline.js` at eight scroll positions and drawing the result in Blender (`3d-pharma-kit/prototype/scroll-frames.png`).* ✅

### 4.2 Scroll timeline

The hero is a pinned section about 5 screens tall (`#hero { height: 520vh }` with a sticky stage). Scroll progress `p` runs from 0 at the top to 1 at the bottom of the hero.

| `p` range | Phase | Lid | Pot | Capsules | Copy panel (left) | Camera |
|---|---|---|---|---|---|---|
| 0.00 – 0.06 | **Rest** | Closed | Upright, label facing camera | Hidden inside | "Treatment that reaches the patient." + two doors | Still |
| 0.06 – 0.28 | **Unscrew** | Turns 1.5 times anticlockwise and rises 6 mm (thread pitch 4 mm × 1.5 turns), ease in-out | Still | Inside | Step 1: "A physician asks. We answer." | Optional 2° orbit |
| 0.28 – 0.40 | **Lift away** | Lifts 22 mm, tilts, swings left and stays floating | Still, neck visible | Inside | (same) | |
| 0.40 – 0.86 | **Pour** | Floating | Follows the **baked** pour: tips about 112° to screen-right | Follow the **baked** rigid-body pour and spill onto the surface | Step 2: "Quality you can trace, pack by pack." | Optional slight drop |
| 0.86 – 1.00 | **Settle** | Floating | Sets itself back upright, open | Ease from where they landed into neat staggered rows (the constellation) | For partners: "Molecules for every market we serve." | Still |
| after 1.00 | Unpin | | | Rows hand over to DOM cards (NPA, Export, Molecules, Quality, Verify, Contact) | | |

**Reverse:** scrolling up runs every row backwards: capsules fly back, the pot tips back, the lid swings in and screws shut. No extra code: see 4.3.

### 4.3 The five engineering rules that make it work

1. **Everything is a pure function of `p`.** `apply(p)` sets every transform from `p` alone and keeps no state between calls. That is the whole trick behind a perfect reverse. The kit's test proves it: it runs 0.55 → 1 → 0.2 → 0.55 and checks the transforms are byte-identical. ✅
2. **Bake the physics, then scrub it.** A live physics engine cannot run backwards, and it gives a different pour on every device. Instead, Blender's rigid-body solver simulates the pour once (24 capsules fall in, the pot tips, they pour out). The script samples every capsule's position and rotation for 150 frames into `capsule_pour.json` (69 KB gzipped). The page interpolates between frames (lerp for position, slerp for rotation). The result is a realistic, identical pour on every device that reverses perfectly. ✅
3. **Never animate a glTF node directly. Animate a pivot group.** Optimisers (gltf-transform `optimize` with meshopt) quantise meshes and move the node origin and scale (the kit's Pot node moved from 0 to 42.5 mm up and gained a 0.043 scale). Wrap each animated node in a `THREE.Group` placed where the animation needs its origin, and animate the group. For instanced capsules, multiply each instance matrix by the shell node's own matrix (`mesh.userData.offset`), because `InstancedMesh` ignores node transforms. ✅ (Both bugs were found and fixed while building the kit.)
4. **Native scroll, smoothed.** Use the browser's own scroll with Lenis for smoothing and GSAP ScrollTrigger for progress. Do **not** use drei `ScrollControls` for the production site: it builds its own scroll container, which fights page anchors, the keyboard, screen readers, deep links and SEO. It is fine for a quick R3F prototype. The render loop damps `current` towards `target` with `1 - exp(-7·dt)` so motion stays smooth at any frame rate.
5. **Render on demand.** Draw only when `p` changes, the window resizes or an idle animation is running. Pause when the canvas is off screen (IntersectionObserver) or the tab is hidden. Battery and fans stay calm.

### 4.4 Asset specification

| Asset | Spec (metres, real scale) | Triangles | File (meshopt) | Notes |
|---|---|---|---|---|
| **Pot** | 150 cc HDPE packer bottle: Ø 56 mm, 85 mm tall, 1.5 mm wall, shoulder, open neck Ø 39 mm with a 1.5-turn helical thread | ~8.6 k after bevel | 38 KB with lid ✅ | Material roles: `pot_hdpe` (white, roughness 0.55), `label_paper` band |
| **Lid** | Child-resistant style cap: Ø 45 mm, 17 mm tall, 60 knurl ribs, hollow | 1.2 k | (in the same file) | `lid_pp` (brand colour). Pivot: bottom centre on the neck axis |
| **Capsule** | Size 0 two-piece hard capsule: 21.7 mm closed length, cap OD 7.64 mm, body OD 7.34 mm, overlap band | 634 | 6 KB ✅ | Two material slots `capsule_cap` / `capsule_body`, clearcoat 1.0, roughness 0.22. Rendered as two `InstancedMesh` (2 draw calls for all 24) |
| **Label** | Run-time `CanvasTexture` on an open cylinder sleeve, 200° arc | — | 0 | Product name, strength, "Named-patient supply". One texture per product or market, no re-export. |
| **Pour data** | 150 frames × 24 capsules + pot, `[x,y,z,qx,qy,qz,qw]`, glTF +Y-up | — | 224 KB raw, 69 KB gzip ✅ | Settled frame 45 (all 24 inside the pot, seed 1) ✅ |
| **Poster** | Still render for no-WebGL, Save-Data and the LCP image | — | 668 KB PNG now → **convert to AVIF/WebP under 80 KB** | Shown first, canvas fades in over it |

Capsule size and pot size are standard industry dimensions, close enough for art direction. Use the product's real capsule size and colours on product pages ⚠️. A nice touch for Beacon: capsule shells come from the sister company Ereba Capsules, so the capsule colour system can match Ereba's real shell shades.

### 4.5 Responsive, motion-safe and fallback versions

| Condition | What happens |
|---|---|
| **Desktop, wide screen** | Pot sits right of centre, copy on the left, full pour. |
| **Phone (portrait)** | Pot centred higher, camera pulled back (z 0.52), copy as a bottom sheet. Pin length shortened to about 380vh. Pixel ratio capped at 2. Use the low tier below on older phones. |
| **Low-tier GPU** (detect-gpu tier 0–1) | No environment reflections, 12 capsules instead of 24, no antialias, 1.5 pixel-ratio cap. |
| **`prefers-reduced-motion`** | No pinning and no scrub. The scene is drawn once in its finished state (open pot + constellation) and the three copy panels flow as normal text. ✅ in prototype |
| **Save-Data, WebGL missing, or the model fails to load** | The poster image stays and the copy works as plain HTML. ✅ in prototype |
| **WebGL context lost** | Prevent default, stop the loop, show the poster. ✅ in prototype |

### 4.6 Accessibility of the hero

- The canvas is `aria-hidden`; all meaning lives in the DOM copy panels and the real links behind each capsule.
- A visible **Skip intro** link jumps past the pinned section (to build). The skip link to main content is the first focusable element. ✅ in prototype
- Never block wheel, touch or keyboard scrolling. No scroll-jacking: Lenis only smooths native scroll.
- Copy panels change by `p`, but each is also reachable by heading navigation.

### 4.7 Optional extras (phase 3 only, if budget allows)

- **Idle life:** after the pour, capsules bob gently (sine on y, under 1 mm) and tilt towards the pointer. Turn off under reduced motion.
- **Tamper seal:** an induction foil seal peels off between unscrew and pour, tying into "Verify a pack" (trust and authenticity).
- **Hover on a capsule:** it lifts, turns to show its two-tone shell and shows the section name. This is the only place to add a postprocessing glow, and only on high-tier GPUs.
- **Live physics toy:** a "shake" button on the finished state that drops 6 extra capsules with Rapier physics, for fun. Keep it separate from the scrubbed pour.

---

## 5. 3D and Blender asset pipeline

### 5.1 Pipeline at a glance

```
Blender 5.x (bpy script or MCP)  →  glTF/GLB export (+Y up, metres, transforms applied)
        │                                   │
        ├─ rigid-body pour → capsule_pour.json (baked, Y-up)
        │
        └─ preview render (poster)          gltf-transform optimize (meshopt; KTX2 if textures)
                                                    │
                                            three.js / R3F page (GLTFLoader + MeshoptDecoder)
                                                    │
                                    Node test (reversibility) + Blender frame render + browser QA
```

### 5.2 Steps

1. **Model by script, not by hand.** `3d-pharma-kit/blender/build_capsule_pot.py` builds the pot, lid and capsule with `bmesh` (data API, no fragile operators), real dimensions in metres, outward normals, merged vertices and a small bevel. Material names are roles, so the page can restyle them. ✅ Ran on Blender 5.2.3 LTS (pip `bpy`).
2. **Simulate and bake the pour** in the same script. Bullet is unstable with centimetre-sized objects, so the simulation runs on 10× scale proxies and the samples are scaled back down. The pot's collision proxy has thicker walls than the visual mesh so fast capsules do not tunnel through. The pour pivots on the leading side at half height, like a hand pouring. ✅
3. **Export** with `export_yup=True`, `export_apply=True`, Draco off (only turn it on if the page loads a Draco decoder). ✅
4. **Optimise** with gltf-transform: `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress false` (pot + lid 182 KB → 38 KB; capsule 14 KB → 6 KB). When textures arrive (a real label photo, an HDRI-baked lightmap), switch to `--texture-compress ktx2` and keep each texture at 1024 px or less (2048 only for one hero texture). ✅
5. **Test without a browser:** `npm test` runs the page's own timeline in Node and fails if the scene is not reversible or if any capsule starts outside the pot. ✅ Then `blender/render_timeline_frames.py` draws the eight-frame storyboard from the same numbers, so art direction can be reviewed without a GPU. ✅
6. **Test in real browsers:** Chrome, Safari (macOS and iOS), Firefox, a mid-range Android phone. See 11.
7. **Write the delivery note** next to the files: format, scale, up axis, pivots, triangle counts, texture sizes, file sizes, image sources and licences, date checked in a browser.

### 5.3 Art-direction upgrades in Blender (phase 2)

- **Look development:** studio HDRI from Poly Haven (CC0) for reflections; bake ambient occlusion into a small lightmap for the pot interior so the neck reads as hollow on low-tier devices.
- **Real label artwork:** UV-unwrap the label band to fill 0..1 and bake or paint the artwork, or keep the run-time sleeve for per-product labels.
- **Amber variant:** an amber PET pot with `MeshPhysicalMaterial` transmission for desktop high tier only; opaque amber fallback elsewhere.
- **Hero render:** an EEVEE or Cycles turntable for social media and the Open Graph image, from the same `.blend`.

### 5.4 Driving Blender with Claude

| Option | When to use it | Status |
|---|---|---|
| **Headless `bpy`** (`pip install bpy==5.2.3`, Python 3.13) | Repeatable builds in CI or a cloud session; what the kit uses | ✅ |
| **Blender Lab MCP server** (official, by Blender developers; Blender 5.1+; GPL-3.0) — https://www.blender.org/lab/mcp-server/ | Ask questions about a scene, run scripts, take viewport screenshots in your own Blender | ✅ exists. Blender Lab itself warns that it runs model-written code with no guards, so use it on a machine or VM without sensitive files ⚠️ |
| **MCP for Blender** (community, by ahujasid, 39k ★, GPL-3.0; renamed from "blender-mcp" on 16 Sep 2026) — https://github.com/ahujasid/mcp-for-blender | Same idea with extra integrations (for example asset libraries) | ✅ repo checked. Same safety advice ⚠️ |

---

## 6. Tech stack

Versions are the latest on npm on 15 Dec 2026. ✅ Pin them in `package.json`.

| Layer | Choice | Version | Why |
|---|---|---|---|
| Framework | **Next.js** (App Router, TypeScript, React Server Components) | `next 16.5.1`, `react 19.3.1` | SSR/SSG for SEO, route-level code splitting so the 3D code loads only where it is used, edge middleware for country routing |
| 3D | **three.js** | `0.187.0` | Core renderer; WebGL 2 by default, WebGPU optional later |
| 3D in React | **React Three Fiber** + **drei** | `@react-three/fiber 9.8.2`, `@react-three/drei 10.7.9` | Declarative scene, `useGLTF` with meshopt, `Html` labels, `PerformanceMonitor`, `AdaptiveDpr` |
| Scroll | **GSAP** + **ScrollTrigger** + `@gsap/react` (`useGSAP`) | `gsap 3.15.1`, `@gsap/react 2.1.2` | Pinning and progress; GSAP and all its plugins are free for everyone since Apr 2025 (Webflow) ✅ |
| Smooth scroll | **Lenis** | `1.3.30` | Smooths native scroll without hijacking it. Wire it to GSAP's ticker with `autoRaf: false` and `lagSmoothing(0)` (pattern from Lenis's own docs) ✅ |
| Physics (optional extras only) | **@react-three/rapier** | `2.2.0` | For the "shake" toy, never for the scrubbed pour. Note: `dimforge/rapier.js` is archived and moved into `dimforge/rapier` ✅ |
| Asset tools | **gltf-transform** CLI, **gltfjsx** | `4.5.1`, `6.5.3` | Optimise GLBs; generate typed JSX components from GLBs |
| UI motion | **Motion** (Framer Motion) | `motion 15.0.3` | Form steps, cards, page transitions |
| UI kit | **shadcn/ui** + **Radix Primitives** | — | Accessible dialogs, selects, tabs, toasts; restyled with the tokens in section 9 |
| Forms | **react-hook-form** + **zod** | — | Multi-step NPA form with the same schema on client and server |
| Uploads | **Uppy** + **tus** resumable uploads | — | Prescriptions and permits on poor connections; virus scan with **ClamAV** before a human opens a file |
| Data, auth, files | **Supabase** (Postgres, Auth with OTP, Storage, Row Level Security) | — | Orders, statuses, audit log, encrypted document storage. Pick a hosting region with Legal ⚠️ |
| Content | **Payload CMS** (runs inside Next.js, MIT, no usage limits) or **Sanity** (free tier with limits) | — | Molecule catalogue, country rules, markets, news, translations |
| Globe | **react-globe.gl** (rich arcs and labels) or **cobe** (5 KB, minimal) | — | Export market globe (section 8) |
| i18n | **next-intl** | — | Locale routing and translated content |
| E-signature (CDA/NDA) | **Documenso** or **DocuSeal** (open source, self-host) | — | Partner CDAs; AGPL licence is fine for self-hosting, check before modifying ⚠️ |
| Analytics | **Umami** (privacy-first, self-host) | — | No cookie banner needed for basic analytics in many regions ⚠️ |
| Errors | **Sentry** (free tier or self-hosted) | — | Front-end and API errors, with health data scrubbed |
| Testing | **Playwright**, **axe-core**, **Lighthouse CI**, **web-vitals** | — | End-to-end, accessibility, performance budgets in CI |
| Hosting | **Netlify Free** or **Cloudflare Pages** (both allow commercial use; he has a Netlify connector) | — | Edge caching, preview deploys per branch. Vercel's free Hobby plan is for non-commercial use only, so Vercel means paying for Pro ⚠️ |

**Why React Three Fiber and not the plain-module prototype?** The kit's `prototype/index.html` uses plain ES modules so it runs with no build step, which is ideal for proving the moment. The production site should use R3F so the 3D scene shares state, routing and code splitting with the rest of the app. `timeline.js` moves across unchanged: call `apply(p)` inside `useFrame`.

**Spline?** Spline is quick for mock-ups (`@splinetool/react-spline` exists), but its free plan watermarks web exports. It is not right for this hero: the scrubbed baked pour, pivots and file-size control need the code path above.

**Free to use (checked 15 Dec 2026).** Every library, font and asset source above is free for a commercial site. The catches: Vercel's free plan is non-commercial (host on Netlify or Cloudflare instead), Spline and Rive free exports carry a watermark or splash screen, Theatre Studio and the e-signature tools are AGPL (fine self-hosted and unchanged), and Supabase's free plan pauses idle projects, so the live NPA system needs its paid plan. The full table is section 20 of the `pharma-3d-website` skill.

---

## 7. Named Patient Access (NPA) order flow

### 7.1 Principles

- **Physician-led.** A licensed physician (or hospital pharmacist) requests for a named patient. Patients and caregivers can learn how it works, track an existing order and report side effects, but the request itself comes from the treating clinician. ⚠️ Confirm per country.
- **Documents first, money second.** Nothing is invoiced until the prescription, physician licence and any import permit pass review.
- **No promotion.** Product information is factual and approved; no efficacy claims or price comparisons aimed at the public.
- **Human in the loop.** Every request is reviewed by IMD/Regulatory before a quote goes out. The site speeds people up; it never auto-approves supply.

### 7.2 Steps

| # | Step | What the user does | What the system does | Interface idea |
|---|---|---|---|---|
| 1 | **Country and role** | Picks the patient's country and their role (physician, pharmacist, patient, caregiver) | Loads the country rule card; routes patients to information and tracking | Small 3D globe spin to the country; rule card slides in |
| 2 | **Product** | Searches by INN or brand, picks strength and quantity (for example 3 months' supply) | Shows availability, typical lead time, storage (cold chain?), shelf life | Capsule or vial rotates in a small viewer (reuses the capsule asset) |
| 3 | **Physician** | Name, hospital, licence number, licensing body, work email | Email OTP; licence format check; flags for manual verification | |
| 4 | **Patient** | Initials or ID per local rule, age band, diagnosis (free text or ICD-10), consent | Minimum data only; consent captured with timestamp and version | ⚠️ Data-minimisation rules per country |
| 5 | **Documents** | Uploads prescription, import permit or authorisation, ID if required | Resumable upload, virus scan, file-type and size check, encryption at rest | Checklist that ticks as each document passes |
| 6 | **Review** | Waits; can message the coordinator | IMD/Regulatory reviews in an internal dashboard; can request a fix | Status timeline |
| 7 | **Quote** | Receives a proforma invoice (PDF) and accepts it | Price, Incoterm, shipping, lead time, validity | |
| 8 | **Payment** | Pays by bank transfer (or escrow where used) and uploads proof | Reconciliation by finance; no card data stored on the site | ⚠️ Payment route with Finance |
| 9 | **Dispatch** | — | Batch, expiry and courier waybill recorded; cold-chain logger ID if needed | |
| 10 | **Track** | Tracks with order reference + one-time code (no account needed) | Courier status (DHL/FedEx/Aramex APIs), customs milestones | **3D route arc on the globe from the factory to the destination city**, with milestones |
| 11 | **Receive and follow up** | Confirms receipt; can scan the pack QR; can report a side effect | Delivery confirmation; PV follow-up questionnaire at set times | |

### 7.3 Statuses

`draft → submitted → in_review → action_needed → approved → quoted → paid → in_production_or_allocated → dispatched → in_customs → delivered → closed`, plus `cancelled` and `rejected` with a reason. Every change is written to an append-only audit log (who, when, what, why).

### 7.4 Country rules matrix (content-managed)

A CMS collection, one entry per country, owned by Regulatory Affairs:

| Field | Example values |
|---|---|
| Pathway name | "Named patient" (EU states, varies), "Section 29" (New Zealand), "SAS Category A/B" (Australia), "Unlicensed medicine import" (UK) ⚠️ verify each |
| Who may request | Physician / hospital pharmacy / importer |
| Required documents | Prescription, import permit, physician licence, patient consent, end-user declaration |
| Local partner | Licensed pharmacy or wholesaler (name shown only if agreed) |
| Typical lead time | Days |
| Storage and shipping | Ambient / 2–8 °C; courier |
| Last reviewed | Date + reviewer (shown on the page) |

Countries without an entry show "Contact us before requesting" instead of a form.

### 7.5 Security and privacy

- Health data is special-category data in many jurisdictions (for example GDPR Article 9). Apply data minimisation, explicit consent, encryption in transit and at rest, Row Level Security in Postgres, short retention, and a documented legal basis per country ⚠️ Legal to confirm (GDPR, UK GDPR, Bangladesh data-protection law in force at launch, and each destination country).
- Role-based internal access; two-factor login for staff; audit log; quarterly access review.
- Signed, expiring URLs for documents; files never public.
- No health data in analytics, URLs, error logs or e-mails (send "your order has an update" with a link, not the content).

### 7.6 Trust features from Nirog.AI

| Feature | What it does | Phase |
|---|---|---|
| **Verify a pack** | Scan the pack's QR code (camera via `html5-qrcode`) or type the code; see product, batch, expiry and recall status; a fake or unknown code gives a clear warning and a report link | 2 |
| **Report a side effect** | Short ADR form (patient or HCP), routed to the PV team with the right deadlines; links to the national PV centre | 1 (required) |
| **Recall alerts** | If QC/QA flags a batch, everyone whose delivered order contains that batch gets an alert | 2 |
| **Intake reminders** | Opt-in reminders by e-mail or WhatsApp template for patients | 3 ⚠️ consent |
| **Consented usage insight** | Aggregated, anonymised named-patient demand by country and molecule for market planning | 3 ⚠️ Legal |

---

## 8. B2B export flow

### 8.1 3D market globe (`/partners`)

- **Visual:** a calm globe in brand tones; arcs from the factory to each market; colour by status. Use `react-globe.gl` for arcs, labels and points, or `cobe` for a 5 KB minimal globe.
- **Statuses (legend):** Registered · Under registration · Named-patient supply only · Partner sought. ⚠️ Status data comes from RA, never from marketing.
- **Interaction:** hover shows the country name and count of registered products; click opens the market panel; region filter chips (South & Southeast Asia, Oceania, Central Asia, Middle East, Africa, Latin America, Europe).
- **Accessibility:** the same data as a sortable table directly under the globe. The globe never holds information the table lacks.

### 8.2 Market page (`/partners/markets/[iso]`)

Registered products (with registration numbers where public), products under registration, NPA availability, what kind of partner is sought (distributor, MAH, tender partner), regulatory notes (dossier format such as CTD or ACTD, BE requirements, GMP inspection expectations) and one enquiry button.

### 8.3 Molecule catalogue (`/partners/molecules`)

| Field | Public | Verified partner only |
|---|---|---|
| INN, brand, ATC class, therapeutic area | ✅ | |
| Dosage form, strengths, pack sizes | ✅ | |
| Dossier format available (CTD / eCTD / ACTD), modules ready | Summary | Full detail |
| Bioequivalence status and reference product | | ✅ |
| Stability (ICH zone, shelf life) | Zone + shelf life | Data summary |
| Markets registered | ✅ | |
| API source / DMF / CEP status | | ✅ ⚠️ confidential |
| Request CDA → dossier room | Button | Room access after signed CDA |

Filters: therapeutic area, form, dossier format, region, status. Each molecule card can show a small 3D pack or capsule (reusing the capsule shader with the product's colours).

### 8.4 Enquiry forms

- **CDMO / CMO:** molecule or dosage form, volumes, target markets, required certifications, timeline, NDA needed.
- **In-licensing / out-licensing:** dossier needed or offered, markets, regulatory status, commercial model.
- **Distributor / MAH:** company, licences, territories, therapeutic focus, current portfolio.

All forms: company e-mail verification, CRM handoff (HubSpot, Apollo or the CRM IMD uses), auto-reply with the next step and who owns it.

### 8.5 Quality and certifications (`/quality`)

Show **only certificates Regulatory confirms are current**: issuer, scope, site, issue and expiry dates, and a "view certificate" link. A separate, clearly labelled **roadmap** lists certifications in progress (for example a PIC/S gap programme). ⚠️ Alam's own notes say to describe manufacturing as DGDA-approved until higher certifications are confirmed, while another recent document described an EU GMP site. Regulatory must settle this before any claim appears on the site.

### 8.6 Pipeline and new molecules (`/pipeline`)

Upcoming molecules with therapeutic area, form and an indicative launch window per region. Add "available where patent and regulatory status permit" to every entry. No efficacy claims. ⚠️ Legal and IP check before each publication.

---

## 9. Design system

### 9.1 Art direction

**Register: clinical calm with kinetic precision.** Quiet, paper-like surfaces; one confident accent; motion that is exact rather than bouncy. The capsule is the only playful object on the page.

### 9.2 Colour tokens

| Role | Token | Value | Use |
|---|---|---|---|
| Background | `--bg` | `#F3F5F4` (tinted paper) | Page |
| Surface | `--surface` | `#FFFFFF` | Cards, forms |
| Ink | `--ink` | `#0C1D2E` (deep navy) | Text, lid |
| Muted | `--muted` | `#5B6B78` | Secondary text |
| Line | `--line` | `#D9E0E4` | Borders |
| Accent | `--accent` | `#0A5C9E` (clinical blue; swap for the client's brand blue) | Links, capsule cap, focus |
| Signal | `--signal` | `#E4572E` | Warnings, recall, ADR |
| Success | `--ok` | `#2E7D5B` | Verified pack, delivered |

Commitment level: **restrained** (tinted neutrals + one accent under 10% of the page). No pure `#000` or `#FFF` for text on background. All text pairs meet WCAG 2.2 AA (4.5:1 body, 3:1 large text).

### 9.3 Typography

| Role | Family | Notes |
|---|---|---|
| Display | **Instrument Serif** (OFL, Google Fonts) | Large headlines only; tight tracking (−0.02 to −0.03 em), line height 0.95–1.05, `text-wrap: balance` |
| Text and UI | **Geist** (OFL, by Vercel) | Body 17–18 px, line height 1.55–1.65, measure 60–75 characters |
| Data | **Geist Mono** | Lot numbers, strengths, dates, statuses |
| Scripts | **Noto Sans** families (Bengali, Lao, Simplified Chinese, Arabic) | Fallbacks per locale |

Alternative already proven on Axinix: Source Serif 4 + IBM Plex Sans + IBM Plex Mono. Pick one pairing for the whole company.

Scale ratio 1.25, fluid with `clamp()`; body never under 16 px on phones.

### 9.4 Space, radius, elevation

4 px base: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Radii: 6 px (inputs), 12 px (cards), 999 px (chips). Two shadows only (resting, raised).

### 9.5 Motion tokens

```css
--dur-fast: .18s;   /* state changes */
--dur-base: .40s;   /* reveals */
--dur-slow: .90s;   /* hero */
--dur-scene: 1.4s;  /* scene transitions */
--ease-out:   cubic-bezier(.22,1,.36,1);   /* entrances */
--ease-inout: cubic-bezier(.65,.05,.36,1); /* moves */
```

One easing family; entrances decelerate, exits accelerate; linear only for scroll-scrubbed values; stagger 0.04–0.09 s; animate only `transform` and `opacity`; one reveal style for the whole site (small rise + fade, once).

### 9.6 3D material tokens

| Material | three.js | Values |
|---|---|---|
| HDPE pot | `MeshStandardMaterial` | color `#EEF0F2`, roughness 0.55, metalness 0 |
| Lid | `MeshStandardMaterial` | color = `--ink` or brand, roughness 0.45 |
| Capsule shell | `MeshPhysicalMaterial` | roughness 0.22, clearcoat 1, clearcoatRoughness 0.1; cap = `--accent`, body = white or a product colour |
| Lighting | `RoomEnvironment` via PMREM + one key `DirectionalLight` | Tone mapping `AgXToneMapping`, exposure 1.0 |
| Contact shadow | Radial-gradient plane (cheap), or drei `ContactShadows` on high tier | |

### 9.7 Components to build

Header with two primary actions; country + language picker; capsule constellation nav; stepper (NPA flow); document checklist with upload states; status timeline; order tracker with globe arc; market globe + accessible table; molecule card and filter bar; certificate card; ADR form; pack-verify scanner; cookie and consent banner; 404 and error pages; footer with legal links and the PV contact.

### 9.8 Voice

Plain, factual, warm. "A physician asks. We answer." Never "miracle", "best", "cure" or price comparisons. Every product claim needs a reference and MLR approval.

---

## 10. Compliance and trust

⚠️ Everything in this section needs sign-off by Regulatory Affairs, Medical, Legal and PV (an MLR review) before launch.

| Area | Rule for the site |
|---|---|
| **Prescription-medicine promotion** | No advertising of prescription medicines to the public (for example EU Directive 2001/83/EC, Article 88, and equivalent national rules). Product detail for HCPs sits behind an HCP confirmation where required. NPA pages describe the service, not the benefits of a medicine. |
| **Claims** | Only claims in the approved prescribing information, each referenced. No comparative or superiority claims. Run every page through the `marketing-life-sciences` MLR review skill, then human MLR. |
| **NPA disclaimers** | "Supply is subject to the laws of the patient's country, a valid prescription and, where required, an import authorisation. This medicine may not be registered in your country." |
| **Pharmacovigilance** | ADR reporting reachable from every page footer; PV inbox monitored; reports logged within regulatory timelines. |
| **Privacy and consent** | Consent banner that blocks non-essential cookies until accepted; privacy notice per region; data-processing agreements with Supabase, the courier and analytics; data-subject request process. |
| **Certificates and status** | Show only current, verified certificates. Roadmap items labelled "in progress". Market status from RA data only. |
| **Confidentiality** | No partner names, API sources, prices or unreleased plans on public pages without written approval. Dossier rooms only after a signed CDA. |
| **Accessibility** | WCAG 2.2 AA is also a legal requirement in several markets (for example the European Accessibility Act). |
| **Records** | Keep an approval log per page: version, approver, date, expiry for review. |

---

## 11. Performance, accessibility and QA budgets

### 11.1 Budgets

| Metric | Budget |
|---|---|
| LCP (mobile, 4G throttled) | under 2.0 s (poster image is the LCP element) |
| CLS | under 0.05 |
| INP | under 150 ms |
| First-view JavaScript (home) | under 250 KB gzip, 3D code loaded after the poster paints |
| All 3D assets on the home page | under 600 KB (currently 45 KB of meshes + 69 KB of pour data ✅) |
| Draw calls in the hero | under 30 (currently pot 2 + lid 1 + capsules 2 + sleeve 1 + shadow 1) |
| Frame rate | 60 fps on a mid-range Android phone through the whole pour; never under 30 |
| GPU memory | back to baseline after leaving the home page (dispose geometries, materials, textures, render targets) |

### 11.2 Device tiers

Use `detect-gpu` (pmndrs) at start, then drei `PerformanceMonitor` to step down at run time:

| Tier | Pixel ratio cap | Capsules | Environment map | Antialias | Extras |
|---|---|---|---|---|---|
| 3 (high) | 2 | 24 | yes | yes | hover glow, ContactShadows |
| 2 | 2 | 24 | yes | yes | — |
| 1 | 1.5 | 12 | no | no | — |
| 0 / no WebGL | — | — | — | — | poster image |

### 11.3 Accessibility checklist

Keyboard path through every flow with a visible focus ring; skip links; labels and error messages tied to inputs; status updates announced (`aria-live`); colour never the only signal; target size 24 px minimum (44 px on touch); reduced motion honoured everywhere; 320 px width with no sideways scroll; zoom to 200% without loss; captions for any video; plain-language summaries on NPA pages.

### 11.4 QA plan

1. `npm test` (timeline reversibility, capsules start inside the pot). ✅ exists
2. Playwright: open `/?p=0`, `?p=0.34`, `?p=0.62`, `?p=1` (the harness freezes the scene), screenshot, compare with approved images; scroll down and back up and compare again.
3. axe-core on every route; Lighthouse CI with the budgets above; fail the build on regressions.
4. Real-device pass: iPhone (Safari), mid-range Android (Chrome), Windows laptop with integrated graphics, Mac.
5. Five-minute pre-flight before each release (from the Awwwards skill): console clean, no 404s, throttled phone load, tab through, reduced motion, 320 px, inner pages consistent, no placeholder text, signature moment works on touch, 60 s at 60 fps on the heaviest scene.

---

## 12. SEO, AI search and languages

- **Rendering:** server-render all copy; the canvas carries no text that search engines need.
- **Structured data (schema.org):** `Organization`, `MedicalOrganization` where it fits, `Drug` (INN, dosage form, strength, `prescriptionStatus`), `FAQPage` on NPA pages, `BreadcrumbList`. ⚠️ Keep structured data consistent with approved copy.
- **AI search (AEO/GEO):** clear question-and-answer blocks on NPA pages ("Can a doctor in New Zealand request this medicine for a named patient?"), consistent entity names, an `llms.txt` file listing the key pages. Use the `seo-aeo-geo-ultimate` skills.
- **Languages (phase 1):** English, Simplified Chinese, Lao. **Phase 2:** Spanish and Portuguese (Latin America), French (West Africa), Arabic (right-to-left), Bengali. `hreflang` for every locale; translated slugs; country ≠ language.
- **Open Graph:** a rendered still of the open pot with the capsule constellation, one per locale.

---

## 13. Recommended skills, MCP servers, Blender tools and repos

### 13.1 Claude skills (already in Alam's account)

| Skill | Use it for |
|---|---|
| `anthropic-skills:awwwards-standard-sites` | The workflow and scoring: concept, tokens, one signature moment, hardening, self-score |
| `anthropic-skills:threejs-web-motion` | Render loop, damping, instancing, disposal, context loss, reduced motion, browser checks |
| `anthropic-skills:blender-bpy-scripting` | Writing and debugging the Blender build script (data API, Blender 5 changes) |
| `anthropic-skills:blender-web-gltf-export` | Export gate, materials that survive glTF, size budgets, delivery note |
| `frontend-design:frontend-design` | Distinctive, production-grade UI for the non-3D pages |
| `anthropic-skills:design-polish-pass`, `anthropic-skills:hierarchy-rhythm-review` | Craft pass before each milestone |
| `anthropic-skills:ai-slop-check` + **Unslop** + **Hallmark** | Remove template smell and AI-looking UI |
| `marketing-life-sciences:regulatory-compliance`, `marketing-life-sciences:_mlr-review` | Claims, fair balance, promotional rules |
| `design:accessibility-review` | WCAG audit of each flow |
| `seo-aeo-geo-ultimate:seo-technical`, `:seo-schema`, `:seo-hreflang`, `:seo-geo` | Technical SEO, structured data, languages, AI search |
| `product-tracking-skills:product-tracking-design-tracking-plan` | Funnel events for the NPA flow (without health data) |
| `humanizer:humanizer` / `anthropic-skills:humanize-writing` | Copy that reads like a person wrote it |
| **New:** `pharma-3d-website` (drafted with this brief) | The whole recipe in one skill: see `skills/pharma-3d-website/SKILL.md` |

### 13.2 MCP servers and connectors

| Server | Use |
|---|---|
| **Context7** | Current docs for three.js, drei, GSAP, Lenis, gltf-transform before writing code |
| **Blender Lab MCP** or **MCP for Blender** | Interactive modelling and look-dev in his own Blender (see 5.4 for safety) |
| **Figma** connector | Design tokens, component specs and hand-off |
| **Playwright** (plugin) | Browser tests and screenshots |
| **Netlify** connector | Preview and production deploys |
| **Supabase** connector | Schema, Row Level Security, storage buckets |
| **Firecrawl** | Competitor and inspiration research |
| **Three.js 3D Viewer** connector | Quick look at a GLB inside the chat |

### 13.3 Blender tools

| Tool | Why |
|---|---|
| Built-in **glTF 2.0 exporter** (KhronosGroup/glTF-Blender-IO) | The export path; keep it updated with Blender |
| Built-in **Rigid Body** simulation | The baked pour |
| **Bevel** and **Weighted Normal** modifiers | Soft, believable edges without dense geometry |
| **Cycles baking** | Ambient occlusion and lightmaps for low-tier devices |
| **Poly Haven** HDRIs and **ambientCG** textures (both CC0) | Lighting and materials with clean licences |
| `gltf-transform` CLI (outside Blender) | Meshopt and KTX2 compression, inspection |

### 13.4 GitHub repos (all checked 15 Dec 2026: stars, last push, licence) ✅

**3D and motion**

| Repo | ★ | Last push | Licence | Role |
|---|---|---|---|---|
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 121k | Dec 2026 | MIT | Renderer |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 34k | Dec 2026 | MIT | React renderer for three.js |
| [pmndrs/drei](https://github.com/pmndrs/drei) | 10k | Dec 2026 | MIT | Helpers (useGLTF, Html, PerformanceMonitor, ContactShadows) |
| [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) | 2.3k | Oct 2026 | MIT | Physics for optional extras |
| [dimforge/rapier](https://github.com/dimforge/rapier) | 6.3k | Nov 2026 | Apache-2.0 | Physics engine (its old JS repo is archived) |
| [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) / [react-postprocessing](https://github.com/pmndrs/react-postprocessing) | 3.1k / 2k | Dec / Oct 2026 | Zlib / MIT | Hover glow on high tier only |
| [pmndrs/detect-gpu](https://github.com/pmndrs/detect-gpu) | 1.2k | Dec 2026 | MIT | Device tiers |
| [pmndrs/react-three-a11y](https://github.com/pmndrs/react-three-a11y) | 0.6k | Aug 2026 | — | Focusable 3D objects if capsules become interactive |
| [greensock/GSAP](https://github.com/greensock/GSAP) | 32k | Nov 2026 | GSAP standard licence (free) | ScrollTrigger, SplitText |
| [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | 18k | Dec 2026 | MIT | Smooth scroll (ships its own Claude skill in `skills/lenis/`) |
| [motiondivision/motion](https://github.com/motiondivision/motion) | 37k | Dec 2026 | MIT | UI motion |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | 13k | **Aug 2024** | Apache-2.0 | Visual timeline editor. Not maintained since 2024, so optional only. Its Studio package is AGPL-3.0: never ship it publicly |
| [splinetool/react-spline](https://github.com/splinetool/react-spline) | 1.4k | Nov 2026 | MIT | Mock-ups only |
| [google/model-viewer](https://github.com/google/model-viewer) | 8.4k | Dec 2026 | Apache-2.0 | Simple product viewers and AR on product pages |
| [vasturiano/react-globe.gl](https://github.com/vasturiano/react-globe.gl) / [globe.gl](https://github.com/vasturiano/globe.gl) | 1.5k / 3.3k | May / Aug 2026 | MIT | Export globe |
| [shuding/cobe](https://github.com/shuding/cobe) | 6.1k | Dec 2026 | MIT | 5 KB alternative globe |

**3D asset pipeline**

| Repo | ★ | Last push | Licence | Role |
|---|---|---|---|---|
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | 2.2k | Dec 2026 | MIT | Optimise and inspect GLBs |
| [pmndrs/gltfjsx](https://github.com/pmndrs/gltfjsx) | 5.9k | Nov 2024 | MIT | GLB → typed JSX |
| [zeux/meshoptimizer](https://github.com/zeux/meshoptimizer) | 9.5k | Dec 2026 | MIT | Mesh compression |
| [KhronosGroup/KTX-Software](https://github.com/KhronosGroup/KTX-Software) | 1.4k | Dec 2026 | Apache-2.0 etc. | KTX2 textures |
| [KhronosGroup/glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO) | 1.7k | Dec 2026 | Apache-2.0 | Blender exporter |
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | 39k | Dec 2026 | GPL-3.0 | Blender MCP (community) |

**Skills for Claude Code (third-party, read before running: they run with full agent permissions)**

| Repo | ★ | Licence | Role |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 208k | — | Official skill examples (frontend-design, skill-creator) |
| [iart-ai/webgl-animation-skills](https://github.com/iart-ai/webgl-animation-skills) | 89 | MIT | Source of the three.js motion skill |
| [SandroHub013/awwwards-skill](https://github.com/SandroHub013/awwwards-skill) | 70 | — | Source of the Awwwards skill (19 reference files) |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 8k | MIT | 94 Blender skills; export pipeline |
| [MartinRapcan/blender-claude-skill](https://github.com/MartinRapcan/blender-claude-skill) | 4 | MIT | Headless Blender scripting skill |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 70k | MIT | Anti-AI-slop design skill (installed on his Mac) |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 30k | CC-BY-4.0 | Turns AI-looking UI into deliberate design (installed) |
| [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline) | 5k | MIT | Isometric line figures that react to the pointer: good for NPA step illustrations (installed) |
| [meta/astryx](https://github.com/meta/astryx) | 36k | MIT | Customisable design system (installed as a CLI) |
| [21st-dev/magic-mcp](https://github.com/21st-dev/magic-mcp) | 7k | ISC | Component generation. Paid beyond 2 free installs a day, so Alam uninstalled it on 7 Dec; leave it out |

**App, data and quality**

| Repo | ★ | Licence | Role |
|---|---|---|---|
| [vercel/next.js](https://github.com/vercel/next.js) | 144k | MIT | Framework |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) / [radix-ui/primitives](https://github.com/radix-ui/primitives) | 131k / 20k | MIT | Accessible UI |
| [react-hook-form/react-hook-form](https://github.com/react-hook-form/react-hook-form) / [colinhacks/zod](https://github.com/colinhacks/zod) | 45k / 45k | MIT | Forms and validation |
| [transloadit/uppy](https://github.com/transloadit/uppy) / [tus/tus-js-client](https://github.com/tus/tus-js-client) | 31k / 2.6k | MIT | Resumable uploads |
| [Cisco-Talos/clamav](https://github.com/Cisco-Talos/clamav) | 7.9k | GPL-2.0 | Virus scan of uploads (run as a separate service) |
| [supabase/supabase](https://github.com/supabase/supabase) | 116k | Apache-2.0 | Database, auth, storage |
| [payloadcms/payload](https://github.com/payloadcms/payload) / [sanity-io/sanity](https://github.com/sanity-io/sanity) | 46k / 6.4k | MIT | CMS |
| [amannn/next-intl](https://github.com/amannn/next-intl) | 4.4k | MIT | Translations |
| [mebjas/html5-qrcode](https://github.com/mebjas/html5-qrcode) | 6.3k | Apache-2.0 | Pack QR scanning |
| [documenso/documenso](https://github.com/documenso/documenso) / [docusealco/docuseal](https://github.com/docusealco/docuseal) | 16k / 19k | AGPL-3.0 | CDA e-signature (self-host) |
| [umami-software/umami](https://github.com/umami-software/umami) | 41k | MIT | Privacy-first analytics |
| [getsentry/sentry-javascript](https://github.com/getsentry/sentry-javascript) | 8.8k | — | Error tracking |
| [microsoft/playwright](https://github.com/microsoft/playwright) / [dequelabs/axe-core](https://github.com/dequelabs/axe-core) / [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) / [GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals) | 103k / 8k / 7.2k / 8.7k | Apache-2.0 / MPL-2.0 | Testing and budgets |

Dropped after checking: `pmndrs/maath` (could not confirm it in the search index today; drei covers what we need), `dimforge/rapier.js` (archived, moved).

---

## 14. Phased build plan

Durations assume one senior front-end developer with Claude Code, one designer part-time and IMD/RA reviewers. They are estimates, not commitments.

| Phase | Scope | Deliverables | Exit criteria |
|---|---|---|---|
| **0. Decide (1 week)** | Answers to section 15; brand tokens; country list; content owners | Signed-off sitemap, tokens, MLR process | Alam and RA approve |
| **1. Signature + skeleton (2–3 weeks)** | Next.js app, design tokens, header and footer, home with the capsule pot (port `timeline.js` to R3F), poster and fallbacks, NPA hub, Partners hub with a static globe, ADR form | Preview deploy | Hero at 60 fps on a mid-range phone; reduced-motion version; Lighthouse ≥ 90 on mobile; axe clean |
| **2. NPA flow (3–4 weeks)** | Request flow, document upload + scan, internal review dashboard, quote PDF, statuses, tracking page with globe arc, e-mail notifications, country rules CMS | Working flow on staging with test data | End-to-end Playwright test; privacy review; RA walkthrough |
| **3. B2B (3 weeks)** | Market pages, molecule catalogue, CDA e-sign + dossier room, CDMO/licensing forms, CRM handoff, quality page | Staging | Data owners sign off every status; confidentiality check |
| **4. Trust + languages (2–3 weeks)** | Verify-a-pack, recall alerts, Chinese and Lao, SEO/schema, analytics, legal pages | Release candidate | Full MLR approval; pen test of upload and auth; legal sign-off |
| **5. Launch + iterate** | Production deploy, monitoring, Awwwards submission if wanted | Live site | Budgets hold in real-user data for 2 weeks |

---

## 15. Decisions needed from Alam

1. **Which company and brand?** Beacon's corporate site, a separate GPSP/NPA brand, or a site for a different client? (This brief uses `{{COMPANY}}`.)
2. **Which certifications can the site claim today?** (See 8.5: DGDA-approved only, or EU GMP for a named site.)
3. **Which countries open first for NPA**, and who in RA owns each country rule card?
4. **Payment route:** bank transfer only, or also an escrow or payment partner?
5. **Who reviews requests** (IMD, RA, both) and what is the target time to quote?
6. **Hosting and data region** for health data (Legal and IT).
7. **Capsule and pot look:** white HDPE + brand-blue lid (as built), or amber glass for a premium feel? Which capsule colours (Ereba shell shades)?
8. **Phase-1 languages:** English, Chinese, Lao as proposed?

---

## 16. Ready-to-paste prompt for Claude Code

```text
You are building a production pharma website from the brief at website/3d-pharma-website-brief.md
and the starter kit at website/3d-pharma-kit/. Read both fully before writing code.

Load these skills first: anthropic-skills:awwwards-standard-sites, anthropic-skills:threejs-web-motion,
anthropic-skills:blender-web-gltf-export, frontend-design:frontend-design, pharma-3d-website (if installed).
Use Context7 for every library API (three 0.187, @react-three/fiber 9.8, @react-three/drei 10.7, gsap 3.15,
lenis 1.3, next 16.5) before you write code that uses it.

Goal for this session: Phase 1 only (brief section 14).
1. Scaffold Next.js 16 (App Router, TypeScript, ESLint) with the design tokens in brief section 9 as CSS
   variables, fonts Instrument Serif + Geist + Geist Mono, and the routes in section 3 as stubs.
2. Build the home hero: port 3d-pharma-kit/prototype/timeline.js unchanged into an R3F scene
   (call apply(p) in useFrame). Keep the rules in brief 4.3: pure function of p, baked pour data,
   pivot groups around glTF nodes, instance matrix x shell node matrix, native scroll with Lenis + GSAP
   ScrollTrigger (autoRaf false, lagSmoothing 0), render on demand, damping 1 - exp(-7*dt).
   Load public/models/*.meshopt.glb with the meshopt decoder and public/models/capsule_pour.json.
3. Add the fallbacks in 4.5 (reduced motion, Save-Data, no WebGL, context lost), the skip links and the
   DOM links behind each capsule (4.6), and device tiers with detect-gpu + PerformanceMonitor (11.2).
4. Convert public/models/preview.png to AVIF and WebP under 80 KB and use it as the LCP poster.
5. Keep the ?p= test harness. Add Playwright tests that screenshot p = 0, 0.34, 0.62, 1 and check that
   scrolling down then back up returns to the p = 0 image. Run `npm test` from the kit as well.
6. Run axe-core and Lighthouse (mobile). Report scores against the budgets in 11.1, with the three
   highest-impact fixes.
Constraints: no medical claims or efficacy copy (placeholders only); no partner names; no certificates
other than placeholders; do not install packages beyond those named in brief section 6 without asking.
Stop and report when Phase 1 exit criteria are met or blocked.
```

---

## 17. Appendix: starter kit and verification log

### Starter kit (`website/3d-pharma-kit/`)

| File | What it is | Checked |
|---|---|---|
| `blender/build_capsule_pot.py` | Builds pot, lid and capsule; bakes the 24-capsule pour; exports GLBs; optional `--render` poster | ✅ ran on Blender 5.2.3 LTS (`bpy` module), 20 s |
| `blender/render_timeline_frames.py` | Draws the page's timeline as stills in Blender for art-direction review | ✅ |
| `public/models/pot_lid.glb`, `capsule.glb` | Raw exports (182 KB, 14 KB) | ✅ |
| `public/models/*.meshopt.glb` | Optimised for the web (38 KB, 6 KB) | ✅ loaded with three 0.187 GLTFLoader + MeshoptDecoder in Node |
| `public/models/capsule_pour.json` | Baked pour, glTF +Y-up | ✅ all 24 capsules inside the pot at frame 45 |
| `public/models/preview.png` | Poster render (convert before use) | ✅ |
| `prototype/index.html` | No-build page: three + GSAP ScrollTrigger + Lenis from a CDN import map, label sleeve, fallbacks, `?p=` harness | ⚠️ syntax-checked and its timeline tested in Node, but **not yet opened in a real browser** (no browser was available in this session; jsDelivr was also blocked here). Open it on a Mac with `cd 3d-pharma-kit && python3 -m http.server 8080` → http://localhost:8080/prototype/ |
| `prototype/timeline.js` | The hero as a pure function of `p` | ✅ reversible, tested |
| `prototype/test-timeline.mjs` | `npm test`: reversibility + capsules-inside check | ✅ passes on a clean install |
| `prototype/scroll-frames.png` | The eight-frame storyboard in 4.1 | ✅ |
| `package.json` | `npm test`, `npm run serve`, `npm run optimize` | ✅ |

### Verification log (15 Dec 2026)

- npm latest versions read from the npm registry: three 0.187.0, @react-three/fiber 9.8.2, @react-three/drei 10.7.9, @react-three/rapier 2.2.0, gsap 3.15.1, @gsap/react 2.1.2, lenis 1.3.30, @gltf-transform/cli 4.5.1, gltfjsx 6.5.3, @react-three/postprocessing 3.2.2, next 16.5.1, react 19.3.1, motion 15.0.3.
- GitHub repos: stars, last push, archive status and licence read through the GitHub search API.
- drei `ScrollControls` / `useScroll` API and the Lenis + GSAP ScrollTrigger pattern read from current docs (Context7). gltf-transform `optimize` flags read from its source.
- GSAP free licence: gsap.com pricing page and Webflow's announcement (30 Apr 2025).
- Blender Lab MCP: blender.org/lab/mcp-server and a 2026 comparison article (official server v1.0.0 released 27 Apr 2026; Blender 5.1+).
- Awwwards scores: Bright Biotech and IntegratedBio pages (scores as listed there).
- Not checked: the legal rules marked ⚠️, country NPA pathways, and any Beacon certificate or product status.

---

## 18. Ideas bank (generated with the skill's idea engine)

Made with section 21 of the `pharma-3d-website` skill: facts harvested from this brief, 12 lenses, 20
candidates and seven filters. Fourteen survived and six were held back. ⚠️ marks an idea that needs a fact or approval from {{COMPANY}}
before it can go public. The capsule pot stays the one signature moment; everything here supports it.

### Recommended set

| Size | Idea | Why it earns its place |
|---|---|---|
| Section moment | 1. Blister-tray market map | Makes the export story physical with the product's own packaging |
| Tool | 3. Pathway finder | The most useful thing a foreign physician can do on the site |
| Tool | 14. Verify a pack | Trust you can test; reuses the pot's label system |
| Section moment | 2. Dossier fan | Shows partners exactly what they can request |
| Micro delights | 9, 10, 12, 13 | Small, cheap, and only this company could have them |

Cut first if time runs short: 6 (multiscript headline), because good translations by native speakers cost
the most.

### Section moments

**1. Blister-tray market map.** Markets appear as cavities in a blister sheet beside (or instead of) the
globe: a filled cavity is a registered market, an outlined one is under registration, a dotted one is NPA
only. Choosing a cavity peels its foil and opens the market page. *Anchor:* the products ship in blisters.
*How:* one InstancedMesh of cavities, foil peel as a vertex-shader bend on a plane; statuses from the CMS.
*Fallback:* the sortable market table, which is always there for screen readers and phones.
*Compliance:* statuses only from Regulatory ⚠️. *Cost:* M.

**2. Dossier fan.** On the partner page, the CTD modules 1 to 5 sit as a closed stack of sheets that fan out
as you scroll, each sheet naming what can be shared under CDA. A switch re-sorts the stack into ACTD parts
I to IV for ASEAN markets such as Laos. *Anchor:* real dossier formats in the export work. *How:* DOM sheets
with 3D CSS transforms, scrubbed by one ScrollTrigger; no WebGL needed. *Reduced motion:* a plain list.
*Cost:* S.

**4. From the patient's door back to the factory.** The order-tracking page tells the journey in reverse:
it starts at the destination city and draws the route back to Dhaka, with each status shown as a customs-style
stamp. *Anchor:* every NPA shipment really travels this route. *How:* a route arc on the existing globe,
stamps as SVG. *Compliance:* city only, never a name or address; shown only after the reference and one-time
code check. *Cost:* M.

**7. Climate-zone band.** On the quality page, one thin band runs through the ICH stability climate zones and
highlights the zones the products are tested for (for example zone IVb, 30 °C and 75% humidity, for hot humid
markets). *Anchor:* stability testing is real and matters to buyers in hot markets. *How:* CSS gradient band
with labelled stops. *Compliance:* only zones Quality confirms ⚠️. *Cost:* S.

**8. Cold-chain divider.** For products that ship at 2 to 8 °C, the section dividers on their NPA pages are a
temperature line that stays inside its band, like a logger trace. *Anchor:* real cold-chain shipping. *How:*
inline SVG. *Compliance:* only for products that really need it ⚠️. *Cost:* S.

### Tools

**3. Pathway finder.** A physician picks a country and the rule card assembles itself: the pathway name, who
may request, the documents (each slides into a folder as it is named), lead time and storage. The button at
the end starts a request with the country already filled in. *Anchor:* the country rules the brief already
keeps in the CMS. *How:* Motion layout animations on DOM cards. *Fallback:* the same card, static.
*Compliance:* rules owned and dated by Regulatory; "Contact us before requesting" where none exist. *Cost:* M.

**14. Verify a pack.** Scan the QR code on a pack, or type its batch number, and the pot's label re-renders
with that batch's real details (product, batch, expiry, recall status). *Anchor:* pack-level QR verification
(the Nirog.AI idea) and the pot's runtime label sleeve. *How:* one GLB, a new CanvasTexture per batch, data
from a verification API. *Fallback:* a plain result card. *Compliance:* no patient data; recall status from
Quality only. *Cost:* M to L, depends on the verification back end ⚠️.

### Micro delights

**9. Empty-cavity 404.** The 404 page is one empty blister cavity with "This page isn't on the shelf" and a
link home. *Cost:* S.

**10. Capsule-count loader.** The loader counts capsules into the pot, tied to real loading progress, gone by
2.6 seconds at most and skipped on repeat visits. *Cost:* S.

**11. Seal before the data room.** Before a partner enters the dossier room, a tamper seal peels when the
CDA is signed. Keyboard and screen-reader users get the same step as a button. *Cost:* S.

**12. Real shell shades.** The capsule colours across the site come from the actual gelatin shell shades made
by the group's capsule-shell company, used as a quiet colour code for product families. *Anchor:* a sister
company makes the shells. *Compliance:* confirm it may be named publicly ⚠️. *Cost:* S.

**13. Imprint labels.** Hovering a capsule in the tray shows its destination (a market or a page) printed in
the style of a capsule imprint: small, centred, slightly curved. *Cost:* S.

**5. Build code in the footer.** The footer carries a batch-style code for the site's own release (for
example "Site release 2612 01"), set in the same mono as real batch numbers. *Cost:* S.

**6. Multiscript headline.** When a visitor picks a country, the hero headline cross-fades into that market's
language and script (Bangla, Lao, Chinese, English), using the self-hosted Noto fallbacks. *Anchor:* the
markets served. *Compliance:* translations by native speakers and reviewed ⚠️. *Cost:* M.

### Held back

| Idea | Why it was held back |
|---|---|
| Floating molecule particles behind every section | Decoration with no anchor; fails the portable test |
| Rattling-pills sound on pour | Low value; would need to be opt-in, so few would hear it |
| Patient stories or quotes | Compliance: patient testimonials promote prescription medicine |
| Adherence streaks or reminders as a game | Makes treatment look like play; wrong for pharma |
| Countdown to the next cancer summit on the home page | Urgency pattern; belongs on a News page |
| A 3D lab fly-through | No real lab footage or model to anchor it, and it competes with the pot |

---

## 19. Patient and clinician tools (web software features)

These turn the site from a brochure into something patients and doctors come back to. Each opens from the
capsule tray as a calm app panel in the site's own design, without 3D inside the tool. Rules, safety
pattern, device-law notes and free building blocks are in section 22 of the `pharma-3d-website` skill.
Every tool supports a qualified person's decision and never diagnoses or prescribes on its own.

| Tool | For | What it does | Phase | Regulated device? |
|---|---|---|---|---|
| Medicine information | Patients, carers | Search the approved leaflet in their language, with the source quoted | 1 | No, if it only shows approved text |
| Reminders and refills | Patients | Dose times from their own prescription, refill alert before the pack runs out, Web Push or calendar file; a plain blister-grid calendar, no streaks | 2 | No |
| Order tracking | Patients, physicians | Named-patient order status by reference and one-time code (section 7) | 1 | No |
| Side-effect report | Everyone | Short form on every page and inside every tool, sent to pharmacovigilance | 1 | No, but PV timelines apply |
| "When to see a doctor" | Patients | Warning signs from the label and where to get care; never a likely disease | 2 | No, if it never names a diagnosis ⚠️ |
| Named-patient eligibility helper | Physicians | Country rule checklist that pre-fills the request form, with sources and review dates | 1 | No, it checks paperwork, not the patient |
| Decision support panel | Physicians | Label sections, interactions from official labels, guideline links, body-surface-area and kidney-function calculators with formulas shown | 3 | Possibly; design for non-device, confirm with Regulatory ⚠️ |
| AI support chat | Patients, physicians | Answers only from approved content with citations; hands over to a person; flags side effects to PV | 3 | No if informational; costs money to run ⚠️ |
| EHR launch | Hospital physicians | The decision panel opens inside hospital systems (SMART on FHIR, CDS Hooks) | Later | Same as the panel |

**Why patients will find it useful:** the reminders and refill alerts solve a daily problem, tracking ends
the "where is my medicine" calls, and the leaflet search answers questions in their own language at night.

**Why doctors will use it:** the eligibility helper turns a confusing import process into a checklist, and
the decision panel puts the label, interactions and calculators for oncology products in one place.

**What needs a decision before building ⚠️**
- Whether the clinician panel stays non-device (FDA criteria, EU MDR Rule 11, DGDA rules) or is certified.
- Whether to pay for an AI model and a full interaction database; both are optional.
- Where health data is hosted, consent wording per country, and who answers the hand-over chat.
- MLR approval of every piece of content the tools show.

---

## 20. Disease modules: breast health and sciatica

Two unbranded areas, kept apart from product pages and reviewed by clinicians and MLR. Full rules are in
section 23 of the `pharma-3d-website` skill.

| Module | Patients get | Doctors get | Phase |
|---|---|---|---|
| Breast health | The 12 signs in original artwork, a monthly self-check reminder, screening advice from the local guideline, a screening-centre finder, a "book a doctor" route | Guideline and BI-RADS reference, referral forms, details of partner screening programmes | 2 |
| Mammogram AI | Nothing on the website itself | An already-cleared AI reader inside partner clinics' radiology systems, every result confirmed by a radiologist | Partnership, later |
| Sciatica | Plain guide, same-day warning signs at the top, a pain and walking diary that exports a PDF for the doctor, clinician-made exercise videos | History and examination checklist, red-flag screen, guideline links, referral letter | 2 |
| Spine X-ray and MRI | Booking at a partner imaging centre when the doctor orders a scan, preparation notes, results through the doctor | An already-cleared spine AI reader inside partner clinics' imaging systems, every report signed by a radiologist; an optional teaching viewer for medical education | Partnership, later |

**Artwork for the 12 signs ⚠️.** The lemon card belongs to the charity Know Your Lemons, and the guava,
pomegranate and orange posters copy its layout. Two clean routes: partner with the charity (it runs
partnerships), or commission Beacon's own concept, such as the capsule tray opening twelve cavities that each
hold a drawn sign. Either way, a clinician checks every drawing and word.

**Why it fits Beacon:** an oncology exporter that teaches early signs and supports doctors builds trust with
clinicians and health ministries in its markets, without promoting any product.

**From Nirog.AI:** the Nirog.AI pitch deck in Drive ("BIG-Team-Nirog") lists "CDSS solutions like Radiology AI
Assistants for X-Rays, MRIs & CT Scans" and "AI Radiology Assistants for medical education purposes &
diagnosis". The spine imaging row and the teaching viewer carry that idea into this site. The deck does not
mention sciatica, so the sciatica guide and checklist were written from general clinical guidance and need a
clinician's review.
