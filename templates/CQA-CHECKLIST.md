# Independent CQA Acceptance & Public Readback Checklist

Use this checklist before issuing `PASS` on any deliverable and before marking a published URL as `live-verified`.

## Part A: Pre-Publish Acceptance (Draft -> PASS)
- [ ] **Same-Version Hash Lock:** Record exact `SHA-256` of the reviewed artifact.
- [ ] **Scope Match:** Deliverable answers the exact buyer question and channel format specified on the handoff card.
- [ ] **Fact & Source Audit:** Every statistic, date, regulation, or price has a verified primary source; zero invented claims.
- [ ] **Brand Isolation:** Zero mentions of other internal brands, personal founder accounts, or unapproved pricing.
- [ ] **De-AI-ification:** Plain, specific, non-fluffy language; no generic AI clichés or empty hype.
- [ ] **Verdict:** Issue `PASS (SHA-256: <hash>)` to Publishing, or `REJECT` with exact line-level fixes back to COS.

## Part B: Post-Publish Zero-Auth Readback (Published -> Live-Verified)
- [ ] **Unauthenticated Fetch:** Request the public URL without cookies or logged-in session state.
- [ ] **HTTP & Canonical Check:** Confirm `200 OK` and valid canonical URL (not a draft preview or redirect loop).
- [ ] **Author & Channel Match:** Confirm the post is live on the exact target brand page/domain.
- [ ] **Content Integrity:** Confirm published text matches the CQA-approved version (no truncated copy or broken links).
- [ ] **Ledger Entry:** Append timestamped URL, brand, card ID, and verification evidence to `live-verified.md`.