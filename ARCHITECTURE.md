# SignalOS Architecture Deep Dive

This document explains how **SignalOS** structures an 11-agent autonomous growth pipeline so that high-trust B2B brands can run continuous GEO (Generative Engine Optimization) and multi-channel content operations without hallucinations, rate-limit cascades, or rule drift.

---

## 1. The 11-Seat Role Topology

| Layer | Seat(s) | Core Responsibility | Hard Boundary (Cannot Do) |
|---|---|---|---|
| **Strategy & Audit** | **ThinkTank** | Market/competitor research, decision memos, weekly topic packs, 2-hour fleet QA | Cannot publish, contact clients, spend money, or make final approvals |
| **Dispatch** | **COS** | Single intake & dispatch point; opens handoff cards with 1 owner, 1 done test, and 1 deadline | Does not write content or publish |
| **Production** | **Content / Content-2** | Research, Wiki-grade pages, LinkedIn PDF carousels, YouTube Shorts scripts, weekly briefings | Cannot self-approve or publish |
| **Engineering** | **CTO** | Website pages, `sitemap.xml`, `llms.txt`, JSON-LD (`Organization`, `sameAs`, `FAQPage`), redirects | Cannot publish unverified marketing claims |
| **Independent QA** | **CQA** | Same-version SHA-256 verification, source audit, brand-isolation check, zero-auth public readback | Cannot edit drafts or publish |
| **Distribution** | **Publishing / Publishing-2** | Publishes CQA-approved artifacts to brand-owned channels and returns public URLs | Cannot publish anything without a matching CQA `PASS` hash |
| **Inbound Interfaces** | **X / WhatsApp / Telegram** | Captures human links, voice/text briefs, and quick commands into the COS queue | Cannot bypass COS or CQA for publishing |

---

## 2. Three-Track Production Priority (Capacity Degrade Rule)

When daily QA or publishing capacity is tight, SignalOS never lowers quality. Instead, it enforces a strict priority order:

1. **Tier 1 (Highest):** Weekly Intelligence Briefings (LinkedIn Article + Owned Website Column) & Core Commercial Pages
2. **Tier 2:** Daily De-AI-ified LinkedIn PDF Carousels (5–8 high-signal slides with actionable checklist)
3. **Tier 3:** Daily 30–60s Vertical Video / YouTube Shorts

---

## 3. Reliability & Multi-Provider Failover Pattern

A common failure mode in multi-agent fleets is **correlated provider outages**: putting the Dispatcher, QA, and Publisher on a single LLM account with a 10-minute polling loop causes rate-limit storms and dozens of failed jobs.

SignalOS prevents this with three rules:
1. **30-Minute Polling Cadence + `limitPolicy: skip`:** Periodic intake routines run every 30 minutes (not 10) and skip ticks during rate limits instead of queuing a backlog.
2. **Cross-Provider Backup Chains (100% Fleet Coverage):**
   - Claude-primary seats fail over to Gemini -> Codex -> Claude Haiku.
   - Codex-primary seats fail over to Claude -> Gemini.
   - Gemini-primary seats fail over to Claude -> Codex.
3. **Ledger Hygiene:** Completed or superseded handoff cards are marked `CLOSED` / `SUPERSEDED` (never deleted) so intake scans stay fast and deterministic.

---

## 4. The Zero-Auth Public Readback Standard

"The publish button was clicked" is **not** proof of publication.

A deliverable is only registered in `live-verified.md` after CQA executes an **unauthenticated fetch** (no cookies, no browser session) against the public URL and confirms:
- HTTP status `200 OK`
- Expected brand author/domain
- Body content matches the CQA-approved SHA-256 version
- No accidental cross-brand mentions or broken canonical tags