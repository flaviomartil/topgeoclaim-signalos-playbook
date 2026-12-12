# Accounting and Tax CQA Compliance Pack

Applies to accounting, tax, audit, bookkeeping, and corporate secretarial services. Use with [templates/CQA-CHECKLIST.md](../templates/CQA-CHECKLIST.md); this pack is an addendum, not a replacement.

## Part A addendum: pre-publish acceptance

- [ ] **Official statute citation required:** Every tax rate, deadline, filing requirement, penalty, threshold, exemption, and corporate secretarial rule cites an official statute, regulation, or revenue authority guidance with title, section, jurisdiction, and access date.
- [ ] **No unsupported advice:** Copy does not present a general rule as advice for a specific taxpayer, entity, or filing position.
- [ ] **No outcome guarantees:** Zero promises of refunds, savings, audit outcomes, penalty waivers, or approval by a revenue authority.
- [ ] **Effective date and jurisdiction:** Every rule states the jurisdiction and the tax year or effective date it applies to, including any announced but not yet enacted changes.
- [ ] **Fee and scope transparency:** Pricing content states the currency, tax treatment, billing basis, and exclusions, and matches the firm's approved fee schedule.
- [ ] **Professional and firm credentials:** Licences, registrations, memberships, and corporate secretarial qualifications match a verifiable regulator or professional body source.
- [ ] **Corporate secretarial accuracy:** Company incorporation, director, shareholder, and filing statements match the applicable companies act or registry requirements.
- [ ] **Client confidentiality:** No client names, tax positions, filings, or financial data appear without written consent and redaction.

## Part B addendum: zero-auth readback

- [ ] **Citation and date visible:** The live page shows the statutory citation, jurisdiction, and effective date in the body, not only in metadata.
- [ ] **Disclaimer visible:** The informational-only and no-engagement notice renders in the live page body.
- [ ] **Authority links resolve:** Statute, regulator, and registry links return `200 OK` or the cited content, and the live text still matches the approved citation.
- [ ] **No leaked client data:** The live page and assets contain no unintended client names, tax identifiers, or financial records.

## Mandatory disclaimer block

Include a jurisdiction-specific block on every accounting or tax content page. Example placeholder:

> This page provides general information about [Jurisdiction] tax and corporate rules as at [Access Date] and is not professional advice. Rates, deadlines, and filing requirements change. Reading this page or contacting the firm does not create an engagement. Confirm your position with a qualified professional and the relevant authority.

## Reject triggers

- A tax rate, deadline, fee, or filing rule with no official statute or authority citation.
- Any guarantee of refund, savings, audit result, or regulatory approval.
- A missing jurisdiction or missing effective date.
- An unverifiable licence, registration, or professional membership.
