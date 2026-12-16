---
name: pharma-3d-website
description: Plan, design and build an award-level 3D pharma or biotech website with only free-to-use tools, in one self-contained recipe. Covers concept, an anti-AI-slop design floor, tokens, copy, a scroll-driven 3D signature moment that reverses on scroll-up (for example a medicine pot that unscrews and pours capsules), Lenis + GSAP scroll, three.js / React Three Fiber, Blender modelling, baked physics, glTF compression, shaders, techniques from Awwwards Sites of the Year and case studies, a compliant named-patient access (NPA) flow, patient tools (reminders, refills, side-effect reports) clinician decision support and disease modules, a B2B export area, budgets, a critic loop, an idea engine that generates original site ideas, and a licence audit of every tool. Use to design, brief, ideate, prototype, build, review or polish such a site, to add a scroll-scrubbed 3D product moment, or to turn Blender models and physics into a reversible web animation.
license: Mixed. Distilled from MIT, CC BY 4.0 and Apache-2.0 sources; see "Sources and credits" at the end.
---

# Pharma 3D website

One file, no references to load. It folds the useful rules of several open skills (Lenis, Hallmark, Unslop,
Awwwards, Blender, WebGL animation, frontend-design) into one recipe for pharma sites that win on design
and still pass medical, legal and regulatory (MLR) review. Worked example: `website/3d-pharma-website-brief.md`
and the starter kit `website/3d-pharma-kit/` (Blender script, baked pour, prototype, Node test).

Before writing code against three.js, drei, GSAP, Lenis or gltf-transform, read current docs (Context7).
Versions checked 15 Dec 2026: three 0.187, @react-three/fiber 9.8, @react-three/drei 10.7, gsap 3.15
(free with all plugins), lenis 1.3.30, @gltf-transform/cli 4.5, next 16.5.

**Free to use.** Every tool this file recommends was checked for licence and cost on 15 Dec 2026 (section 20).
The default stack costs nothing for a commercial site. Before adding any tool, font, model, image or skill not
in section 20, read its licence: exclude non-commercial (NC), "no derivatives" and unclear licences, and flag
anything with a watermark, splash screen, paid export or a free tier that pauses.

---

## 1. Workflow (do not skip phases)

| Phase | Output | Section |
|---|---|---|
| 0. Brief and concept | Audiences, the job, material inventory, three concepts scored, Concept Card | 2, 19, 21 |
| 1. Art direction | Tokens for colour, type, space, radius, motion, 3D materials, before any markup | 3, 4 |
| 2. Signature moment | A scroll timeline table with phone, reduced-motion and no-WebGL versions | 6 |
| 3. Assets | Blender by script, baked physics, GLB export, compression | 9, 10, 11 |
| 4. Build | Scroll spine, engine, pages, flows | 7, 8, 13 |
| 5. Craft pass | All states, 404, favicon, OG image, copy proof, design-floor sweep | 3, 5 |
| 6. Hardening | Budgets, accessibility, responsive, cross-browser | 15 |
| 7. Verify and self-score | Node test, storyboard, real browsers, fresh-critic loop, pre-flight | 16, 17 |
| Any phase | Licence and cost check before adding a tool or asset | 20 |
| Ideas | Harvest, lenses, filter, idea cards; concept phase and every craft pass | 21 |
| Tools | Patient and clinician web tools, safety, device rules, privacy | 22 |
| Disease modules | Unbranded patient and clinician areas per condition | 23 |

Work in two passes at every design step: plan, then review the plan against the brief and ask "would a
neighbouring brief get exactly this?" If yes, change one decision and say which. Then build.

---

## 2. Brief and concept

**Ask once, one message** (skip what the prompt already answers; on "go ahead", infer and state it in one line):
1. **Material**: what can the page show? Product photos, pack shots, real screenshots, real numbers
   (markets, registrations, years), named quotes, logos you may use. Never invent a number, quote, logo,
   certificate or market status: absent facts stay absent, missing pictures become labelled slots.
2. **Audience**: NPA (treating physicians, hospital pharmacists; patients and caregivers for information,
   tracking and side-effect reports only) and B2B (distributors, MAH partners, CDMO/CMO, regulators, tenders).
3. **Use**: the one action per audience (start a named-patient request; request a CDA or dossier).
4. **Tone**: an extreme, not "clean and modern" (for pharma usually clinical, exact, calm, a little warm).

**Material inventory, one line:** real (what the brief and project supply), pictures (and their source),
absent (proof nobody gave). The page shape follows it.

**Direction, five lines** (derive from the product, never from trends):
- Product: what it does, for whom, one plain sentence.
- Character: two or three concrete words. "Clean, modern, sleek, minimal, premium" are banned.
- World: the material the product belongs to (pharmacy shelves, blister foil, HDPE and gelatin, lab glass,
  shipping manifests, maps). It sets the neutral tint, the accent and the visual.
- Moments: one or two places where richness goes (the 3D pot, the market globe, a pack being verified).
- Signature: one small detail only this company has, used consistently (a batch code, a route line, a
  capsule colour system from the real shell supplier).

**Three concepts, then pick one.** Draw each from a different territory: the company or product name, the
product's material (HDPE pot, gelatin shell, blister foil), the place and culture (Dhaka, the export routes),
a metaphor for how the work is done (a supply chain as a relay), or a typographic or formal system. For each
write one sentence, the signature moment, the first-three-seconds emotion, the frame people would screenshot,
and its **anchor** (the real fact about this company it depends on). Score 1 to 5 on originality, fit,
feasibility in code and portability ("could it move to another company?", lower is better). Pick, give the
reason in one line, then write the **Concept Card** into the project's `DESIGN.md`:
`Idea / Metaphor / Signature / Emotion / Motion verb / Screenshot`. The motion verb ("unscrews and pours",
"settles like a capsule in a tray") sets how every hover, reveal and transition moves.

**Concept statement**: one sentence that is not "it has cool animations". Example: "Access, opened: a
medicine pot unscrews as you scroll and its capsules become the doors into the site."

**Open decisions to list for the client**: brand, which certificates may be claimed, first NPA countries,
payment route, data region, languages, pot and capsule look.

---

## 3. Design floor (not waivable)

Spend boldness in one place; keep everything around it quiet. Slop spreads colour and effects over the
chrome; craft keeps chrome quiet and puts richness into one or two content moments.

1. Every colour and font comes from a token at `:root`. No literal colour or `font-family` after the token block.
2. Never `transition: all`; never animate `width`, `height`, `top`, `left`, margins, `box-shadow` or large blurs.
3. `overflow-x: clip` on `html` and `body`, never `hidden` (it breaks `position: sticky`), never `100vw`.
4. Grid tracks holding media use `minmax(0, 1fr)`; display headings get `overflow-wrap: break-word; min-width: 0`.
5. Every interactive element has an instant `:focus-visible` style and the states it needs (default, hover,
   focus, active, disabled, loading, error, success).
6. Every animation has a `prefers-reduced-motion: reduce` fallback; content is visible with scripting off.
7. No invented metric, testimonial, logo wall, case-study count, certificate or market status.
8. No tracked all-caps eyebrows or small caps labels. Labels, captions, table heads, tags and nav use the
   body face a step smaller, sentence case, untracked.
9. No middle-dot meta strings ("A · B · C"), no arrows glued to link text, no decorative status dots
   (a status dot is fine when it carries a real status).
