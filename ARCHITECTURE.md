# SignalOS Architecture Deep Dive

This document explains how **SignalOS** structures an 11-agent autonomous growth pipeline so that high-trust B2B brands can run continuous GEO (Generative Engine Optimization) and multi-channel content operations without hallucinations or rule drift.

---

## 1. The 11-Seat Role Topology

| Layer | Seat(s) | Core Responsibility | Hard Boundary (Cannot Do) |
|---|---|---|---|
| **Strategy & Audit** | **ThinkTank** | Market/competitor research, decision memos, weekly topic packs, fleet quality audits | Cannot publish, contact clients, spend money, or make final approvals |
| **Dispatch** | **COS** | Single intake & dispatch point; opens handoff cards with 1 owner, 1 done test, and 1 deadline | Does not write content or publish |
| **Production** | **Content / Content-2** | Research, source-backed buyer answers, visual packs, Wiki-grade pages, weekly briefings | Cannot self-approve or publish |
| **Engineering** | **CTO** | Website pages, `sitemap.xml`, `llms.txt`, JSON-LD (`Organization`, `sameAs`, `FAQPage`), redirects | Cannot publish unverified marketing claims |
| **Independent QA** | **CQA** | Same-version SHA-256 verification, source audit, brand-isolation check, zero-auth public readback | Cannot edit drafts or publish |
| **Distribution** | **Publishing / Publishing-2** | Publishes CQA-approved artifacts to brand-owned channels and returns public URLs | Cannot publish anything without a matching CQA `PASS` hash |
| **Inbound Interfaces** | **X / WhatsApp / Telegram** | Captures human links, voice/text briefs, and quick commands into the COS queue | Cannot bypass COS or CQA for publishing |

---

## 2. Production Priority (Capacity Degrade Rule)

When QA or publishing capacity is tight, SignalOS never lowers quality. Instead, it enforces a strict priority order:

1. **Tier 1 (Highest):** Core Commercial Pages & Source-Backed Buyer Answers (with verified citations)
2. **Tier 2:** Channel-Adapted Visual Packs & Brand Authority Updates
3. **Tier 3:** Supplementary Long-Form & Community Assets

---

## 3. Ledger Hygiene & Anti-Drift Discipline

A common failure mode in multi-agent operations is **rule and state drift**: piling up ad-hoc patch notes or leaving stale tasks in active queues until agents contradict each other.

SignalOS prevents this with two rules:
1. **Single Canonical SOP:** Operational rules live in one canonical SOP edited in place with version bumps (`v2.0`, `v2.1`) rather than appending overriding footnotes.
2. **Immutable Handoff Ledger:** Completed or superseded handoff cards are marked `CLOSED` / `SUPERSEDED` (never silently deleted) so intake scans stay fast, deterministic, and auditable.

---

## 4. The Zero-Auth Public Readback Standard

"The publish button was clicked" is **not** proof of publication.

A deliverable is only registered in `live-verified.md` after CQA executes an **unauthenticated fetch** (no cookies, no browser session) against the public URL and confirms:
- HTTP status `200 OK`
- Expected brand author/domain
- Body content matches the CQA-approved SHA-256 version
- No accidental cross-brand mentions or broken canonical tags
