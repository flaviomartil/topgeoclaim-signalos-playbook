# Multi-Agent Framework Adapters

Reference configurations showing how to wire the SignalOS separation-of-powers topology
(Dispatcher -> Producer -> Independent CQA -> Publisher -> Zero-Auth Readback) into
popular multi-agent frameworks. Each adapter shows a generic backup-model chain
using `<YOUR_MODEL>` placeholders so single-vendor rate limits do not stall the pipeline.

## Included adapters

| Framework | File | What it maps |
|---|---|---|
| OpenBot | `adapters/openbot.md` | Agent roles to OpenBot skills/workflows |
| LangGraph | `adapters/langgraph.md` | SignalOS seats to LangGraph StateGraph nodes |
| CrewAI | `adapters/crewai.md` | SignalOS seats to CrewAI agents and tasks |
| AutoGen | `adapters/autogen.md` | SignalOS seats to AutoConversable agents and group chats |

## How to use

1. Pick the adapter file matching your framework.
2. Map each SignalOS seat to a framework component using the role table in that file.
3. Replace `${SIGNALOS_LLM_KEY}` and similar placeholders with values from your own secret store - never commit API keys.
4. Replace `<YOUR_MODEL>` placeholders with your own model identifiers and apply a backup-model chain to every operational seat so a single API rate limit never cascades into failed jobs.
5. Add a zero-auth public readback step after publishing, before any URL is logged to `live-verified.md`.

## Governance

These are reference skeletons, not production services. SignalOS keeps the complete architecture, governance SOP, and QA verification standards in `ARCHITECTURE.md`, `templates/SOP-TEMPLATE.md`, and `templates/CQA-CHECKLIST.md`. Adapt the skeletons to your own SOP version; do not stack patch overrides at the bottom of any file.
