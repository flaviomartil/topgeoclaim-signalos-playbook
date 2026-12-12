# LangGraph Adapter

Reference configuration for wiring the SignalOS separation-of-powers topology into
LangGraph. Each SignalOS seat is a StateGraph node; the CQA node branches on its
verdict, and the zero-auth readback node runs after publishing.

## Topology

```mermaid
flowchart LR
    A[Handoff Card In] --> B[cos_dispatcher node]
    B --> C[content_producer node]
    C --> D[cqa_gate node]
    D -->|PASS with SHA-256| E[publisher node]
    D -->|Reject with diff| B
    E --> F[zero_auth_readback node]
    F --> G[live-verified ledger]
```

## Role mapping

| SignalOS seat | LangGraph node | Hard boundary |
|---|---|---|
| COS Dispatcher | `cos_dispatcher` | Owns handoff cards; never writes or publishes |
| Content Producer | `content_producer` | Drafts artifacts; cannot self-approve or publish |
| Independent CQA | `cqa_gate` | SHA-256 hash lock + zero-auth readback; cannot edit drafts |
| Publisher | `publisher` | Publishes only CQA-signed artifacts |
| Zero-Auth Readback | `zero_auth_readback` | Unauthenticated HTTP fetch; no cookies or session |

## Reference graph

```python
# langgraph-signalos.py
from typing import TypedDict
from langgraph.graph import StateGraph, END

class SignalOSState(TypedDict, total=False):
    handoff_card: dict
    draft_artifact: str
    sha256: str
    cqa_verdict: str   # "PASS" or "REJECT"
    cqa_diff: str
    public_url: str
    live_verified: bool
    failover_chain: list
    attempt: int

def cos_dispatcher(state):
    # Open one handoff card: 1 owner, 1 done test, 1 deadline
    state["handoff_card"] = {"owner": "content_producer", "done_test": "cqa_pass", "status": "open"}
    return state

def content_producer(state):
    # Draft artifact; cannot publish or self-approve
    state["draft_artifact"] = "..."
    state["sha256"] = sha256_of(state["draft_artifact"])
    return state

def cqa_gate(state):
    # Independent review: hash lock, fact audit, brand isolation
    if passed(state):
        state["cqa_verdict"] = "PASS"
    else:
        state["cqa_verdict"] = "REJECT"
        state["cqa_diff"] = "line-level fixes"
    return state

def route_after_cqa(state):
    return "publisher" if state.get("cqa_verdict") == "PASS" else "cos_dispatcher"

def publisher(state):
    # Publish only CQA-approved artifacts; return public URL
    state["public_url"] = "https://example.com/..."
    return state

def zero_auth_readback(state):
    # Unauthenticated fetch: HTTP 200, canonical tag, body hash match
    ok = fetch_public(state["public_url"], cookies=None)
    state["live_verified"] = ok
    return state

def build_graph():
    graph = StateGraph(SignalOSState)
    graph.add_node("cos_dispatcher", cos_dispatcher)
    graph.add_node("content_producer", content_producer)
    graph.add_node("cqa_gate", cqa_gate)
    graph.add_node("publisher", publisher)
    graph.add_node("zero_auth_readback", zero_auth_readback)
    graph.set_entry_point("cos_dispatcher")
    graph.add_edge("cos_dispatcher", "content_producer")
    graph.add_edge("content_producer", "cqa_gate")
    graph.add_conditional_edges("cqa_gate", route_after_cqa)
    graph.add_edge("publisher", "zero_auth_readback")
    graph.add_edge("zero_auth_readback", END)
    return graph.compile()
```

Replace secrets with values from your own secret store. Never commit API keys.

## Cross-provider failover

Wrap each LLM-calling node with the seat's backup chain using generic placeholders.
Replace `<YOUR_MODEL>` with your own model identifier:

- Primary nodes: `<YOUR_MODEL>` -> `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Secondary nodes: `<YOUR_MODEL>` -> `<YOUR_MODEL>`
- Tertiary nodes: `<YOUR_MODEL>` -> `<YOUR_MODEL>`

Use a 30-minute polling cadence with `limitPolicy: skip` for any periodic intake
routine, and mark completed cards `CLOSED` / `SUPERSEDED` (never delete).

## Zero-auth public readback

`zero_auth_readback` fetches the Publisher's public URL without cookies or logged-in
session state, confirms HTTP `200 OK`, canonical tag, author/domain match, and body
match against the CQA-approved SHA-256, then appends a timestamped entry to
`live-verified.md`.

## Adaptation notes

- Node and state field names are skeletons; align them with your LangGraph version
  and checkpointer.
- Keep one owner and one done test per handoff card, per the COS contract in
  `ARCHITECTURE.md`.
- Never stack patch overrides at the bottom of this file; edit in place and bump
  the version (`v2.1`, `v2.2`).
