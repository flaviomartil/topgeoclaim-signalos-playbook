# AutoGen Adapter

Reference configuration for wiring the SignalOS separation-of-powers topology into
AutoGen. Each SignalOS seat is a `ConversableAgent`; AutoGen `config_list` provides
the cross-provider backup model chain per seat; the CQA agent gates publishing via a
nested-chat-style approval loop.

## Topology

```mermaid
flowchart LR
    A[Handoff Card In] --> B[cos_dispatcher agent]
    B --> C[content_producer agent]
    C --> D[cqa_gate agent]
    D -->|PASS with SHA-256| E[publisher agent]
    D -->|Reject with diff| B
    E --> F[zero_auth_readback agent]
    F --> G[live-verified ledger]
```

## Role mapping

| SignalOS seat | AutoGen agent | Hard boundary |
|---|---|---|
| COS Dispatcher | `cos_dispatcher` | Owns handoff cards; never writes or publishes |
| Content Producer | `content_producer` | Drafts artifacts; cannot self-approve or publish |
| Independent CQA | `cqa_gate` | SHA-256 hash lock + readback; cannot edit drafts |
| Publisher | `publisher` | Publishes only CQA-signed artifacts |
| Zero-Auth Readback | `zero_auth_readback` | Unauthenticated HTTP fetch; no cookies or session |

## Reference configuration

```python
# autogen-signalos.py
import autogen

# Cross-provider backup chains per seat (config_list = ordered model fallback)
MODEL_CHAINS = {
    "claude_primary": [
        {"model": "claude-3-opus", "api_key": "${ANTHROPIC_API_KEY}"},
        {"model": "gemini-1.5-pro", "api_key": "${GOOGLE_API_KEY}"},
        {"model": "codex", "api_key": "${OPENAI_API_KEY}"},
        {"model": "claude-haiku-3", "api_key": "${ANTHROPIC_API_KEY}"},
    ],
    "codex_primary": [
        {"model": "codex", "api_key": "${OPENAI_API_KEY}"},
        {"model": "claude-3-sonnet", "api_key": "${ANTHROPIC_API_KEY}"},
        {"model": "gemini-1.5-flash", "api_key": "${GOOGLE_API_KEY}"},
    ],
    "gemini_primary": [
        {"model": "gemini-1.5-pro", "api_key": "${GOOGLE_API_KEY}"},
        {"model": "claude-3-sonnet", "api_key": "${ANTHROPIC_API_KEY}"},
        {"model": "codex", "api_key": "${OPENAI_API_KEY}"},
    ],
}

cos_dispatcher = autogen.ConversableAgent(
    name="cos_dispatcher",
    system_message="Single intake and dispatch point. Open one handoff card with 1 owner, 1 done test, 1 deadline. Never write content or publish.",
    llm_config={"config_list": MODEL_CHAINS["claude_primary"], "timeout": 120},
    human_input_mode="NEVER",
)

content_producer = autogen.ConversableAgent(
    name="content_producer",
    system_message="Draft the artifact scoped by the handoff card. You cannot self-approve or publish.",
    llm_config={"config_list": MODEL_CHAINS["codex_primary"], "timeout": 120},
    human_input_mode="NEVER",
)

cqa_gate = autogen.ConversableAgent(
    name="cqa_gate",
    system_message="Independent reviewer. Verify SHA-256 hash lock, facts, and brand isolation. Issue PASS or REJECT with line-level diff. Never edit drafts or publish.",
    llm_config={"config_list": MODEL_CHAINS["claude_primary"], "timeout": 120},
    human_input_mode="NEVER",
)

publisher = autogen.ConversableAgent(
    name="publisher",
    system_message="Publish only CQA-approved artifacts to brand-isolated channels and return the public URL. Never publish without a matching CQA PASS hash.",
    llm_config={"config_list": MODEL_CHAINS["gemini_primary"], "timeout": 120},
    human_input_mode="NEVER",
)

zero_auth_readback = autogen.ConversableAgent(
    name="zero_auth_readback",
    system_message="Fetch the public URL without cookies or logged-in session state. Confirm HTTP 200, canonical tag, author/domain match, and body hash match before ledger entry.",
    llm_config={"config_list": [], "timeout": 120},  # HTTP fetch, not an LLM call
    human_input_mode="NEVER",
)

# Group chat orchestrated in the fixed order: dispatch -> produce -> CQA -> publish -> readback
groupchat = autogen.GroupChat(
    agents=[cos_dispatcher, content_producer, cqa_gate, publisher, zero_auth_readback],
    messages=[],
    max_rounds=12,
)
manager = autogen.GroupChatManager(groupchat=groupchat, llm_config={"config_list": MODEL_CHAINS["claude_primary"]})

# CQA gates publishing: on REJECT, return to cos_dispatcher; on PASS, continue to publisher.
# See cqa_gate_registered_handoff below.
```

Replace `${ANTHROPIC_API_KEY}`, `${GOOGLE_API_KEY}`, `${OPENAI_API_KEY}` from your own secret store. Never commit API keys.

## CQA approval loop (pattern)

Register a handoff from `cqa_gate` back to `cos_dispatcher` when the verdict is
`REJECT` with a line-level diff, and a handoff from `cqa_gate` to `publisher` when
the verdict is `PASS` with the SHA-256 hash. The publisher only acts on a CQA-signed
artifact.

## Cross-provider failover

Apply the shared failover pattern in `adapters/cross-provider-failover.md`. AutoGen
`config_list` is ordered: on `429 rate limit` or provider error, AutoGen retries the
next entry in the list. Reference chains:

- Claude-primary seats: Gemini -> Codex -> Claude Haiku
- Codex-primary seats: Claude -> Gemini
- Gemini-primary seats: Claude -> Codex

Use a 30-minute polling cadence with `limitPolicy: skip` for any periodic intake
routine, and mark completed cards `CLOSED` / `SUPERSEDED` (never delete).

## Zero-auth public readback

`zero_auth_readback` performs an unauthenticated HTTP fetch of the Publisher's
public URL (no cookies, no session), confirms HTTP `200 OK`, canonical tag,
author/domain match, and body match against the CQA-approved SHA-256, then appends
a timestamped entry to `live-verified.md`.

## Adaptation notes

- Agent names and system messages are skeletons; align them with your AutoGen
  version (AgentChat / v0.2+).
- Keep one owner and one done test per handoff card, per the COS contract in
  `ARCHITECTURE.md`.
- Never stack patch overrides at the bottom of this file; edit in place and bump
  the version (`v2.1`, `v2.2`).