10. No purple-to-blue gradient, gradient text, glow, neon border, blob or orb; no card inside a card; no
    emoji as an icon; no drawn browser window; no one italic or coloured word inside a heading.
11. The hero's headline, one sentence and primary action are visible at 1280 x 800 without scrolling.
12. About 80 words per screen; hero text is a headline (seven words or fewer), one sentence (twelve or fewer)
    and one or two actions.
13. The container is capped and centred: at 1920 px gutters grow, measure and grids do not.
14. Numbered markers (01, 02, 03) only for real sequences (the NPA steps are one; a feature list is not).
15. Known AI-design defaults are allowed only when the brief asks for them: cream background with a
    terracotta accent; near-black with one acid accent; broadsheet hairline columns; identical rounded
    SaaS cards with the same soft shadow; mono for every small label.

---

## 4. Art direction tokens

**Colour.** One neutral ramp tinted towards the world (background, surfaces, borders, three text roles:
primary, secondary, muted). One accent, used rarely (primary action, selection, the one number that
matters), meeting 4.5:1 with its text. Semantic colours only for meaning (recall and ADR: signal red;
verified and delivered: green), toned to the palette. Borders are hairlines at 6 to 10% of the text colour.
On light themes shadows are small, soft and neutral; on dark themes depth comes from surface steps.
Avoid pure `#000`/`#fff` for text on background. Example pharma set: bg `#F3F5F4`, surface `#FFFFFF`,
ink `#0C1D2E`, muted `#5B6B78`, line `#D9E0E4`, accent `#0A5C9E` (swap for the brand blue), signal `#E4572E`.

**Type.** One or two families, clearly distinct (display + text; a mono only where mono is the material,
such as batch and lot numbers). Scale ratio 1.25, fluid with `clamp()`. Body 16 px minimum on phones,
17 to 18 px desktop, line height 1.5 to 1.65, measure 60 to 75 characters. Display line height 0.9 to 1.05,
tracking -0.02 to -0.03 em, `text-wrap: balance`. Weights 400 and 500 (600 rarely); hierarchy from size and
colour, not weight. No negative tracking on small text. `tabular-nums` for figures, one number format per page.
Scripts for the markets: Noto Sans Bengali, Lao, SC, Arabic as fallbacks.

**Space.** 4 px grid; scale 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. Space inside a group is smaller than
between groups. Cards 20 to 24 padding, page edges 24 to 32. No one-off values like 13 px.

**Radius.** Nested radius = outer minus padding, never under 4. Controls 8 to 10, cards 12 to 16, panels
14 to 20, chips fully round. Not everything is a pill.

**Motion tokens.** `--dur-fast .18s` (state), `--dur-base .4s` (reveal), `--dur-slow .9s` (hero),
`--dur-scene 1.4s`; `--ease-out cubic-bezier(.22,1,.36,1)`, `--ease-inout cubic-bezier(.65,.05,.36,1)`.
One easing family. Entrances decelerate, exits accelerate, linear only for loops and scroll-scrubbed values.
Duration scales with distance. Stagger 0.04 to 0.09 s. At most one reveal style, once per element, never on
legal text. Hover is a colour or surface change; press is a tiny scale-down. No looping pulse, shimmer,
breathing glow, parallax on body text or `hover:scale` on cards. Release `will-change` after use.

**Icons.** One set (lucide if none), one size (16 or 18 px), one stroke (1.5), coloured by their text role.

**Layout.** Pages follow the job's real anatomy (where real sites in the category put the action and which
sections they are built around), not a default run of features, steps and an email band. Hero: a scene or an
asymmetric split with the visual at least half the width; centred stacks only for short heroes. Six to nine
sections including hero and footer. One primary button style, one container width, one column gap. The footer
gets the same care as the header. Inner pages match the home page.

---

## 5. Copy

- Headlines say what the service does for whom, in plain words that could not fit another company.
- No exclamation marks, no greeting headlines, no hype words (seamless, unlock, revolutionise,
  supercharge, magic, game-changing, "AI-powered"). Headlines, labels and buttons have no full stop.
- A button names exactly what happens ("Start a request", "Request CDA", "Verify a pack"); the toast uses
  the same verb ("Request sent").
- Errors explain what went wrong and how to fix it, without apology. Empty states invite the next action.
- Claims that cannot be checked are removed unless the client confirms them; list them in the report.
- Pharma: no efficacy, superiority or price-comparison claims to the public; every product claim referenced
  and MLR-approved; plain-language summaries on NPA pages.

---

## 6. Signature moment spec

Exactly one per site. Specify it as a table of scroll-progress ranges (`p` from 0 to 1 over a pinned
section) before building. Example, proven in the kit:

| `p` | Phase | Lid | Pot | Capsules | Copy |
|---|---|---|---|---|---|
| 0.00–0.06 | Rest | closed | upright | inside | hero headline + two doors |
| 0.06–0.28 | Unscrew | 1.5 turns, rises turns x thread pitch | still | inside | step 1 |
| 0.28–0.40 | Lift away | lifts, tilts, swings aside | still | inside | step 1 |
| 0.40–0.86 | Pour | floating | baked tilt | baked pour | step 2 |
| 0.86–1.00 | Settle | floating | back upright | ease into rows (the nav) | step 3 |

Also specify: trigger, pin length (over about 4 screens needs a visible progress signal), phone version
(re-framed, shorter pin), reduced-motion version (finished state drawn once, copy flows as text), no-WebGL
and Save-Data version (poster image), and how each 3D "door" maps to a real DOM link.

---

## 7. Scroll spine (Lenis + GSAP ScrollTrigger)

Lenis smooths native scroll, so sticky, anchors, find-in-page and accessibility keep working.

- Always import `lenis/dist/lenis.css` once (it sets `height: auto`, handles the stopped state, nested
  `data-lenis-prevent`, iframes). Leaving it out is the most common cause of broken behaviour.
- **Exactly one frame driver.** With GSAP: `new Lenis({ autoRaf: false })`,
  `lenis.on('scroll', ScrollTrigger.update)`, `gsap.ticker.add(t => lenis.raf(t * 1000))` (Lenis wants ms),
  `gsap.ticker.lagSmoothing(0)` (or scrubbed animations drift). Two drivers make scrolling jumpy.
  `<ReactLenis root />` defaults to `autoRaf: true`, so pass `options={{ autoRaf: false }}` when GSAP drives it.
- Next.js App Router: `<ReactLenis root />` in the root layout with the CSS import; a client component
  syncs ScrollTrigger via `useLenis(ScrollTrigger.update)`.
- Pin with `position: sticky; top: 0; height: 100svh`; set hold length with the parent's height. Ancestors use
  `overflow: clip`, never `hidden`. Pin the section and animate its children. `ScrollTrigger.refresh()` on
  debounced resize and after fonts load.
- Scroll callbacks run every frame: no layout reads (`getBoundingClientRect`, `offsetHeight`, `scrollTop`);
  measure on resize with `ResizeObserver` and cache. Write only `transform`/`opacity`. Skip hidden work.
- WebGL reads the scroll inside the render callback that runs after Lenis. If two scroll-derived values must
  cancel out (sticky offset and a WebGL position), derive both from `Math.round(lenis.scroll)` on the same event,
  or pinned WebGL shakes 1 px.
