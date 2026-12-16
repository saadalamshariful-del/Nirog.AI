---
name: pharma-access-health-tools
description: Pharma website flows and patient and clinician tools, companion to pharma-3d-website. Covers the named-patient access (NPA/GPSP) request flow, B2B export area, compliance guardrails, medicine information, dose reminders and refills, order tracking, side-effect reporting, a when-to-see-a-doctor guide, optional AI support chat, clinician decision support (CDSS), interaction lookup, SMART on FHIR and CDS Hooks, medical-device rules (FDA CDS, EU MDR Rule 11, DGDA), privacy, free building blocks, and disease modules (breast self-check and mammogram AI routing, low back pain and sciatica, spine X-ray and MRI support). Use when adding NPA or export flows, patient support, reminders, CDSS or condition modules to a pharma site.
license: Mixed. Written from public standards and guidance; design credits are in pharma-3d-website.
---

# Pharma access and health tools

Companion to the `pharma-3d-website` skill, which holds design, tokens, 3D, budgets (section 15) and the
licence audit (section 20). Section numbers here match that skill's original numbering.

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
