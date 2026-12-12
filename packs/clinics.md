# Clinics CQA Compliance Pack

Applies to medical, dental, specialist, aesthetic, and wellness clinics. Use with [templates/CQA-CHECKLIST.md](../templates/CQA-CHECKLIST.md); this pack is an addendum, not a replacement.

## Part A addendum: pre-publish acceptance

- [ ] **No unverified clinical claims:** Every diagnosis, treatment, efficacy, safety, or outcome claim is supported by a named clinical guideline, peer-reviewed source, or regulator statement. No anecdotal claim is presented as evidence.
- [ ] **No cure or guarantee language:** Zero promises of cure, permanent results, painless procedures, or guaranteed outcomes.
- [ ] **Scope of practice:** Each service, procedure, and prescriber is within the clinic's licensed scope and matches a verifiable registration or accreditation source.
- [ ] **Clinician credentials:** Names, titles, specialties, and registration numbers match the relevant professional register. No invented clinicians or qualifications.
- [ ] **Local advertising compliance:** Copy follows the target jurisdiction's medical advertising and healthcare services rules, including required disclaimers, price transparency, and restrictions on testimonials or before-and-after images.
- [ ] **Patient consent and privacy:** Testimonials, images, and case notes have documented consent and are de-identified. No patient names, faces, records, or contact details without consent.
- [ ] **Emergency and eligibility notice:** Pages state that content is informational, not a diagnosis, and direct urgent symptoms to emergency services or a qualified clinician.
- [ ] **Medication and device claims:** Drug, device, and supplement claims cite approved indications, regulatory status, and jurisdiction. No off-label promotion.

## Part B addendum: zero-auth readback

- [ ] **Disclaimers visible:** The informational-only, eligibility, and emergency notices render in the live page body.
- [ ] **Registration visible:** The live page shows the clinic name, licensed clinician or registration details, and required advertising labels.
- [ ] **Consent artefacts removed:** No patient-identifying image, testimonial, or record appears in the live page source or assets.
- [ ] **Citation links resolve:** Guideline, regulator, and registration links return `200 OK` and still support the approved claim.

## Mandatory notice block

Include a local-compliance notice on every clinical content page. Example placeholder:

> This page is general health information for [Jurisdiction] and is not a diagnosis or treatment plan. Individual results vary. Always consult a licensed clinician about your own symptoms or condition. For urgent symptoms, contact local emergency services.

## Reject triggers

- Any cure, guarantee, or "risk-free" clinical claim without regulatory support.
- A treatment claim with no named clinical or regulator source.
- A before-and-after image or testimonial without documented consent and de-identification.
- A missing scope-of-practice, registration, or emergency notice.
