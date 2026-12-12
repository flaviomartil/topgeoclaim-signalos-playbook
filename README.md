<p align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/signalos-wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/signalos-wordmark-light.svg">
    <img alt="SignalOS — QA-Gated Multi-Agent GEO Engine by TopGEOClaim" src="assets/signalos-wordmark-light.svg" width="460">
  </picture>
</p>

# SignalOS Playbook

> **A QA-gated multi-agent operating system architecture and zero-auth readback toolkit that turns brand expertise into verified authority signals cited by Google and AI search engines.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Self-Host: Free](https://img.shields.io/badge/Self--Host-Free%20%28MIT%29-success.svg)](#self-host-free-vs-managed-by-topgeoclaim)
[![Architecture: 11-Agent](https://img.shields.io/badge/Architecture-11--Agent%20Pipeline-brightgreen.svg)](ARCHITECTURE.md)
[![Managed Service: TopGEOClaim](https://img.shields.io/badge/Managed%20by-TopGEOClaim-4051A9.svg)](https://topgeoclaim.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blueviolet.svg)](CONTRIBUTING.md)

**Self-host free ($0, MIT) with your own models and stack — or let the creators at [TopGEOClaim](https://topgeoclaim.com/) run managed monthly SEO & GEO delivery for your business.**

---

## Try It in 5 Seconds (Zero-Dependency CLI)

Audit any public website's AI search readiness and zero-auth readback signals with pure Python 3 (zero `pip install` required):

```bash
git clone https://github.com/topgeoclaim/signalos-playbook.git
cd signalos-playbook
python tools/signalos_check.py https://topgeoclaim.com
```

Add `--json` for CI / CQA automation pipelines. Real output on `topgeoclaim.com`:

```text
====================================================================
 SignalOS Zero-Auth Readback & AI Readiness Audit
====================================================================
 Target     : https://topgeoclaim.com
 Title      : Managed SEO & GEO · TopGEOClaim
 Score      : 100 / 100
 SHA-256    : 609f82dcfb3407fb (1080 words)
--------------------------------------------------------------------
 [PASS] Zero-Auth HTTP 200                 (+20/20)  HTTP 200 -> https://topgeoclaim.com
 [PASS] Canonical Tag                      (+10/10)  https://topgeoclaim.com/
 [PASS] AI Crawlers Allowed (robots.txt)   (+20/20)  All major AI bots allowed
 [PASS] llms.txt Present                   (+15/15)  Found (21801 chars)
 [PASS] sitemap.xml Present                (+15/15)  Found /sitemap.xml (106 <loc> entries)
 [PASS] JSON-LD Structured Data            (+10/10)  Organization, Service
 [PASS] Entity sameAs Links                (+10/10)  2 authority link(s)
--------------------------------------------------------------------
 Entity sameAs links:
   - https://github.com/topgeoclaim
   - https://www.linkedin.com/company/topgeoclaim/
====================================================================
 Status: Strong technical AI search readiness.
```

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
    B --> C1["Content Desk (x2)<br/>Research, sourced answers, visual packs"]
    B --> C2["CTO Desk<br/>Site structure, sitemap, llms.txt, JSON-LD"]
    C1 --> D["CQA (Independent Gate)<br/>Fact check, hash lock, min review time"]
    D -->|Reject with exact diff| B
    D -->|PASS with SHA-256| E["Publishing Desk (x2)<br/>Brand-isolated channel publishing"]
    E --> F["CQA Zero-Auth Readback<br/>Unauthenticated HTTP check -> live-verified ledger"]
    C2 --> F
    F --> G["ThinkTank (Strategy & Audit)<br/>Market research, AI visibility audits, weekly briefs"]
    G --> B
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full governance model, role boundaries, and zero-auth readback design.

---

## Core Design Principles

| Pillar | What It Prevents | How SignalOS Enforces It |
|---|---|---|
| **Independent CQA Gate** | Hallucinations, unverified claims, rubber-stamping | Separate reviewer agent checks source links, SHA-256 content hash, and enforces a minimum review duration before issuing `PASS`. |
| **Zero-Auth Public Readback** | "Published" lies, draft-only URLs, broken links | After publishing, CQA fetches the live URL **without login/session cookies**, verifies HTTP 200 and body match, and logs it to `live-verified.md`. |
| **Strict Brand Isolation** | Cross-brand contamination, personal account leaks | Each brand has isolated context files, prohibited terms, and dedicated brand channels. Personal accounts are hard-blocked. |
| **Anti-Patch SOP Discipline** | Contradictory rules piling up over time | Rules live in a single canonical SOP edited in place with version bumps (`v2.0`, `v2.1`) rather than appending overriding footnotes. |
| **Human-in-the-Loop Red Lines** | Unauthorized spend, cold outreach, account risk | Payments, cold external messages, first-time OAuth/2FA logins, and asset deletions automatically stop and log to a single human approval queue. |

---

## Self-Host Free vs Managed by TopGEOClaim

SignalOS is open-core under the MIT License. You can deploy the entire methodology yourself for free, or hire our team for monthly managed SEO & GEO delivery.

| Capability | Self-Host Free (MIT · $0) | Managed by [TopGEOClaim](https://topgeoclaim.com/) |
|---|---|---|
| **Best For** | Developers, technical founders & in-house SEO/AI teams | B2B businesses that want source-backed monthly answers without running the workflow in-house |
| **Pricing & Scope** | Free (bring your own models & runtime) | From S$1,500 a month for two platforms. Minimum three months. Excludes GST. |
| **Architecture, SOP & CQA Rubric** | Included (`templates/`) | Operated by our team using the SignalOS workflow |
| **Zero-Auth Readback CLI** | Included (`tools/signalos_check.py`) | Public URL delivery verification included in monthly delivery records |
| **Monthly Deliverables** | DIY | 3 source-backed answers (350–600 words each), 3 visual packs (up to 4 slides each), and 1 batch revision |
| **Delivery Record & AI Wiki** | DIY | Monthly delivery report plus a private Client AI Wiki of approved answers and sources |
| **Additional Scope** | DIY | Extra platforms, website updates, crawl rechecks & separate AI answer tests quoted separately |
| **Your Role** | Full setup, prompting, QA & publishing | Verify business facts and approve monthly answers and visuals; we handle publishing |

> Want our team to handle monthly SEO & GEO delivery for your brand?  
> **[See a Live Diagnosis Sample](https://app.topgeoclaim.com/diagnosis-sample#result)** · **[View Monthly Pricing](https://topgeoclaim.com/pricing/#monthly-pricing)** · **[Contact TopGEOClaim](https://topgeoclaim.com/contact/)** · or email `support@topgeoclaim.com`.

---

## What Is Included in This Open-Source Repo

```text
signalos-playbook/
├── README.md                        # Overview, CLI quickstart, self-host vs managed
├── ARCHITECTURE.md                  # Deep dive: 11-agent roles, boundaries & anti-drift rules
├── CONTRIBUTING.md                  # How to contribute rubrics, scripts & vertical playbooks
├── LICENSE                          # MIT License
├── packs/                           # Vertical CQA guardrail addenda
│   ├── README.md                    # Pack index & applicability notes
│   ├── legal.md
│   ├── clinics.md
│   ├── accounting-tax.md
│   └── recruitment-hr.md
├── tools/
│   └── signalos_check.py            # Zero-dependency public readback & AI readiness CLI
├── assets/
│   ├── signalos-mark.svg            # Square geometric signal mark
│   ├── signalos-wordmark-light.svg  # Light-mode README wordmark
│   └── signalos-wordmark-dark.svg   # Dark-mode README wordmark
└── templates/
    ├── SOP-TEMPLATE.md              # Fork-ready Multi-Agent GEO SOP (v2.0 structure)
    └── CQA-CHECKLIST.md             # Independent acceptance & zero-auth readback rubric
```

---

## Quick Start (Self-Host SignalOS for Your Team)

1. **Run the baseline check** on your domain: `python tools/signalos_check.py https://yourdomain.com`.
2. **Fork this repo** and copy `templates/SOP-TEMPLATE.md` into your workspace.
3. **Define your Active Brands** and hard red lines (prohibited claims, pricing rules, personal account blocks).
4. **Wire at least 4 distinct roles** in your agent runtime (OpenBot, LangGraph, CrewAI, or custom):
   - **Dispatcher (COS)** — owns task cards and completion criteria.
   - **Producer (Content / CTO)** — drafts assets or technical PRs; cannot publish.
   - **Independent QA (CQA)** — verifies facts, hashes, and runs `signalos_check.py` for zero-auth readback.
   - **Publisher** — publishes only CQA-signed artifacts.
5. **Run a 14-day baseline** across major AI search engines (ChatGPT, Perplexity, Gemini, Claude, Copilot, Google AI Overviews) before changing your SOP.

---

## Roadmap & Where You Can Contribute

We are actively looking for contributors in the GEO, SEO, and Multi-Agent Systems community:

- [x] **Automated Zero-Auth Readback CLI** (`tools/signalos_check.py` — v1 live! PRs welcome for multi-URL batch mode & CSV/HTML export)
- [ ] **20-Question AI Visibility Retest Harness** (structured JSON/CSV rubric for weekly multi-LLM citation tracking)
- [x] **Vertical Compliance Packs** ([CQA guardrails](packs/README.md) for Legal, Medical/Clinics, Accounting/Tax, and Recruitment/HR)
- [ ] **Framework Adapters** (reference configs for OpenBot, CrewAI, LangGraph, and AutoGen)

Check [CONTRIBUTING.md](CONTRIBUTING.md) or open an issue to jump in!

---

## License & Attribution

Released under the [MIT License](LICENSE).  
Architecture developed and battle-tested in production by **[TopGEOClaim](https://topgeoclaim.com/)** (Singapore) for QA-gated GEO & Managed Content Operations.
