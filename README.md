# scp-mycelium-registry

Shared anonymized threat-pattern registry for the [SCP](https://github.com/ManintheCrowds/SCP) mycelium network.

```
███████╗ ██████╗██████╗
██╔════╝██╔════╝██╔══██╗
███████╗██║     ██████╔╝
╚════██║██║     ██╔═══╝
███████║╚██████╗██║
╚══════╝ ╚═════╝╚═╝


███╗   ███╗██╗   ██╗ ██████╗███████╗██╗     ██╗██╗   ██╗███╗   ███╗
████╗ ████║╚██╗ ██╔╝██╔════╝██╔════╝██║     ██║██║   ██║████╗ ████║
██╔████╔██║ ╚████╔╝ ██║     █████╗  ██║     ██║██║   ██║██╔████╔██║
██║╚██╔╝██║  ╚██╔╝  ██║     ██╔══╝  ██║     ██║██║   ██║██║╚██╔╝██║
██║ ╚═╝ ██║   ██║   ╚██████╗███████╗███████╗██║╚██████╔╝██║ ╚═╝ ██║
╚═╝     ╚═╝   ╚═╝    ╚═════╝╚══════╝╚══════╝╚═╝ ╚═════╝ ╚═╝     ╚═╝
```

*SCP Mycelium Registry — shared threat-pattern snapshots*

Agents need an immune system. Prompt-level “please be careful” is not defense. This repo is the **mutualistic** layer: nodes exchange abstracted detector signatures — not raw prompts, not PII — so another node can block the same attack class without ever seeing the original content.

Inspired by Brandon Quittem’s [Bitcoin is the Mycelium of Money](https://brandonquittem.com/bitcoin-is-the-mycelium-of-money/) and Paul Stamets’ fungal-network framing: route signal, compost hazard, share nutrients without central custody of host tissue.

**Honest status:** the multi-node network is not live yet. Today this is effectively **one node** publishing a tagged snapshot. The schema, fetch path, Nostr discovery path, and human-gated merge rules are real. The federation of independent issuers is the next climb.

---

## What this repo is (and is not)

| Is | Is not |
|----|--------|
| **Data only** — immutable `snapshots/vX.Y.Z/registry.json` | SCP tooling (lives in [SCP](https://github.com/ManintheCrowds/SCP)) |
| Canonical **tagged** snapshot host for v0 | The sole discovery plane (see Nostr below) |
| Abstracted `pattern_record` entries | A dump of jailbreak strings or live attack payloads |
| MIT-licensed shared intelligence | Auto-merge into anyone’s local registry |

**Specs:** [SCP_R2_REGISTRY_HOSTING](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R2_REGISTRY_HOSTING.md) · [SCP_R1 schema](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R1_THREAT_PATTERN_SCHEMA.md) · [SCP_R4 fetch](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R4_FETCH_REGISTRY.md) · [SCP_R6 privacy/consent](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R6_PRIVACY_CONSENT.md)

**Decentralization ADR (primary discovery):** Nostr signed announcements + content-addressed HTTPS payloads supersede “one GitHub repo as the only hub.” This repository remains the **canonical tagged payload** for v0; discovery and issuer allowlisting are designed to fan out across relays.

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

**Two-lane authority (do not collapse these):**

| Lane | Role | Does **not** mean |
|------|------|-------------------|
| **Nostr** | Discovery / low-stakes coordination; signed announcements | Authority to merge, spend, or rewrite tags |
| **Local human / policy** | Quarantine review; merge into *your* registry | That a relay or GitHub is your source of truth after merge |
| **Fedimint AuthModule** *(future)* | BFT-issued capability tokens for high/critical actions | Shipped today — design target only |

Payment (e.g. L402 on a payload edge) is **not** attestation. Agent secp256k1 keys are **audit identity**, not contribute/merge rights, until a capability mint exists.

**Spore envelope (operator habit):** prefer *receipt before retrieval* — verify a signed Nostr announcement (issuer + content hash) when available, then fetch the immutable tagged HTTPS body. Relays discover; they do not custody truth.

---

## Canonical snapshot (v0.2.0 draft)

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/v0.2.0/snapshots/v0.2.0/registry.json
```

*(URL live after tag `v0.2.0` is published. Until then, use the tree on `main` under `snapshots/v0.2.0/`.)*

Latest pointer:

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/main/latest.json
```

**v0.2.0** (precision pass, SCP-MYC-PREC-1): **55** patterns — removed high-FP `hostile_ux` / ambiguous power-word tokens, merged bitcoin bucket mirrors into `bitcoin_inscription_override`, promoted credential/root-exfil patterns to `risk_tier: high`. Ledger: [mycelium-registry-precision-debt.md](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/adhoc/mycelium-registry-precision-debt.md).

Prior immutable bootstrap **v0.1.0** (68 patterns) remains at:

```
https://raw.githubusercontent.com/ManintheCrowds/scp-mycelium-registry/v0.1.0/snapshots/v0.1.0/registry.json
```

CI re-validates envelope, patterns, and canonical `etag` on every push. Git tags `vX.Y.Z` and their `snapshots/vX.Y.Z/` trees are **immutable**. Fixes ship as a new semver tag; `latest.json` on `main` moves forward. Never rewrite an existing tag.

---

## Fetch from an SCP node

Use `scp_fetch_registry` ([R4](https://github.com/ManintheCrowds/SCP/blob/main/docs/SCP_R4_FETCH_REGISTRY.md)) with the URL above and allowlist host `raw.githubusercontent.com`.

Imports land in **quarantine**. There is **no auto-merge**. Your local registry stays sovereign until you promote a candidate.

Antigen / Nostr import paths share the same posture: verify → quarantine → human gate.

Typical operator loop:

1. Read `latest.json` (or a Nostr announcement when Path B is in use)
2. Fetch the tagged `registry.json` over allowlisted HTTPS
3. Confirm `etag` / content hash
4. Quarantine → review → merge locally (or reject)

---

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). v0: maintainer review for tagged releases — [GOVERNANCE.md](GOVERNANCE.md).

- **Path A:** Git PR to this repo (canonical snapshot writes).
- **Path B:** Community direct publish is **OPEN** for anonymized patterns via R3 `scp_contribute_pattern` when R6 consent and anonymization gates pass. Discovery uses Nostr kind **30078**; issuer pubkey is documented in GOVERNANCE. Canonical inclusion in a tagged release still requires Path A review.

Before `approve=true`: set `SCP_CONTRIBUTE_CONSENT=1` in the **operator** environment (not agent-default).

Never contribute: PII, raw prompts, credentials, or R1 deny-list keys (`raw_prompt`, `source_text`, …).

PR checklist (short): new semver snapshot dir · `scp.registry_snapshot.v1` · validators green · `etag` recomputed · no deny-list keys · rationale for any FP-sensitive pattern.

---

## Local agents

SCP and this registry are built for **local-first** agents (e.g. a harness editor plus an async host such as OpenClaw). The agent may prepare candidates, run validators, and fetch announcements. The agent must **not** silently merge remote patterns or treat discovery as permission.

Quarantine is the product boundary between the network and your node. Think of it as an inbox of signed observations — not a live policy feed.

When Fedimint AuthModule (or an equivalent capability mint) exists, high-stakes contribute/announce actions should require a scoped, expiring capability. Until then, R6 env consent + human review are the gate.

---

## Essays and design (voice / deeper context)

- [Bitcoin Mycelium: Collective Defense for the Agent Age](https://github.com/ManintheCrowds/MiscRepos/blob/main/corpus/drafts/02-bitcoin-mycelium-defense.md)
- [Fungal Ecology of Bitcoin Defense](https://github.com/ManintheCrowds/MiscRepos/blob/main/corpus/drafts/05-fungal-ecology-of-bitcoin-defense.md) (mutualist / saprotroph / parasite)
- [SCP SaaS Mycelium design](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/plans/2026-03-12-scp-saas-mycelium-design.md)
- [ADR: Antigen decentralization substrate (Nostr + HTTPS)](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/agent/ADR_ANTIGEN_DECENTRALIZATION_SUBSTRATE.md)
- [Fedimint AuthModule design target](https://github.com/ManintheCrowds/MiscRepos/blob/main/docs/FEDIMINT_AUTHMODULE_DESIGN_TARGET.md) *(future capability authority — not implemented here)*

---

## Security

Report sensitive issues (patterns that exfiltrate data, malicious maintainer activity) via [SECURITY.md](SECURITY.md) — prefer [GitHub private vulnerability reporting](https://github.com/ManintheCrowds/scp-mycelium-registry/security/advisories/new) or the lead maintainer in [GOVERNANCE.md](GOVERNANCE.md). Do **not** open public issues for undisclosed harmful pattern content until maintainers acknowledge.

---

## License

MIT — see [LICENSE](LICENSE).
