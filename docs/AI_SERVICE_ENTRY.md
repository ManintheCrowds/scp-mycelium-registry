# AI service entry — SCP Mycelium Registry

**Audience:** engineers wiring standard AI models / APIs so **agents** can service this registry safely.  
**Status:** design note (brainstorm → implementation backlog). Complements [README](../README.md), SCP R3/R4/R6, and frontier-ops seam design.

## Goal

Make the registry usable by AI workers without collapsing into “paste the JSON into ChatGPT” or silent auto-merge. The AI should **fetch, validate, propose, and stop at human/policy gates** — not become an unauthenticated write path.

## Barriers (why “just use the API” fails)

| Barrier | What breaks | Why it matters |
|---------|-------------|----------------|
| **Models lack tools by default** | A chat completion cannot GET `latest.json` or call MCP unless the host attaches tools | Entry requires a **tool host** (Cursor, OpenClaw, custom agent loop), not a bare model |
| **Discovery vs authority** | Nostr / GitHub URLs look like “source of truth” | Discovery is not merge permission; local registry stays sovereign |
| **Read vs contribute** | Same agent can fetch and also want to write | Contribute needs R6 consent + anonymization + maintainer/Path A review |
| **Schema negotiation** | Free-form LLM output invents keys / raw prompts | Wire format is `scp.registry_snapshot.v1` / `pattern_record` — validators reject freestyle |
| **Verification & quarantine** | Blind trust of HTTPS body | Must check `etag` / content hash, then quarantine before merge |
| **Raw content ban** | Models love to “help” by quoting jailbreaks | Interchange is **abstracted signatures only** — never `raw_prompt` / PII |
| **Provider policy / context** | Security-heavy aggregate context can trigger vendor blocks | Prefer hash-first summaries, scoped tool results, and local SCP before cloud models |
| **LLM normalize (deferred)** | Nondeterministic rewrite of patterns | SCP R3/R6: rule-only path is current; LLM normalize not specified for providers |

## Minimum safe access ladder

Implement in order. Do not skip a rung for “convenience.”

```mermaid
flowchart LR
  R1[Rung1 HTTPS JSON read]
  R2[Rung2 Typed adapter]
  R3[Rung3 Consented contribute]
  R1 --> R2 --> R3
```

### Rung 1 — Plain HTTPS / JSON read (any agent with HTTP)

1. GET [`latest.json`](https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/main/latest.json)
2. GET the tagged `registry_url`
3. Verify `etag` matches the body hash
4. Treat payload as **data** (contain / do not execute)
5. Hand to SCP quarantine tools — **no merge**

**Done when:** an agent can print version + pattern count + etag without writing local registry.

### Rung 2 — Typed MCP / OpenAPI adapter

Expose thin tools (or OpenAPI ops) that wrap Rung 1:

| Tool / op | Behavior |
|-----------|----------|
| `registry_pointer_get` | Fetch + parse `latest.json` |
| `registry_snapshot_fetch` | Fetch tagged snapshot; return metadata + size-capped excerpt |
| `registry_validate` | Run schema validators; return pass/fail + errors |
| `registry_quarantine_stage` | Stage verified snapshot into quarantine path |

**Seam rules (frontier-ops):** verifiable (validators), recoverable (quarantine / reject), observable (receipt: url, etag, timestamp). Bounded retries (e.g. 3), then escalate.

**Done when:** an agent with MCP can stage a quarantine candidate without merge rights.

### Rung 3 — Explicit operator-consented contribute

1. Operator sets `SCP_CONTRIBUTE_CONSENT=1` (never agent-default)
2. Agent prepares anonymized `pattern_record` (no deny-list keys)
3. Validate → optional Path B announce → Path A PR / maintainer review for tagged inclusion
4. Future: scoped capability token (Fedimint AuthModule) for high/critical actions

**Done when:** contribute requires a human-visible consent seam and never auto-publishes tags.

## What AI should not do

- Auto-merge remote patterns into local `scp_threat_registry`
- Treat payment, stars, or relay popularity as attestation
- Send raw prompts, session logs, or credentials to the network
- Present this GitHub repo as the only discovery plane once Nostr Path B is live
- Claim multi-node federation is live (it is not)

## Suggested first implementation slice

1. Documented curl/PowerShell Rung 1 smoke in SCP / harness docs  
2. MCP tools for pointer + fetch + validate + quarantine stage (Rung 2)  
3. Contribute path remains operator-gated (existing R3/R6); do not soft-open LLM normalize  

Track under harness pending: `SCP-SAAS1`, `SCP-MYC-PORT-1` (topics/homepage), and agent-native registry tooling — do not invent a parallel tracker.

## References

- [README](../README.md)
- [SCP_R3_CONTRIBUTE_FLOW](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R3_CONTRIBUTE_FLOW.md)
- [SCP_R4_FETCH_REGISTRY](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R4_FETCH_REGISTRY.md)
- [SCP_R6_PRIVACY_CONSENT](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R6_PRIVACY_CONSENT.md)
- [ADR antigen decentralization](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/agent/ADR_ANTIGEN_DECENTRALIZATION_SUBSTRATE.md)
- MiscRepos `frontier-ops-kb/operations/seam-design.md`