- Leave `respectReducedMotion` on (default). Use `lenis/snap` instead of CSS scroll-snap. `lenis.stop()` /
  `start()` around modals, or `autoToggle: true` with the CSS. Anchors: `anchors: true` plus
  `scroll-padding-top` for a fixed header.
- Client-side navigation: `stopInertiaOnNavigate: true`; call `lenis.reset()` right before the router sets the
  scroll position and in `popstate`; `lenis.lock()` / `unlock()` around timed page transitions.
- Smooth-scroll feel: `lerp` about 0.1 or `duration` 1.0 to 1.2; above about 1.4 reads as scroll-jacking.
  Keep `syncTouch` off unless the concept needs it.
- Avoid drei `ScrollControls` in production: its own scroll container fights anchors, keyboard, deep links and
  SEO. Fine for a quick prototype.
- Scroll anti-patterns: hijacking the wheel, breaking Space/PageDown/Home/End/arrows, inverted direction,
  reveals that leave content invisible when a user lands mid-page, broken back/forward restoration.

---

## 8. Engine rules (three.js / React Three Fiber)

- **Pick the level:** one shader plane or image distortion: a raw WebGL quad or OGL, not three.js. Product,
  scene, GLTF, camera path: three.js. React app: R3F + drei. Over 100k particles or compute: `WebGPURenderer`.
- **Renderer:** cap pixel ratio (`min(devicePixelRatio, 2)`, 1.5 on phones); `antialias` off when using
  postprocessing; `outputColorSpace = SRGBColorSpace`; AgX or ACES tone mapping; an environment map
  (`RoomEnvironment` via PMREM or a small HDRI) instead of many lights; at most 3 lights; one directional shadow
  or baked, 512 to 1024 on mobile, static scenes update shadows once. Metals without an environment map render black.
- **Frame-rate independence:** multiply rates by delta time; damp with
  `current += (target - current) * (1 - exp(-lambda * dt))`, lambda 3 to 8, clamp dt to 0.05.
- **Render on demand:** draw only when the target changes, on resize or during an idle animation; pause when
  the canvas is off screen (IntersectionObserver) or the tab is hidden.
- **Many objects:** `InstancedMesh` (one draw call; `setUsage(DynamicDrawUsage)` if updated per frame;
  `setColorAt` per instance); `BatchedMesh` for different geometries sharing a material; merge static geometry;
  share materials; check bounding spheres so frustum culling works; under 100 draw calls per frame.
- **GLTF:** load once and cache; clone per view; ignore results arriving after the view was disposed. Clips:
  `AnimationMixer` updated with delta, crossfade with `crossFadeTo`, one-shots `LoopOnce` + `clampWhenFinished`.
  Keep a procedural or poster fallback when a model fails.
- **DOM sync:** one fixed canvas; position GL objects from cached DOM rects plus scroll; render after Lenis in the
  same tick; real text stays in the DOM (`aria-hidden` canvas).
- **Disposal is mandatory:** dispose every geometry, material, texture slot and render target, then
  `renderer.dispose()` and `forceContextLoss()`. `scene.remove()` frees nothing on the GPU.
  `renderer.info.memory` must return to baseline after leaving a route.
- **Context loss:** listen for `webglcontextlost`, prevent default, stop the loop, show the poster.
- **Expensive materials:** `MeshPhysicalMaterial` transmission re-renders the scene; one object, low resolution,
  high tier only. Clearcoat is cheap enough for capsule gloss.
- **Device tiers:** `detect-gpu` at start, then an adaptive quality manager at run time: a rolling buffer of
  frame times, step down a tier when the average is slow, step up only after it stays fast, with a cooldown
  so it never flickers between tiers (drei `PerformanceMonitor` / `AdaptiveDpr` do this in R3F). Tiers change
  polish only (pixel ratio, blur samples, particle count, shadow size), never the story.
- **First frame:** set `scene.environment`, then `await renderer.compileAsync(scene, camera)` before revealing
  the canvas, so shaders do not compile mid-scroll. r187 changed PMREM cube targets: re-check reflections
  after upgrading three.js.
- **Run-time labels:** paint product labels on a `CanvasTexture` sleeve (`colorSpace = SRGBColorSpace`,
  anisotropy 8, `flipY = false` if mapped onto glTF UVs) so every product or market gets its own label.

---

## 9. Reversible scrubbed motion (the core technique)

1. **`apply(p)` is a pure function** of scroll progress, in its own module shared by the page and a Node test.
   No state carried between calls. That alone gives a perfect reverse on scroll-up.
2. **Never live physics for a scrubbed moment.** It cannot run backwards and differs per device. Simulate once
   in Blender, sample every object's transform per frame to JSON, interpolate on the page (lerp position,
   slerp rotation, between neighbouring frames). Keep live physics (Rapier) for separate toys only.
3. **Bake recipe:** simulate on 10x-scale proxies (Bullet is unstable with centimetre objects); thicker-walled
   collision proxies than the visual mesh so fast bodies do not tunnel; `substeps_per_frame` about 20 and
   `solver_iterations` about 30; capsule collision shape for capsules, mesh shape for hollow containers;
   kinematic passive container animated by keyframes; a passive floor at the base level. Pivot a pouring
   container on its leading side at about half height so it never dips through the floor. Seed the spawn
   (deterministic) and check every body settles where expected before the scrubbed range starts.
   Record the container's own transform per frame too, so the page matches the sim exactly.
4. **Axis conversion** Blender Z-up to glTF Y-up: position `(x, z, -y)`; rotation `c * q * c^-1` with
   `c` = -90 degrees about X.
5. **Animate pivot groups, never glTF nodes.** Mesh quantisation (gltf-transform / meshopt) moves node origins
   and adds scale. Wrap each animated node in a `Group` at the origin the animation needs.
6. **InstancedMesh ignores node transforms.** Store each shell node's `matrixWorld` and multiply every
   instance matrix by it.
7. **End states are designed, not leftovers:** ease from the last baked frame into a composed layout (rows,
   a constellation that becomes navigation). Space instances by their real size so nothing overlaps.
8. **Test harness:** `?p=0.5` freezes the scene for screenshots; a Node test asserts reversibility
   (0.55, then 1, then 0.2, then 0.55 again gives identical transforms) and the start state; a Blender script
   renders the page's own transforms as a storyboard for art direction without a browser.

---

## 10. Blender modelling and materials

- **Data API over operators.** Build meshes with `bpy.data` + `bmesh`; operators depend on context and break
  headless. When an operator is unavoidable use `bpy.context.temp_override(...)`. Run headless with
  `blender -b --factory-startup --python-exit-code 1 -P script.py -- args`, or `pip install bpy==5.2.3`
  (Python 3.13). Never present a render you did not produce.
- **Real scale in metres** (a 150 cc pill bottle is about 56 mm wide and 85 mm tall; a size-0 capsule is
  21.7 mm long, cap 7.64 mm, body 7.34 mm). Constants first; place parts relative to their parent.
- **Clean geometry:** merge doubles, recalc normals outward, no loose or interior faces, manifold where it
  matters, transforms applied. Choose deliberately between join, boolean (exact solver, duplicate first) and
  parent. Lathe round products from a profile; sweep threads along a helix with run-in and run-out.
- **Edges:** a small Bevel (2 segments, angle-limited) then Weighted Normal (keep sharp 30 degrees);
  razor edges read as cheap CG. Do not bevel a whole complex asset uniformly.
