# Legal CQA Compliance Pack

Applies to law firms, solo practitioners, legal consultancies, and legal services marketing. Use with [templates/CQA-CHECKLIST.md](../templates/CQA-CHECKLIST.md); this pack is an addendum, not a replacement.

## Part A addendum: pre-publish acceptance

- [ ] **No legal advice claims:** Copy does not present general information as advice for a specific matter, and does not tell the reader what they should do in their own case.
- [ ] **No outcome guarantees:** Zero promises of winning, settlement amounts, case durations, or specific legal results.
- [ ] **Jurisdiction disclaimer:** Every page states the governing jurisdiction and notes that content may not apply elsewhere.
- [ ] **Professional attribution:** Practice areas, admissions, and firm details match a verifiable firm or regulator source. No invented lawyers, credentials, or offices.
- [ ] **Statute and case citation:** Every legal rule, deadline, penalty, or filing requirement cites an official statute, regulation, or court source with title, section, jurisdiction, and access date.
- [ ] **Advertising compliance:** Copy follows the applicable legal advertising and solicitor conduct rules for the target jurisdiction, including any required labels such as "attorney advertising" or "informational only".
- [ ] **No solicitor-client relationship:** Copy makes clear that reading the page or sending a form does not create a solicitor-client relationship.
- [ ] **Confidentiality:** No client names, matter details, or testimonials appear without written consent and redaction.

## Part B addendum: zero-auth readback

- [ ] **Disclaimer visible:** The jurisdiction and no-advice disclaimer render in the live page body, not only in metadata or a collapsed element.
- [ ] **Attribution present:** The live page shows the firm or approved author, jurisdiction, and any required advertising label.
- [ ] **Citation links resolve:** Official statute and regulator links return `200 OK` or the cited content, and the live text still matches the approved citation.
- [ ] **No leaked matters:** The live page contains no unintended client names, private emails, phone numbers, or draft case details.

## Mandatory disclaimer block

Include a jurisdiction-specific block on every legal content page. Example placeholder:

> This page provides general information about the law in [Jurisdiction] and is not legal advice. Laws change and may not apply to your situation. Reading this page or contacting the firm does not create a solicitor-client relationship. Consult a qualified lawyer in [Jurisdiction] before acting.

## Reject triggers

- Any phrase such as "we guarantee", "you will win", or "always" applied to a legal outcome.
- A legal deadline, fee, or penalty with no official citation.
- A missing jurisdiction or missing no-advice disclaimer.
- An unverifiable lawyer credential, admission, or regulator number.
