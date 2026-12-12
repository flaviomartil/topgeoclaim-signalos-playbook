# OpenBot Adapter

Reference configuration for wiring the SignalOS separation-of-powers topology into
OpenBot. Map each SignalOS seat to an OpenBot skill/workflow pair and connect them
through a shared handoff card store.

## Topology

```mermaid
flowchart LR
    A[Human Brief / Schedule] --> B[COS Dispatcher]
    B --> C[Content Producer]
    C --> D[Independent CQA Gate]
    D -->|PASS with SHA-256| E[Publisher]
    D -->|Reject with diff| B
    E --> F[Zero-Auth Readback]
    F --> G[live-verified ledger]
```

## Role mapping

| SignalOS seat | OpenBot mapping | Hard boundary |
|---|---|---|
| COS Dispatcher | `cos-dispatcher` skill: owns handoff cards, sets 1 owner, 1 done test, 1 deadline | Never writes content or publishes |
| Content Producer | `content-producer` skill: drafts pages, carousels, scripts, JSON-LD | Cannot self-approve or publish |
| Independent CQA | `cqa-gate` skill: SHA-256 hash lock, fact audit, brand isolation, zero-auth readback | Cannot edit drafts or publish |
| Publisher | `publisher` skill: publishes only CQA-approved artifacts, returns public URLs | Cannot publish without matching CQA PASS hash |
| Zero-Auth Readback | `readback` skill: unauthenticated HTTP fetch, HTTP 200 + body hash check | No cookies or login state |

## Reference configuration

```yaml
# openbot-signalos.yaml
version: "2.0"
framework: openbot
topology: signalos-separation-of-powers

seats:
  - id: cos-dispatcher
    skill: cos-dispatcher
    model:
      primary: "<YOUR_MODEL>"
      backups: ["<YOUR_MODEL>", "<YOUR_MODEL>", "<YOUR_MODEL>"]
    polling: 30m
    limitPolicy: skip
    outputs: [handoff_card]

  - id: content-producer
    skill: content-producer
    model:
      primary: "<YOUR_MODEL>"
      backups: ["<YOUR_MODEL>", "<YOUR_MODEL>"]
    polling: 30m
    limitPolicy: skip
    inputs: [handoff_card]
    outputs: [draft_artifact, sha256]

  - id: cqa-gate
    skill: cqa-gate
    model:
      primary: "<YOUR_MODEL>"
      backups: ["<YOUR_MODEL>", "<YOUR_MODEL>"]
    polling: 30m
    limitPolicy: skip
    inputs: [draft_artifact]
    outputs: [cqa_verdict, sha256_hash]

  - id: publisher
    skill: publisher
    model:
      primary: "<YOUR_MODEL>"
      backups: ["<YOUR_MODEL>", "<YOUR_MODEL>"]
    polling: 30m
    limitPolicy: skip
    inputs: [cqa_verdict]
    outputs: [public_url]

  - id: zero-auth-readback
    skill: readback
    model: http-fetch
    inputs: [public_url]
    outputs: [live_verified_entry]
```

Replace `${SIGNALOS_LLM_KEY}` style secrets from your own secret store. Never commit API keys.

## Cross-provider failover

Apply a backup-model chain to every operational seat above, replacing
`<YOUR_MODEL>` with your own model identifier. Reference chains:

- Primary seats: `<YOUR_MODEL>` -> `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Secondary seats: `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Tertiary seats: `<YOUR_MODEL>` -> `<YOUR_MODEL>`

## Zero-auth public readback

After the Publisher returns a public URL, the `readback` skill fetches that URL
without cookies or logged-in session state, confirms HTTP `200 OK`, canonical tag,
author/domain match, and body match against the CQA-approved SHA-256, then appends
a timestamped entry to `live-verified.md`.

## Adaptation notes

- OpenBot skill IDs and model names are placeholders; align them with your OpenBot
  runtime's registry.
- Keep one owner and one done test per handoff card, per the COS contract in
  `ARCHITECTURE.md`.
- Never stack patch overrides at the bottom of this file; edit in place and bump
  the version (`v2.1`, `v2.2`).
