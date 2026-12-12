# Cross-Provider Automatic Backup Model Failover

Shared SignalOS failover pattern referenced by every framework adapter. Apply it to
every operational seat so a single-vendor rate limit never stalls the pipeline.

## Failover rules

1. **30-minute polling cadence + `limitPolicy: skip`.** Periodic intake routines run
   every 30 minutes (not 10) and skip ticks during rate limits instead of queuing a
   backlog.
2. **Cross-provider backup chains (100% fleet coverage).** Every seat declares a
   primary model and an ordered backup chain. On a rate-limit or provider error, the
   seat automatically retries on the next provider in the chain.
3. **Ledger hygiene.** Completed or superseded handoff cards are marked `CLOSED` or
   `SUPERSEDED` (never deleted) so intake scans stay fast and deterministic.

## Reference backup chains

| Primary seat | Backup chain |
|---|---|
| Claude-primary | Gemini -> Codex -> Claude Haiku |
| Codex-primary | Claude -> Gemini |
| Gemini-primary | Claude -> Codex |

## Example configuration

```yaml
# failover-policy.yaml - shared across all SignalOS seats
seats:
  - id: cos-dispatcher
    primary: claude-3-opus
    backups:
      - gemini-1.5-pro
      - codex
      - claude-haiku-3
    polling: 30m
    limitPolicy: skip

  - id: content-producer
    primary: codex
    backups:
      - claude-3-sonnet
      - gemini-1.5-flash
    polling: 30m
    limitPolicy: skip

  - id: cqa-gate
    primary: claude-3-sonnet
    backups:
      - gemini-1.5-pro
      - codex
    polling: 30m
    limitPolicy: skip

  - id: publisher
    primary: gemini-1.5-pro
    backups:
      - claude-3-haiku
      - codex
    polling: 30m
    limitPolicy: skip

  - id: zero-auth-readback
    # Readback is an unauthenticated HTTP fetch, not an LLM call. No failover chain
    # required; on HTTP failure, retry with exponential backoff and log to ledger.
    primary: http-fetch
    backups: []
    polling: 30m
    limitPolicy: skip
```

## Implementation notes

- Failover is triggered on `429 rate limit`, `503 provider unavailable`, or
  connection errors, not on content rejection. Content rejection stays inside CQA.
- Each failover hop must be logged with seat ID, primary model, backup model, and
  timestamp so the ledger stays auditable.
- Never fail over to a personal account or a model outside the brand's approved
  provider list. Brand isolation is a hard boundary across all backups.
- The zero-auth readback step performs an unauthenticated fetch against the public
  URL and confirms HTTP 200, canonical tag, author/domain match, and body hash
  before the URL is logged to `live-verified.md`.
