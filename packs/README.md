# Vertical CQA Compliance Packs

These packs add industry-specific guardrails to [templates/CQA-CHECKLIST.md](../templates/CQA-CHECKLIST.md) for regulated and high-trust B2B verticals. They do not replace the base checklist.

## How to use a pack

1. Run Part A and Part B of the base CQA checklist first.
2. Apply the matching pack as additional required checks before issuing `PASS` or writing to `live-verified.md`.
3. Cite the pack ID on the handoff card so the reviewer and publisher use the same version.

## Available packs

- [Legal](legal.md): law firms, legal services, and attorney marketing.
- [Clinics](clinics.md): medical, dental, specialist, and wellness clinics.
- [Accounting and Tax](accounting-tax.md): accounting, tax, audit, and corporate secretarial services.
- [Recruitment and HR](recruitment-hr.md): recruitment agencies, staffing, and HR advisory services.

## Pack rules

- Keep claims tied to a named primary source, jurisdiction, and access date.
- Treat missing jurisdiction or missing source as a `REJECT`, not a warning.
- Never relax a base checklist item because a vertical pack passes.
- Fork the pack and add local rules where your market requires stricter disclosure.
