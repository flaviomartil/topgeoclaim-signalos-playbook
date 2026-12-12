# CrewAI Adapter

Reference configuration for wiring the SignalOS separation-of-powers topology into
CrewAI. Each SignalOS seat is a CrewAI agent with one dedicated task; the CQA task
controls whether the flow publishes or returns to dispatch.

## Topology

```mermaid
flowchart LR
    A[Handoff Card In] --> B[COS Dispatcher agent]
    B --> C[Content Producer agent]
    C --> D[CQA Gate agent]
    D -->|PASS with SHA-256| E[Publisher agent]
    D -->|Reject with diff| B
    E --> F[Zero-Auth Readback task]
    F --> G[live-verified ledger]
```

## Role mapping

| SignalOS seat | CrewAI agent/task | Hard boundary |
|---|---|---|
| COS Dispatcher | `cos_dispatcher` agent / `dispatch_handoff` task | Owns handoff cards; never writes or publishes |
| Content Producer | `content_producer` agent / `produce_draft` task | Drafts artifacts; cannot self-approve or publish |
| Independent CQA | `cqa_gate` agent / `cqa_review` task | SHA-256 hash lock; cannot edit drafts |
| Publisher | `publisher` agent / `publish_artifact` task | Publishes only CQA-signed artifacts |
| Zero-Auth Readback | `readback` agent / `verify_public_url` task | Unauthenticated HTTP fetch; no cookies or session |

## Reference configuration

```yaml
# agents.yaml
cos_dispatcher:
  role: COS Dispatcher
  goal: Open one handoff card with 1 owner, 1 done test, 1 deadline
  backstory: Single intake and dispatch point for SignalOS
  allow_delegation: false
  model: ${SIGNALOS_PRIMARY_MODEL}

content_producer:
  role: Content Producer
  goal: Draft the artifact scoped by the handoff card
  backstory: Researches and drafts pages, carousels, scripts, JSON-LD
  allow_delegation: false
  model: ${SIGNALOS_PRIMARY_MODEL}

cqa_gate:
  role: Independent CQA Gate
  goal: Verify SHA-256 hash lock, facts, and brand isolation
  backstory: Independent reviewer; cannot edit drafts or publish
  allow_delegation: false
  model: ${SIGNALOS_PRIMARY_MODEL}

publisher:
  role: Publisher
  goal: Publish only CQA-approved artifacts and return public URLs
  backstory: Brand-isolated channel publishing
  allow_delegation: false
  model: ${SIGNALOS_PRIMARY_MODEL}

readback:
  role: Zero-Auth Readback
  goal: Fetch the public URL unauthenticated and verify HTTP 200 and body hash
  backstory: Unauthenticated readback before ledger entry
  allow_delegation: false
  model: http-fetch
```

```yaml
# tasks.yaml
dispatch_handoff:
  description: Open a handoff card for the buyer brief; set owner, done test, deadline
  expected_output: A handoff card JSON with one owner and one done test
  agent: cos_dispatcher

produce_draft:
  description: Draft the artifact from the handoff card scope
  expected_output: Draft artifact plus its SHA-256 hash
  agent: content_producer

cqa_review:
  description: Review the draft against scope, hash lock, facts, brand isolation
  expected_output: PASS with SHA-256, or REJECT with line-level diff
  agent: cqa_gate

publish_artifact:
  description: Publish the CQA-approved artifact and return the public URL
  expected_output: Public URL of the published artifact
  agent: publisher

verify_public_url:
  description: Unauthenticated fetch of the public URL; confirm 200 and body match
  expected_output: live-verified ledger entry
  agent: readback
```

```python
# crew-signalos.py
from crewai import Crew, Process

crew = Crew(
    agents=[cos_dispatcher, content_producer, cqa_gate, publisher, readback],
    tasks=[dispatch_handoff, produce_draft, cqa_review, publish_artifact, verify_public_url],
    process=Process.sequential,
)
result = crew.kickoff(inputs={"brief": "..."})
```

Replace `${SIGNALOS_PRIMARY_MODEL}` from your own secret store. Never commit API keys.

## Cross-provider failover

Each agent's model declares a backup chain with generic placeholders. Replace
`<YOUR_MODEL>` with your own model identifier:

- Primary agents: `<YOUR_MODEL>` -> `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Secondary agents: `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Tertiary agents: `<YOUR_MODEL>` -> `<YOUR_MODEL>`

Use a 30-minute polling cadence with `limitPolicy: skip` for any periodic intake
routine, and mark completed cards `CLOSED` / `SUPERSEDED` (never delete).

## Zero-auth public readback

The `verify_public_url` task fetches the Publisher's public URL without cookies or
logged-in session state, confirms HTTP `200 OK`, canonical tag, author/domain match,
and body match against the CQA-approved SHA-256, then appends a timestamped entry to
`live-verified.md`.

## Adaptation notes

- Agent and task names are skeletons; align them with your CrewAI version.
- Keep one owner and one done test per handoff card, per the COS contract in
  `ARCHITECTURE.md`.
- Never stack patch overrides at the bottom of this file; edit in place and bump
  the version (`v2.1`, `v2.2`).
