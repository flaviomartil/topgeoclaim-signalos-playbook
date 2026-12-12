# Multi-Agent GEO & Content SOP Template (v2.0)

> **Rule of Maintenance (No Patch Stacking):** Never append "Section 17 overrides Section 4" at the bottom of this file. Always edit the relevant section in place and bump the version number (`v2.1`, `v2.2`, etc.).

## 1. Mission & Active Brands
- **Objective:** Build verifiable search (Google/Bing) and AI citation visibility (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overviews) for active brands.
- **Active Brands:** `[Brand A]`, `[Brand B]`, `[Brand C]` (freeze all non-active brands; never mix brand assets or links).

## 2. Hard Red Lines & Human Approval Queue
- **Always stop and log to `human-actions.md`:** Spending money, cold outreach to prospects, first-time account sign-in / 2FA / SMS verification, deleting external assets, or claiming unverified legal/pricing facts.
- **Brand Isolation:** Never post from personal founder accounts; never mention Brand A on Brand B's public channels.

## 3. Three-Track Content Pipeline & Priority
1. **Weekly Intelligence Briefing:** LinkedIn Native Article + Owned Website Column (canonical authority).
2. **Daily LinkedIn PDF Carousel:** 5–8 visual slides, zero AI filler, actionable checklist on final slide.
3. **Daily Short-Form Video (30–60s):** One sharp buyer question answered with cited facts.
- **Capacity Priority Rule:** Quality over volume. If capacity is tight: `Weekly Briefing / Core Pages > Daily Carousel > Short Video`.

## 4. Independent CQA Gate
- Every draft must be reviewed by CQA against the original scope and exact file SHA-256 hash.
- Minimum review rigor enforced; rubber-stamping is rejected.
- No publishing without a matching `CQA PASS` verdict.
- After publishing, CQA performs a **zero-auth public readback** before logging the URL to `live-verified.md`.

## 5. Channel & Technical Hygiene
- Maintain clean `sitemap.xml`, `robots.txt`, `llms.txt`, and `Organization` JSON-LD with verified `sameAs` links (LinkedIn, Crunchbase, Google Business Profile, Clutch, GitHub).
- Keep Google Search Console and Bing Webmaster Tools synced for every active domain.

## 6. Measurement Loop
- **Weekly:** Check actual indexed pages in Google Search Console and Bing Webmaster Tools.
- **Weekly / Bi-Weekly:** Retest 20 buyer-intent prompts per brand across 6 AI engines and log citation/mention deltas.
- **Rule Freeze:** Let each SOP version run for at least 14 days on live data before making structural changes.