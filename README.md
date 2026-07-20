# scp-mycelium-registry

**Shared anonymized threat-pattern snapshots for [SCP](https://github.com/ManintheCrowds/SCP) nodes.**

**What it does:** publishes immutable JSON registries of abstracted detector signatures.  
**Who it serves:** local SCP / agent operators who need shared “immune memory.”  
**Why it exists:** one node’s blocked injection class should help another node without shipping raw prompts or PII.

**Honest status:** multi-node federation is **not** live. Today this is **one publisher** of tagged snapshots. Schema, HTTPS fetch, Nostr discovery shape, and human-gated merge rules are real; independent issuers are the next climb.

```
███████╗ ██████╗██████╗     ███╗   ███╗██╗   ██╗ ██████╗███████╗██╗     ██╗██╗   ██╗███╗   ███╗
██╔════╝██╔════╝██╔══██╗    ████╗ ████║╚██╗ ██╔╝██╔════╝██╔════╝██║     ██║██║   ██║████╗ ████║
███████╗██║     ██████╔╝    ██╔████╔██║ ╚████╔╝ ██║     █████╗  ██║     ██║██║   ██║██╔████╔██║
╚════██║██║     ██╔═══╝     ██║╚██╔╝██║  ╚██╔╝  ██║     ██╔══╝  ██║     ██║██║   ██║██║╚██╔╝██║
███████║╚██████╗██║         ██║ ╚═╝ ██║   ██║   ╚██████╗███████╗███████╗██║╚██████╔╝██║ ╚═╝ ██║
╚══════╝ ╚═════╝╚═╝         ╚═╝     ╚═╝   ╚═╝    ╚═════╝╚══════╝╚══════╝╚═╝ ╚═════╝ ╚═╝     ╚═╝
```

Inspired by Brandon Quittem’s [Bitcoin is the Mycelium of Money](https://brandonquittem.com/bitcoin-is-the-mycelium-of-money/) and Paul Stamets’ fungal-network framing: route signal, compost hazard, share nutrients without central custody of host tissue.

---

## What this repo is (and is not)

| Is | Is not |
|----|--------|
| **Data only** — immutable `snapshots/vX.Y.Z/registry.json` | SCP tooling (lives in [SCP](https://github.com/ManintheCrowds/SCP)) |
| Canonical **tagged** snapshot host for v0 | The sole discovery plane (see Nostr below) |
| Abstracted `pattern_record` entries | A dump of jailbreak strings or live attack payloads |
| MIT-licensed shared intelligence | Auto-merge into anyone’s local registry |

**Specs:** [SCP_R2](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R2_REGISTRY_HOSTING.md) · [SCP_R1](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R1_THREAT_PATTERN_SCHEMA.md) · [SCP_R4](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R4_FETCH_REGISTRY.md) · [SCP_R6](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R6_PRIVACY_CONSENT.md)

**AI / model / API entry:** ordinary chat models cannot “just call” this registry. See **[docs/AI_SERVICE_ENTRY.md](docs/AI_SERVICE_ENTRY.md)** for barriers and the minimum safe access ladder (HTTPS read → typed adapter → consented contribute).

**Decentralization:** Nostr signed announcements + content-addressed HTTPS payloads. This repo is the **canonical tagged payload** for v0; discovery fans out across relays. Relays discover; they do not custody truth.

---

## Architecture

```
Local SCP node
  │
  ├─ Path A (canonical write) ──► Git PR → tag vX.Y.Z → snapshots/…
  │
  └─ Path B (discovery) ──► Nostr kind 30078 (issuer allowlist)
                              │
                              └─ HTTPS payload (hash / etag verified)
                                     │
                                     ▼
                              quarantine → human / policy merge
                                     │
                                     ▼
                              sovereign local scp_threat_registry
```

| Lane | Role | Does **not** mean |
|------|------|-------------------|
| **Nostr** | Discovery / low-stakes coordination | Authority to merge or rewrite tags |
| **Local human / policy** | Quarantine review; merge into *your* registry | That GitHub or a relay is your source of truth after merge |
| **Fedimint AuthModule** *(future)* | Scoped capability tokens | Shipped today |

Payment (e.g. L402) is **not** attestation. Agent keys are **audit identity**, not merge rights, until a capability mint exists.

---

## Canonical snapshot (v0.2.0 — published)

**Published:** 2026-07-11 · **55** patterns · tag `v0.2.0`

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/v0.2.0/snapshots/v0.2.0/registry.json
```

Latest pointer:

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/main/latest.json
```

Prior immutable bootstrap **v0.1.0** (68 patterns):

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/v0.1.0/snapshots/v0.1.0/registry.json
```

CI re-validates envelope, patterns, and canonical `etag` on every push. Tags and `snapshots/vX.Y.Z/` trees are **immutable**. Fixes ship as a new semver; `latest.json` moves forward. Never rewrite an existing tag.

---

## Fetch from an SCP node

Use `scp_fetch_registry` ([R4](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R4_FETCH_REGISTRY.md)) with the URL above and allowlist host `raw.githubusercontent.com`.

Imports land in **quarantine**. There is **no auto-merge**.

1. Read `latest.json` (or a Nostr announcement)
2. Fetch tagged `registry.json` over allowlisted HTTPS
3. Confirm `etag` / content hash
4. Quarantine → review → merge locally (or reject)

---

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) · [GOVERNANCE.md](GOVERNANCE.md).

- **Path A:** Git PR (canonical snapshot writes).
- **Path B:** Community publish via R3 `scp_contribute_pattern` when R6 consent passes. Tagged inclusion still needs Path A review.

Before `approve=true`: set `SCP_CONTRIBUTE_CONSENT=1` in the **operator** environment (not agent-default).

Never contribute: PII, raw prompts, credentials, or R1 deny-list keys (`raw_prompt`, `source_text`, …).

---

## Local agents

Agents may prepare candidates, run validators, and fetch announcements. Agents must **not** silently merge remote patterns or treat discovery as permission. Quarantine is an inbox of signed observations — not a live policy feed.

---

## Essays and design

- [Bitcoin Mycelium: Collective Defense for the Agent Age](https://github.com/ManintheCrowds/MiscRepos/blob/main/corpus/drafts/02-bitcoin-mycelium-defense.md)
- [Fungal Ecology of Bitcoin Defense](https://github.com/ManintheCrowds/MiscRepos/blob/main/corpus/drafts/05-fungal-ecology-of-bitcoin-defense.md)
- [SCP SaaS Mycelium design](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/plans/2026-03-12-scp-saas-mycelium-design.md)
- [ADR: Antigen decentralization substrate](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/agent/ADR_ANTIGEN_DECENTRALIZATION_SUBSTRATE.md)
- [AI service entry barriers](docs/AI_SERVICE_ENTRY.md)

---

## Security

Report via [SECURITY.md](SECURITY.md) — prefer [private vulnerability reporting](https://github.com/ManintheCrowds/scp-mycelium-registry/security/advisories/new). Do not open public issues for undisclosed harmful pattern content until maintainers acknowledge.

## License

MIT — see [LICENSE](LICENSE).
