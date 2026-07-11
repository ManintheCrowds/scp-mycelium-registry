# Security Policy — scp-mycelium-registry

## Supported versions

| Version | Supported |
|---------|-----------|
| Latest tagged snapshot (`vX.Y.Z`) | Yes |
| `main` / `latest.json` pointer | Yes (pointer only; prefer tagged fetch) |
| Older tags | Best-effort; prefer upgrading to latest tag |

## How to report

1. Prefer **[GitHub private vulnerability reporting](https://github.com/ManintheCrowds/scp-mycelium-registry/security/advisories/new)** (Security Advisories).
2. Or contact the lead maintainer: [ManintheCrowds](https://github.com/ManintheCrowds).

Do **not** open a public issue for undisclosed harmful pattern content, maintainer compromise, or tag/etag integrity problems until maintainers acknowledge.

## In scope

- Malicious or PII-bearing patterns that slipped past deny-list / anonymization gates
- Compromised maintainer activity or forged release signals
- Tag rewrite / etag mismatch / supply-chain integrity of published snapshots
- Discovery-plane abuse that could trick nodes into fetching untrusted payloads

## Out of scope

- Generic LLM jailbreak tips filed as public issues
- Feature requests and ordinary FP tuning (use Path A PRs / precision-debt ledger)
- Local node merge policy (sovereign; not this repo’s authority)

## Response

Best-effort maintainer acknowledgment. Fixes ship as a **new semver tag** — existing tags are never rewritten.