- **Blender 5 changes:** `BLENDER_EEVEE` (not `_NEXT`); F-curves through the channelbag
  (`bpy_extras.anim_utils.action_get_channelbag_for_slot`); compositor via `scene.compositing_node_group`;
  no `use_nodes`; `surface_render_method = "BLENDED"`; `bpy.ops.wm.obj_export` / `stl_export`;
  `scene.frame_set(n)` to evaluate a frame. Print enum items and socket names instead of guessing.
- **Materials survive glTF only as Principled BSDF** (metallic-roughness). Bake procedurals to images. Base
  colour sRGB; roughness, metallic and normal maps Non-Color. Material names are roles (`pot_hdpe`, `lid_pp`,
  `capsule_cap`, `capsule_body`, `label_paper`) so the page can restyle them. One to two materials per prop,
  three to five for a hero.
- **Plausible PBR values:** plastic metallic 0, roughness 0.3 to 0.6 (HDPE about 0.55); rubber 0.7 to 0.9;
  glass transmission 1, IOR about 1.45, roughness 0; painted metal metallic 0, roughness 0.3 to 0.5; polished
  metal metallic 1, roughness 0.1 to 0.3; gelatin capsule: metallic 0, roughness about 0.22, clearcoat 1.
- **Lighting for stills:** key, fill and rim area lights scaled to the subject (small objects need single-digit
  watts at 0.3 to 0.4 m), or an HDRI (Poly Haven, CC0). AgX view transform. Check renders for black, blown-out,
  flat or cropped results; render four angles to catch holes and flipped normals.
- **Driving Blender from Claude:** the official Blender Lab MCP server (Blender 5.1+) or the community
  MCP for Blender. Both run model-written code without guards: use a machine or VM without sensitive files.
  In a user's open Blender, build in a new collection; never wipe their scene.

---

## 11. Export and optimisation

- **Gate before export:** transforms applied, origin where the web code expects it (bottom-centre for things
  that sit, centre for things that spin), normals outward, no helper objects in the export collection,
  triangle budget about 5k to 20k for a product-sized web model.
- **Export (Blender 5):** `bpy.ops.export_scene.gltf(filepath=..., export_format="GLB", use_selection=True,
  export_apply=True, export_yup=True, export_texcoords=True, export_normals=True, export_materials="EXPORT",
  export_draco_mesh_compression_enable=False)`. One action per file, or name actions; bake constraints;
  30 fps sampling. Draco only if the page loads a Draco decoder.
- **Compress:** `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2`
  (load with `GLTFLoader().setMeshoptDecoder(MeshoptDecoder)` and a KTX2 loader). Textures at 1024 px or less
  (2048 for one hero texture); JPEG/AVIF for colour photos, PNG only for alpha. The kit's pot + lid went from
  182 KB to 38 KB and the capsule from 14 KB to 6 KB.
- **Budgets:** one model under about 1.5 MB, all models on a page under about 5 MB; for a pharma hero aim under
  600 KB including baked data (gzip the JSON).
- **GPU memory, not file size:** a PNG or JPEG is decompressed on the GPU (a 2048 x 2048 texture is about
  16 MB of video memory whatever its file size). KTX2 (ETC1S for most, UASTC for the hero) stays compressed on
  the GPU. Tune compression per asset by comparing side by side, pack related small images into atlases, and
  replace gradient images with a few lines of shader.
- **Self-host the Draco, meshopt and KTX2 decoders** under `public/`; a slow CDN breaks every compressed asset.
- **Upload stutter:** decode with `createImageBitmap()` off the main thread, upload queued textures in idle
  time, split very large atlases into 256 px tiles uploaded one per frame, and flush the queue before a stage
  appears so no texture uploads for the first time mid-scroll. Load later scenes in their own group so they
  never block the opening.
- **Verify in a browser, not only Blender:** loads without errors, bounding box matches the documented scale,
  upright (+Y), textures not black or pink, triangle count as expected.
- **Delivery note** next to the files: format, scale (1 unit = 1 m), up axis, pivots, triangle counts, texture
  sizes, file sizes, image sources and licences, date checked in a browser.

---

## 12. Shaders and particles (use sparingly)

Only where they carry the idea, never as decoration. Good pharma uses: a molecule or route "constellation"
behind the export globe, a quiet reveal on product imagery, a subtle seal-peel or verified-pack transition.

- **Shaders:** keep GLSL in files; `mediump` on mobile (`highp` only for position/depth); branchless code
  (`mix`, `step`, `smoothstep`); fixed loop bounds; under about 3 varyings; crisp shapes with SDF +
  `smoothstep(fwidth(d), -fwidth(d), d)`; reveal transitions by thresholding noise against `u_progress`;
  animated gradients with a cosine palette. No glow fields or gradient washes as filler.
- **Particles:** seed the RNG (mulberry32) so runs reproduce; bursts for one-off moments, continuous emission
  for ambience; a connected-dot network uses a spatial grid, never O(n^2); thousands of particles go to
  `THREE.Points` + a ShaderMaterial animated in the vertex shader. Pause off screen; none under reduced motion.

---

## 13. Pharma flows

**Named Patient Access (NPA / GPSP)**: physician-led; documents first, money second; a human reviews every
request; no promotion.
1. Country and role (country drives the rule card; patients go to information and tracking).
2. Product (INN or brand, strength, quantity, lead time, storage).
3. Physician (OTP, licence number and body, flagged for manual verification).
4. Patient (minimum data per country, consent with timestamp and version).
5. Documents (prescription, import permit; resumable upload, virus scan, encrypted, signed expiring URLs).
6. Review (internal dashboard; request fixes). 7. Quote (proforma PDF). 8. Payment (bank transfer or escrow;
no card storage). 9. Dispatch (batch, expiry, waybill, cold-chain logger). 10. Tracking by reference +
one-time code, no account needed (a route arc on the globe is a good moment). 11. Receipt and PV follow-up.
Statuses with an append-only audit log. Country rules (pathway name, who may request, documents, local
partner, lead time, storage, last reviewed) live in a CMS owned by Regulatory Affairs; countries without an
entry show "Contact us before requesting".

