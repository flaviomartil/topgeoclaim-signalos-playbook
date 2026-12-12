<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/signalos-wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/signalos-wordmark-light.svg">
    <img alt="SignalOS — QA-Gated Multi-Agent GEO Engine by TopGEOClaim" src="assets/signalos-wordmark-light.svg" width="460">
  </picture>
</p>

# SignalOS Playbook

> **A QA-gated multi-agent operating system architecture that turns brand expertise into verified authority signals cited by Google and AI search engines.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Architecture: Multi-Agent](https://img.shields.io/badge/Architecture-11--Agent%20Pipeline-brightgreen.svg)](ARCHITECTURE.md)
[![Focus: GEO & AI Search](https://img.shields.io/badge/Focus-GEO%20%2F%20AEO%20%2F%20Search-orange.svg)](#why-signalos)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blueviolet.svg)](CONTRIBUTING.md)

---

## Why SignalOS?

Most AI marketing tools fail professional B2B brands for two opposite reasons:
1. **GEO monitoring dashboards** show you where you are invisible in ChatGPT, Perplexity, and Google AI Overviews, but leave all execution to manual teams.
2. **Generic AI content agents** generate high volume, but hallucinate facts, break brand voice, and publish unverified claims that regulated or high-trust businesses cannot risk.

**SignalOS** solves this with **separation of powers**: the agent that writes content can never approve it, the agent that approves it can never publish it, and nothing counts as "done" until an independent agent fetches the live public URL without cookies or login state and verifies the exact published text.

---

## System Architecture (11-Agent Separation of Powers)

```mermaid
flowchart LR
    A["Human Brief / Schedule / Inbound Signals"] --> B["COS (Dispatcher)<br/>Opens handoff card, sets owner & done test"]
    B --> C1["Content Desk (x2)<br/>Research, drafts, carousels, scripts"]
    B --> C2["CTO Desk<br/>Site structure, sitemap, llms.txt, JSON-LD"]
    C1 --> D["CQA (Independent Gate)<br/>Fact check, hash lock, min review time"]
    D -->|Reject with exact diff| B
    D -->|PASS with SHA-256| E["Publishing Desk (x2)<br/>Brand-isolated channel publishing"]
    E --> F["CQA Zero-Auth Readback<br/>Unauthenticated HTTP check -> live-verified ledger"]
    C2 --> F
    F --> G["ThinkTank (Strategy & Fleet QA)<br/>2h audits, AI visibility retests, weekly briefs"]
    G --> B
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full governance model, failure modes, and multi-provider failover design.

---

## Core Design Principles

| Pillar | What It Prevents | How SignalOS Enforces It |
|---|---|---|
| **Independent CQA Gate** | Hallucinations, unverified claims, rubber-stamping | Separate reviewer agent checks source links, SHA-256 content hash, and enforces a minimum review duration before issuing `PASS`. |
| **Zero-Auth Public Readback** | "Published" lies, draft-only URLs, broken links | After publishing, CQA fetches the live URL **without login/session cookies**, verifies HTTP 200 and body match, and logs it to `live-verified.md`. |
| **Strict Brand Isolation** | Cross-brand contamination, personal account leaks | Each brand has isolated context files, prohibited terms, and dedicated brand channels. Personal accounts are hard-blocked. |
| **Multi-Provider Auto-Failover** | Single-vendor rate limits halting production | Every operational seat runs a cross-provider backup model chain (e.g., Claude -> Gemini -> Codex) with `skip` limit policies on polling routines. |
| **Anti-Patch SOP Discipline** | Contradictory rules piling up over time | Rules live in a single canonical SOP edited in place with version bumps (`v2.0`, `v2.1`) rather than appending overriding footnotes. |
| **Human-in-the-Loop Red Lines** | Unauthorized spend, cold outreach, account risk | Payments, cold external messages, first-time OAuth/2FA logins, and asset deletions automatically stop and log to a single human approval queue. |

---

## What Is Included in This Open-Source Repo

```text
signalos-playbook/
├── README.md                        # Overview, architecture & principles
├── ARCHITECTURE.md                  # Deep dive: 11-agent roles, failover & anti-drift rules
├── CONTRIBUTING.md                  # How to contribute rubrics, scripts & vertical playbooks
├── LICENSE                          # MIT License
├── assets/
│   ├── signalos-mark.svg            # Square geometric signal mark
│   ├── signalos-wordmark-light.svg  # Light-mode README wordmark
│   └── signalos-wordmark-dark.svg   # Dark-mode README wordmark
└── templates/
    ├── SOP-TEMPLATE.md              # Fork-ready Multi-Agent GEO SOP (v2.0 structure)
    └── CQA-CHECKLIST.md             # Independent acceptance & zero-auth readback rubric
```

> **Open-Core Note:** This repository open-sources the complete **architecture, governance SOP, and QA verification standards** of SignalOS. Proprietary client datasets, vertical buyer-question pools, and live brand ledgers are intentionally kept private.

---

## Quick Start (Adapt SignalOS for Your Team)

1. **Fork this repo** and copy `templates/SOP-TEMPLATE.md` into your workspace.
2. **Define your Active Brands** and hard red lines (prohibited claims, pricing rules, personal account blocks).
3. **Wire at least 4 distinct roles** in your agent runtime (OpenBot, LangGraph, CrewAI, or custom):
   - **Dispatcher (COS)** — owns task cards and completion criteria.
   - **Producer (Content / CTO)** — drafts assets or technical PRs; cannot publish.
   - **Independent QA (CQA)** — verifies facts, hashes, and performs zero-auth public readback.
   - **Publisher** — publishes only CQA-signed artifacts.
4. **Configure cross-provider backup models** on every seat so a single API rate limit never cascades into failed jobs.
5. **Run a 14-day baseline** across 6 AI search engines (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overviews) before changing your SOP.

---

## Roadmap & Where You Can Contribute

We are actively looking for contributors in the GEO, SEO, and Multi-Agent Systems community:

- [ ] **Automated Zero-Auth Readback CLI** (Python / Node script to verify HTTP 200, canonical tag, JSON-LD `sameAs`, and text hash)
- [ ] **20-Question AI Visibility Retest Harness** (structured JSON/CSV rubric for weekly multi-LLM citation tracking)
- [ ] **Vertical Compliance Packs** (CQA guardrails for Legal, Medical/Clinics, Accounting/Tax, and B2B SaaS)
- [ ] **Framework Adapters** (reference configs for OpenBot, CrewAI, LangGraph, and AutoGen)

Check [CONTRIBUTING.md](CONTRIBUTING.md) or open an issue to jump in!

---

## License & Attribution

Released under the [MIT License](LICENSE).  
Architecture developed and battle-tested in production by **[TopGEOClaim](https://topgeoclaim.com/)** (Singapore) for QA-gated GEO & Managed Content Operations.
