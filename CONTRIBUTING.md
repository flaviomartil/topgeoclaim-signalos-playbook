# Contributing to SignalOS Playbook

Thank you for your interest in contributing to **SignalOS Playbook**! We welcome practitioners, engineers, SEO/GEO specialists, and multi-agent builders.

## High-Value Ways to Contribute

1. **Verification & Readback Scripts (`/scripts`)**
   - Lightweight Python or Node.js CLI tools for zero-auth URL readback, JSON-LD `sameAs` validation, and `llms.txt` checks.
2. **AI Visibility Retest Rubrics (`/rubrics`)**
   - Clean templates for tracking 20–50 buyer prompts across ChatGPT, Perplexity, Gemini, Claude, Copilot, and Google AI Overviews.
3. **Vertical Compliance Packs (`/packs`)**
   - Domain-specific CQA guardrails for regulated industries (Legal, Healthcare/Clinics, Accounting/Tax, Recruitment, FinTech).
4. **Multi-Agent Framework Adapters (`/adapters`)**
   - Reference setups showing how to map the SignalOS 11-agent topology onto OpenBot, LangGraph, CrewAI, or AutoGen.

## Contribution Rules

- **No secrets or private client data:** Never include API keys, personal phone numbers, private emails, or unredacted client logs.
- **Keep it battle-tested:** Prefer patterns that have survived real production runs over theoretical diagrams.
- **Small, focused PRs:** One clear improvement per Pull Request with a concise description of the problem it solves.

## Good First Issues

- Add a Python script that validates `sitemap.xml` and `llms.txt` HTTP 200 status for a list of domains.
- Add a Markdown/HTML monthly client report generator from a sample `live-verified.csv`.
- Translate `README.md` or `templates/CQA-CHECKLIST.md` into Chinese, Japanese, or Spanish.