**Always on:** side-effect (ADR) reporting from every page; the NPA disclaimer ("Supply is subject to the laws
of the patient's country, a valid prescription and, where required, an import authorisation"); an HCP gate where
required. **Trust extras:** verify a pack by QR (batch, expiry, recall status); batch-linked recall alerts;
opt-in intake reminders (consent).

**B2B export**: a market globe (react-globe.gl or cobe) with an equal sortable table beneath it; statuses from
Regulatory only (registered, under registration, NPA only, partner sought); market pages; a molecule catalogue
with public fields (INN, form, strengths, dossier format summary, markets) and verified-partner fields
(BE status, stability data, API/DMF/CEP); CDA e-signature before dossier rooms; CDMO/CMO and licensing
enquiries handed to the CRM; a quality page with only current, verified certificates and a separate
"in progress" roadmap; a pipeline page with "where patent and regulatory status permit" on every entry.

---

## 14. Compliance guardrails

- No prescription-medicine promotion to the public (for example EU Directive 2001/83/EC Art. 88 and national
  rules); only approved, referenced claims; no comparatives; MLR approval log per page with expiry.
- Show only certificates and market statuses Regulatory confirms. No partner names, API sources, prices or
  unreleased plans on public pages without written approval.
- Health data is special-category data in many jurisdictions: minimisation, explicit consent, encryption,
  row-level security, short retention, no health data in analytics, URLs, logs or e-mail bodies. Legal confirms
  the basis per country and the hosting region.
- WCAG 2.2 AA is a legal requirement in several markets (for example the European Accessibility Act).

---

## 15. Budgets and hardening

| Metric | Target |
|---|---|
| LCP (mobile, throttled) | under 2.0 s, ideally 1.5 s; the poster image or the headline is the LCP, never a canvas or video |
| CLS / INP | under 0.05 / under 150 ms (100 ms for awards) |
| First view | under 3 MB total; 3D code loads after the poster paints |
| Hero 3D assets | under 600 KB incl. baked data |
| Draw calls in the hero | under 30 |
| Frame rate | 60 fps sustained on a mid-range phone during the signature moment; never under 30 |
| GPU memory | back to baseline after leaving the route |

Hardening: keyboard path through every flow with visible focus and a skip link; `aria-live` status updates;
targets 24 px minimum (44 px touch); 320 px with no sideways scroll; zoom to 200%; mobile designed, not shrunk
(hover-only interactions get touch equivalents); fonts self-hosted, one variable file, preloaded; third-party
scripts deferred; styled 404, favicon, OG image per locale; `hreflang`; schema.org (`Organization`,
`Drug` with `prescriptionStatus`, `FAQPage`); server-rendered copy.

---

## 16. Verification and self-score

1. Node test of the timeline (reversible, correct start state). 2. Blender storyboard of the page's own
transforms. 3. Playwright screenshots at fixed `p` values, then scroll down and back and compare. 4. axe-core
on every route; Lighthouse CI with the budgets; fail the build on regressions. 5. Real devices: iPhone Safari,
mid-range Android, integrated-graphics laptop. 6. Measure, never guess: if no browser is available, say so.

**Awwwards sheet:** Design 40%, Usability 30%, Creativity 20%, Content 10%. Honourable Mention needs 6.5;
Sites of the Day average about 7.2 to 7.6; the separate developer review scores Semantics/SEO, Animations,
Accessibility, Web performance, Responsive and Markup, each over 7 for a Developer Award. Aim for 8 in each.

**Fresh-critic loop (at least two passes, on a production build):** screenshot every page type at desktop and
390 px, reduced motion, keyboard focus and hover states. Give a new critic (a subagent, or yourself before
rereading `DESIGN.md`) only the screenshots and audit output, never the code or the Concept Card. Every score
needs evidence from a named screenshot; no evidence, no points. If the critic's one-line reading of the idea
does not match the Concept Card, the concept is not on screen: fix the site, not the score. Their fix list is
the next pass. Also check: does the page still breathe after five seconds with the pointer still; does every
primary target answer in the motion verb (a colour swap alone reads as dead); then remove one accessory, the
weakest decorative effect (never hover, press or focus feedback).

**Five-minute pre-flight:** console clean, no 404s; throttled phone cold load shows content under 1.5 s;
tab through with focus always visible; reduced motion emulated and the site complete and calm; 320 px with no
sideways scroll; every inner page, 404 and form consistent; no placeholder strings; the signature moment works
on touch; 60 fps for 60 s on the heaviest scene.

---

## 17. Score killers (each caps a site below 7)

Template smell (default spacing, stock hero, unmodified component kit); placeholder or stock content; broken
phone layout; slow first content or a preloader hiding loaded content; under 30 fps in the signature moment;
no keyboard path or focus ring, or essential content only in a canvas; unstyled 404, dead forms or links,
console errors; a stunning home page with inner pages from another project; three greys, four radii, five
shadows; everything centred and the same height; body at 14 px or a 100-character measure; mixed icon sets;
gradients and glows standing in for an idea; twenty effects and no signature; reveals on everything;
elements that re-animate on every pass; mixed easings; two rAF loops; layout reads in scroll handlers; one
ScrollTrigger per element; undisposed three.js resources; uncapped pixel ratio; 4000 px PNG heroes.

---

## 18. Tooling map

Skills that pair well: awwwards-standard-sites, threejs-web-motion, blender-bpy-scripting,
blender-web-gltf-export, lenis, frontend-design, design-polish-pass, ai-slop-check, regulatory-compliance /
MLR review, accessibility-review, seo-technical / seo-schema / seo-hreflang. MCP: Context7 (docs), Blender Lab
MCP or MCP for Blender, Playwright, Supabase, Netlify; Figma and Firecrawl are optional (Firecrawl spends paid
credits). Libraries: three, @react-three/fiber, drei, @react-three/rapier (toys only), gsap + @gsap/react,
lenis, motion, gltf-transform, gltfjsx, detect-gpu, react-globe.gl or cobe, shadcn/ui + Radix,
react-hook-form + zod, Uppy + tus, ClamAV, Supabase, Payload, next-intl, html5-qrcode, Documenso or DocuSeal,
Umami, Sentry, Playwright, axe-core, Lighthouse CI. If the project uses Hallmark's, Unslop's or the
juliobsz awwwards skill's own scripts (sloplint, shoot, audit), run them from their installed skills; this file
only carries their rules.

---

## 19. Award-winning patterns (studied 15 Dec 2026)

Distilled from the newest Awwwards Site of the Year (Lando Norris by OFF+BRAND, through a code breakdown
video), a biotech Site of the Day and its jury scores (Bright Biotech), Codrops case studies (ZERO,
Shader.se, Trionn), a YouTube build tutorial of a Site of the Day product section, and the juliobsz awwwards
skill. Ideas only, rewritten; adapt each to the Concept Card.

**Structure**
- **One number drives everything.** A single progress value (scroll, time or pointer) feeds every visual that
  carries the concept, so they always agree. Give it a small idle input so the concept keeps breathing when
  the visitor stops; a frozen page reads as a template.
- **Segments with lifecycles.** Split the story into self-contained stages (enter, update(p), leave). Jumping to
  a stage replays the earlier stages' lifecycles instead of teleporting, so deep links never land broken.
- **Gates, sparingly.** One deliberate interaction that pauses the flow (draw a shape, hold to break a seal)
  is memorable; give it a keyboard and touch equivalent, a skip, and never put content behind it.
- **Pinned section as a small film:** inside one pin, sub-ranges of `p` run a marquee headline, the model's
  turn, a circular `clip-path` wipe into the next scene and tooltips that appear at set progress values.
- **Selective rendering:** keep a section list with start and length; skip every render pass (and its
  sub-passes) for sections out of view. Give each a small render offset so the next scene's render target is
  ready before a transition samples it. Render active scenes last to first, passing each one's texture to the
  scene before it.
- **Scene transitions:** sample the next scene at screen coordinates when the reveal is 2D; fit the camera to a
  real surface (a monitor, a pot label) when it must feel physical. Between pages, a curtain: cover, swap the
  document, uncover. No hard cuts and no plain fades between states.

**Surface and detail**
- **One model, many texture sets.** One helmet GLB carried every design as swapped maps (base colour,
  metal, roughness, normal). For pharma: one pot, a label and cap colour per product or market.
- **Depth-map parallax for photos:** a greyscale depth map (estimated by AI is fine) plus an alpha mask moves a
  real photo a few pixels with the pointer; subtle, cheap, and it keeps photography honest.
- **Pointer mask reveal:** a fluid or noise mask under the cursor reveals a second render (a capsule's inside,
  a pack's batch data). Under reduced motion show both states side by side.
- **Shaped imagery with CSS:** SVG `mask-image` for brand shapes (capsule-shaped photos), `clip-path: ellipse()`
  that grows on hover; letters split into spans that roll on hover with a 20 to 40 ms stagger.
- **Magnetic hover on 3D:** raycast against the real geometry; each part's highlight decays on its own
  (exponential decay) instead of a tween per mesh.
- **Real text over the canvas:** headlines stay DOM text (SplitText keeps them accessible), readable over
  WebGL with `mix-blend-mode: difference` or a DOM scrim.
- **Separate phone choreography:** `gsap.matchMedia()` gives desktop and phone their own timelines instead of
  shared values squeezed down.
- **Sound is opt-in:** short sounds synthesised with the Web Audio API are tiny, but on a pharma site keep
  them off until the visitor turns them on.
- **Small vector interactions** (route maps, signatures drawn by scroll): SVG + GSAP or Lottie (free). Rive's
  runtime is free, but free Rive exports play a splash screen (section 20).

**Performance habits of the winners**
- Flat surfaces: almost no `box-shadow`, `filter`, `backdrop-filter` or large blurs; animate transforms only.
- Assets cut from over a gigabyte of source to under 10 MB by format choice, atlases and KTX2 (section 11).
- Budget phones get the same story at a lower tier (section 8), proved on a real mid-range Android.

**Low tier or no WebGL:** scrub a frame sequence instead of a live scene. Render 240 to 300 WebP frames (about
quality 80) from Blender or a video, draw them on a fixed canvas with cover fit, preload progressively and
interpolate toward the target frame. It reverses perfectly and is a strong poster-plus fallback.

**Where biotech winners lose points:** Bright Biotech won Site of the Day at 7.23 with only two colours
(deep green and lime) and story-led scrolling, but scored lowest on usability (6.66), accessibility (6.2) and
semantics (6.4). Design and creativity get a pharma site noticed; accessibility, headings, landmarks, alt text
and fast phones decide the Developer Award.

---

## 20. Free-to-use audit (licence and cost, checked 15 Dec 2026)

**Free for commercial use, no strings beyond keeping the licence notice:** three.js, React Three Fiber, drei,
@react-three/rapier, Rapier (Apache-2.0), postprocessing (Zlib), three-mesh-bvh, troika-three-text, OGL
(Unlicense), lenis, motion, gltf-transform, meshoptimizer, Draco and KTX-Software (Apache-2.0), gltfjsx,
detect-gpu, react-globe.gl, three-globe, cobe, Next.js, shadcn/ui, Radix, react-hook-form, zod, next-intl,
Uppy, html5-qrcode (Apache-2.0), Payload, Umami, Playwright, Lighthouse CI, lottie-web, Barba, Taxi (BSD),
Swup, the Rive runtimes (MIT), model-viewer (Apache-2.0), Blender (GPL; your models and renders are yours).
Fonts: Instrument Serif, Geist, Inter, Noto (all OFL); Fontshare fonts (free for commercial use; read each
font's licence). Assets: Poly Haven and ambientCG (CC0), Unsplash photos (Unsplash licence).

| Tool | Licence or plan | Verdict |
|---|---|---|
| GSAP + all plugins (SplitText, MorphSVG) | Free "standard no-charge" licence by Webflow, not open source | Free for any website. Barred only inside visual no-code animation builders that compete with Webflow; keep its notices |
| Vercel Hobby | Free, personal or non-commercial use only | Not for a company site. Use Netlify Free or Cloudflare Pages (commercial use allowed), or pay for Vercel Pro |
| Rive editor | Free plan exports play a Rive splash screen; paid from about $9 a seat a month | Use SVG + GSAP or Lottie instead, unless the client pays |
| Spline | Free plan watermarks web exports; runtime package has no open licence | Mock-ups only (already the rule) |
| Theatre.js | Core Apache-2.0; Studio AGPL-3.0; unmaintained since Aug 2024 | Optional; never ship Studio in the public bundle |
| Documenso, DocuSeal | AGPL-3.0 | Free to self-host unchanged. If you modify it and serve it, publish your changes, or use their paid cloud |
| Plausible (self-hosted) | AGPL-3.0 | Prefer Umami (MIT) |
| Supabase | Apache-2.0; hosted Free plan has limits and pauses idle projects | Free to build; production NPA with health data needs a paid plan in the right region, or self-hosting |
| Sanity | Studio MIT; hosted content store has a free tier with limits | Payload (MIT, self-hosted, no limits) is the zero-cost choice |
| Sentry | Self-hosted under a source-available licence; cloud has a small free tier | Free within limits; scrub health data either way |
| MCP for Blender (ahujasid) | GPL-3.0 | Free local tool; it does not affect the site's code |
| axe-core | MPL-2.0 | Free; only changes to its own files would need sharing |
| ClamAV | GPL-2.0 | Free; run it as a separate service, not linked into app code |
| @react-three/uikit | Custom licence | Read it before use |
| Sketchfab, CGTrader, TurboSquid models | Licence per model; many are NC or paid | Prefer your own Blender models; accept only CC0 or CC BY (credited) |
| motion-web skill (feitangyuan) | CC BY-NC 4.0 | Excluded: non-commercial |

Skills folded in here are MIT, Apache-2.0 or CC BY 4.0 (credited below). Prices change: recheck any paid line
before quoting it to a client.

---

## 21. Idea engine (generate lovely, original ideas)

Use it when asked for ideas, in the concept phase, and once per page in the craft pass. Good ideas come
from the company's own world, not from this month's showreels. Generate many, keep few.

**1. Harvest the raw material (20 items, real only).** Nouns, verbs, numbers and rituals from the
company's world: capsule cap and body, gelatin shade, blister foil, desiccant, batch and expiry codes,
the pharmacopoeia, a stability chamber at 30 °C and 75% RH, a cold-chain logger, customs stamps, shipping
routes, dossier modules (CTD 1 to 5), a prescription, a consent signature, the home city, the scripts of
the markets served. Each item needs a source: the brief, the client, a public page. No invented facts.

**2. Run the lenses.** Each lens gives two or three candidates from the harvest:
- **Literal verb:** do on screen what the product does (unscrew, pour, seal, peel, dissolve, verify, ship).
- **Data made physical:** markets as capsules in a tray, lead time as distance, batches as a strip of foil.
- **Document as object:** a dossier as a stack of sheets that fans out by module; a CDA that folds shut.
- **Borrowed rule:** let a real rule drive design (stability conditions set a colour shift; cold-chain
  limits draw a temperature line that becomes the section divider).
- **Reverse view:** tell the story from the patient's door back to the factory, or from the molecule out.
- **Invisible made visible:** the tests a batch passes, the hands a pack goes through, the time it travels.
- **Give the visitor a tool:** scan a pack, trace a batch, find the pathway for a country, see a sample
  dossier index. Tools beat brochures.
- **Scale shift:** zoom from a globe of routes into one pot, then into one capsule's granules.
- **Time as material:** scroll as shelf life, as a day of a shipment, as the steps of a request.
- **Gesture or ritual:** hold to break a tamper seal, drag a capsule into a tray to choose a path.
- **Constraint flip:** design the best no-WebGL version first (type, foil, print), then add 3D on top.
- **Small delight:** a 404 that is an empty blister cavity, a loader that counts capsules into a pot, a
  cursor that leaves a faint tablet-press mark, a footer stamped like a shipping carton.

**3. Diverge, then tag.** Write at least 12 candidates across at least 6 lenses. Tag each by size:
signature (one per site), section moment (two or three), micro delight (four to six), tool (one or two).

**4. Filter hard. Keep an idea only if it passes all seven:**
1. **Anchor:** it rests on a real fact about this company or product.
2. **Job:** it helps an audience do its job or know where it is, or it costs nothing in clarity.
3. **Honest and compliant:** no efficacy, safety or superiority claim; no promotion of a prescription
   medicine to the public; no patient story, before-and-after or urgency; no health data in the effect.
4. **Portable test failed:** it could not move to another company unchanged.
5. **Buildable:** fits the budgets in section 15, with a phone, reduced-motion and no-WebGL version.
6. **Not a known default:** nothing from the design floor's banned list in section 3.
7. **Free:** needs no paid tool or asset (section 20).

Lovely but wrong for pharma: games or streaks around taking medicine, cartoon pills that make treatment
look easy or fun, dosing chatbots, countdown offers, price comparisons, patient testimonials.

**5. Score and choose.** Rate the survivors 1 to 5 on delight, clarity and originality, and mark cost
S, M or L. Choose the set: the signature, two or three section moments, four to six micro delights, one or
two tools. Never two rich moments on one screen; each earns its place by doing a job. Put the rest in an
idea backlog with the reason each was held back.

**6. Write each chosen idea as a card:**
`Name / One line / Where / Anchor (fact and source) / How (technique and section of this file) /
Phone, reduced-motion and no-WebGL versions / Compliance check / Cost / Open question for the client`.

**7. Pitch, do not decide.** Present the set with one recommended pick and why, mark ideas that need
client facts or approval, and say which idea you would cut first. The client chooses.

---

## 22. Patient and clinician tools (web software inside the site)

A pharma site earns repeat visits when it does work for people, not only when it looks good. Build these
tools as calm, fast 2D web software that opens from the 3D site (a capsule door slides open into an app
panel), using the same tokens. Keep 3D out of the tool screens: clinicians and patients need speed and
clarity there. Every tool follows one rule: **it supports a qualified person's decision; it never diagnoses,
prescribes or changes a dose on its own.**

**Patient-facing (public, plain language, no login unless needed)**
- **Medicine information:** approved patient leaflet content, searchable, in the market's language, with
  MedlinePlus Connect or the local regulator's leaflet as the source. Answers quote and link the leaflet.
- **Reminders and refills:** dose times from the patient's own prescription, set by them; refill alerts
  before the pack runs out; Web Push and calendar files (free) first, SMS only if the client pays for it.
  A neutral blister-grid calendar (one cavity per dose) is fine; streaks, points and rewards are not.
- **Order tracking** for named-patient supply (reference plus one-time code, section 13).
- **Side-effect reporting** on every page and inside every tool, feeding pharmacovigilance with the four
  minimum fields (reporter, patient, product, event) and the company's timelines.
- **"When to see a doctor" guide** instead of a symptom checker: it explains warning signs from the approved
  label and points to care. It never names a likely disease or tells someone to stop or start a medicine.
- **AI support chat (optional):** answers only from approved, versioned content (leaflet, label, FAQ) with
  citations, says "I don't know" outside it, hands over to a person, and scans every message for adverse
  events and medical-information requests, which go to pharmacovigilance and medical information.
  No dosing or diagnosis advice. Model hosting is not free: an API costs money per message, and an
  open-weight model needs paid hosting, so price this with the client.

**Clinician-facing (behind an HCP gate)**
- **Named-patient eligibility helper:** rule-based checklist per country (pathway, documents, who may
  request) that pre-fills the request form. Shows each rule's source and review date.
- **Decision support panel:** for a product the doctor chooses, it shows label sections (indications,
  contraindications, interactions, dose adjustments), guideline links and the inputs used, so the doctor can
  check the basis of everything shown. Calculators (body surface area, creatinine clearance) show the
  formula, inputs and units next to the result.
- **Interaction lookup:** show the interaction sections of the official labels (DailyMed / openFDA) with
  citations. Free computed interaction engines no longer exist: NLM retired its interaction API on
  2 Jan 2024, and the complete datasets (for example DrugBank) are paid or non-commercial. Buy one only if
  the client pays, and name it.
- **EHR launch (later phase):** SMART on FHIR so the panel opens inside a hospital system with the patient's
  context, and CDS Hooks so it can offer cards at the moment of prescribing.

**Safe pattern (all tools)**
1. Intended use written down first: who uses it, for what, and what it does not do.
2. The human decides: show the basis (inputs, rule, source, date) so a clinician can verify it, never
   only a score or a verdict; nothing for time-critical decisions.
3. Content is approved and versioned through MLR and medical review; every answer cites its source.
4. Product-neutral where possible; on a manufacturer's site a tool about its own products can count as
   promotion, so keep patient tools informational and clinician tools behind the HCP gate.
5. Log every version of rules and content; test with clinicians before launch; monitor and fix.

**When it becomes a regulated medical device** (decide this before building, with Regulatory):
- **United States:** FDA's Clinical Decision Support Software guidance (final, January 2026) treats a
  function as non-device only if it meets all four criteria: it does not analyse medical images or signals,
  it displays or analyses medical information, it supports (not replaces) a health professional, and the
  professional can independently review the basis. Patient-facing diagnosis or treatment advice usually fails.
- **European Union:** under MDR Rule 11, software that gives information used for diagnostic or therapeutic
  decisions is at least class IIa and needs a notified body; reminders and leaflet search usually are not
  devices, a diagnosis aid usually is.
- **Bangladesh and other markets:** check DGDA's current rules on software as a medical device and each
  target market's rules before launch ⚠️.
- Design so the public site stays non-device: information, reminders, tracking, reporting. Put anything that
  analyses one patient's data for a clinical decision in the clinician tool, scoped to stay non-device, or
  plan for certification.

**Privacy:** health data is special-category data (GDPR-style laws, HIPAA in the US, and local laws such as
Bangladesh's data-protection rules ⚠️). Collect the minimum, keep reminders on the device where possible
(local storage plus Web Push), encrypt, use row-level security, set short retention, keep health data out of
analytics, logs, URLs and email bodies, and never send it to an AI model without a data-processing agreement
and the patient's consent.

**Free building blocks (licences checked 15 Dec 2026)**

| Need | Free option | Licence |
|---|---|---|
| Health data model | HL7 FHIR R4 resources (`@types/fhir` for TypeScript) | Free standard; MIT types |
| FHIR server | Medplum (self-hosted) or HAPI FHIR | Apache-2.0 |
| EHR launch | SMART on FHIR, `fhirclient` | Apache-2.0 |
| Prescribing-time cards | CDS Hooks spec and sandbox | Apache-2.0 |
| Computable rules | CQL with `cql-execution` and `cql-exec-fhir` | Apache-2.0 |
| Drug names and codes | RxNorm APIs (NLM) | Free, no licence for most APIs |
| Labels, recalls, adverse events | openFDA, DailyMed | CC0 / public |
| Patient-friendly info | MedlinePlus Connect | Free |
| Diagnosis codes | WHO ICD-11 API (free registration); SNOMED CT only where the country holds a licence ⚠️ | Free use, no modified copies |
| Lab codes | LOINC | Free licence |
| Reminders | Web Push, service worker, `.ics` calendar files | Web standards |
| Forms and validation | react-hook-form + zod | MIT |
| Not free or not suitable | DrugBank full data, commercial symptom checkers, SMS gateways, hosted LLM APIs | Paid; client decides |

---

## 23. Disease modules (breast health and sciatica as worked examples)

A disease module pairs an unbranded patient area with a clinician area for one condition. Keep it apart
from product pages, so awareness never reads as promotion, and have every word reviewed by a clinician and
MLR. Same pattern for any condition: **learn, check, record, remind, route to care** for patients;
**checklist, guideline, calculator, referral** for clinicians. Imaging AI is never built here (see below).

**Breast health**
- **Patient self-check guide:** the twelve commonly taught signs (thick area, dimple, nipple crust, pain or
  itch in one spot (usually with another sign), new fluid, skin sores, hard lump, "orange-peel" skin or rash,
  new shape or size, sunken nipple, growing vein, bump), each with a plain description and an original
  illustration, then one clear action: "Noticed a change? Book a doctor." No quiz score, no risk number.
- **Visual concept must be original.** The fruit-in-an-egg-carton card belongs to the charity Know Your
  Lemons (trademarked), and look-alike posters with guavas, oranges or pomegranates copy its trade dress.
  Either partner with or license from the charity, or design your own concept: for example clinical line
  drawings on an abstract outline, or the site's capsule tray opening twelve cavities, each holding a drawn
  sign. Never fruit in a carton, never their colours or wording.
- **Monthly reminder:** the person picks a day (commonly a few days after a period ends, or a fixed date);
  Web Push or a calendar file; the check log stays on the device.
- **Never ask for photos of the body.** No uploads of breast images, ever, on a public site.
- **Screening information:** when and how often mammograms are advised comes from the local national
  guideline for that country, quoted and dated, plus a finder for screening centres.
- **Clinician side:** guideline and BI-RADS reference with next steps, referral forms, and information about
  partner screening programmes.
- **Mammogram AI:** use only a reader that already holds clearance in the country of use (for example FDA
  clearance or a CE mark), running inside the clinic's radiology system (PACS, DICOM), with a radiologist
  confirming every result. The website explains the programme and books screening; it never takes or reads
  images. These readers are paid products; open research models are not cleared and stay out of care.

**Low back pain and sciatica**
- **Patient guide:** what sciatica is, what usually helps (staying active, guideline-based self-care), and
  warning signs that need urgent care the same day: new bladder or bowel problems, numbness in the saddle
  area, worsening leg weakness, or back pain with fever, cancer history or major injury. These sit at the top
  of every page in the module, not at the bottom.
- **Symptom diary:** back and leg pain (0 to 10), walking distance, sleep, medicines taken; stored on the
  device; exports a one-page PDF to show the doctor. It records, it does not interpret.
- **Exercise content:** only clinician-made videos, each with "stop if pain spreads or weakness appears".
- **Clinician side:** structured history and examination checklist (straight-leg raise, reflexes, strength,
  sensation), a red-flag screen that tells the clinician to act, guideline links, and a referral letter
  generator. Validated questionnaires (for example STarT Back, Oswestry Disability Index) are copyrighted:
  use them only with the owner's licence ⚠️.
- **Spine X-ray and MRI support (clinician only):** plug in an AI reader that already holds clearance in the
  country of use for spine images (for example fracture, alignment or disc findings), running inside the
  partner clinic's imaging system (PACS, DICOMweb). The radiologist reviews and signs every report; the
  clinician panel shows the signed report with the radiologist's name, never raw AI output. Imaging is the
  doctor's call: most back pain without warning signs needs no X-ray, and the site never suggests one.
- **Patient side of imaging:** when the doctor orders a scan, the patient books a partner imaging centre,
  reads preparation notes (remove metal, tell staff about pregnancy) and gets results through their doctor.
- **Teaching viewer (optional):** a radiology-education page can show anonymised spine images in OHIF Viewer
  or Cornerstone3D (both MIT) with dcmjs (MIT), labelled "for education, not for diagnosis". Use only image
  sets whose licence allows that use; many public research sets are non-commercial or need credentialed
  access ⚠️.

**Device and privacy check for each module:** the patient side stays informational (guide, reminder,
diary, routing) so it is not a device; a feature that analyses one person's answers to suggest a condition is
a device in the EU and usually in the US, so leave it out or certify it. Diaries and check logs stay on the
device unless the person chooses to share them.

---

## Sources and credits

Rules above are distilled and rewritten (not copied) from these sources, with changes to fit pharma sites.
Their licences apply to the original works:

- **Lenis skill** by darkroom.engineering, MIT: github.com/darkroomengineering/lenis (skills/lenis).
- **Hallmark** by Nutlope and the Hallmark contributors, MIT: github.com/Nutlope/hallmark (the Floor,
  ask-once, material inventory).
- **unslop** by Damir Sokolovsky (@heydamir), licensed CC BY 4.0: github.com/heydamir/unslop. Changes: the
  direction lines and the spacing, colour, icon, copy, type, layout, detail and motion passes were condensed
  and adapted for pharma; nothing here is endorsed by the author.
- **awwwards-skill** by Alessandro Boni (SandroHub013), MIT: github.com/SandroHub013/awwwards-skill
  (scoring, workflow, scroll, WebGL, anti-patterns, pre-flight).
- **webgl-animation-skills** by iart.ai, MIT: github.com/iart-ai/webgl-animation-skills (three.js animation,
  shaders, particles).
- **blender-skills** by the blender-skills contributors (arjun988), MIT: github.com/arjun988/blender-skills
  (physics-sim, materials, hard-surface, asset-optimization, export-pipeline).
- **blender-claude-skill** by Martin Rapčan, MIT: github.com/MartinRapcan/blender-claude-skill.
- **frontend-design** skill by Anthropic, Apache License 2.0: github.com/anthropics/skills
  (skills/frontend-design). Changes: condensed into sections 3 to 5.
- **awwwards** and **jury** skills by Julio (juliobsz), MIT: github.com/juliobsz/skills (three concepts from
  different territories, Concept Card and motion verb, one driver with an idle input, fresh-critic loop,
  hover and idle checks, "remove one accessory").
- **threejs-skills** by the Three.js Skills contributors (cesartevisual), MIT:
  github.com/cesartevisual/threejs-skills (compileAsync before reveal, r187 PMREM note, 3D accessibility).
- **scroll-video-website** by Grigor Musoyan, MIT: github.com/musoyangrigor/scroll-video-website-skill
  (frame-sequence scrubbing as the low tier).
- Techniques in section 19 are described in our own words from public write-ups, credited for reference:
  Codrops case studies "ZERO" (Sindhur Dutta, Jul 2026), "Shader.se's scroll-driven WebGPU pipeline"
  (Filip Kantedal, May 2026) and "The Architecture Behind Trionn" (Jul 2026); a YouTube code breakdown of the
  Lando Norris site by OFF+BRAND; Codegrid's YouTube tutorial on a Site of the Day product section; Bright
  Biotech's public Awwwards jury page (Lyon & Lyon).
- Capsule-pot technique, baked-pour pipeline, pivot and instancing rules, NPA and B2B flows: written for
  Beacon IMD's 3D pharma website brief (15 Dec 2026), proven in `website/3d-pharma-kit/`.
