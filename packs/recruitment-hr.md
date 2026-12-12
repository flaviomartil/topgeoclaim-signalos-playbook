# Recruitment and HR CQA Compliance Pack

Applies to recruitment agencies, staffing firms, executive search, and HR advisory services. Use with [templates/CQA-CHECKLIST.md](../templates/CQA-CHECKLIST.md); this pack is an addendum, not a replacement.

## Part A addendum: pre-publish acceptance

- [ ] **No unverified salary claims:** Every salary, rate, bonus, or market demand claim cites a named source, sample or methodology, geography, currency, and collection date. No invented ranges presented as fact.
- [ ] **No unverified fee claims:** Every placement, retainer, or service fee states the currency, billing basis, and what is included, and matches the firm's approved fee schedule.
- [ ] **No guaranteed outcomes:** Zero promises of placement, interview, visa approval, promotion, or hiring outcome.
- [ ] **Employment act compliance:** Copy follows the applicable employment, labour, and anti-discrimination law for the target jurisdiction, including rules on age, sex, race, religion, disability, and family status.
- [ ] **Job and employer accuracy:** Role titles, locations, requirements, and employer details match a live or approved brief. No ghost jobs or invented clients.
- [ ] **Candidate privacy:** No candidate names, CVs, contact details, or personal data appear without consent and redaction.
- [ ] **Worker classification:** Content does not misstate employee, contractor, or agency worker status or imply entitlements the engagement does not provide.
- [ ] **HR advice boundaries:** General HR content is labelled informational and does not replace advice on a specific employment matter.

## Part B addendum: zero-auth readback

- [ ] **Data vintage visible:** The live page shows the salary or market data source and collection date in the body.
- [ ] **Fee and scope visible:** The live page shows the approved fee basis and scope, or a link to the current fee terms.
- [ ] **Discriminatory content absent:** The live page contains no unintended age, sex, race, religion, disability, or family status restriction.
- [ ] **No leaked candidate data:** The live page and assets contain no unintended candidate names, CVs, or contact details.
- [ ] **Employer and role live:** Any linked job or employer page returns `200 OK` and still matches the approved role details.

## Mandatory notice block

Include a jurisdiction-specific notice on salary, fee, and HR content. Example placeholder:

> Salary and market figures are indicative for [Jurisdiction] as at [Collection Date] and depend on role, experience, and employer. Fees are stated in [Currency] and are not a quote until confirmed in writing. This page is general information, not legal or HR advice for a specific matter. Employment terms are governed by applicable law and the contract of engagement.

## Reject triggers

- A salary range with no source, geography, currency, or collection date.
- Any guarantee of placement, interview, visa, or hiring outcome.
- Discriminatory or unlawful employment criteria in a job description.
- A fee claim that does not match the approved fee schedule.
- A missing employment law jurisdiction or missing privacy handling for candidate data.
