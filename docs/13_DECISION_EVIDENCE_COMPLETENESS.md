# Decision Evidence Completeness Contract

**Status:** `decision-evidence-completeness-v1` ENGINEERING_VERIFIED; merged in PR #28.  
**Scope:** baseline → candidate migration-decision artifacts.  
**Provider calls:** none.  
**Spend:** $0.

## Purpose

InferenceLedger distinguishes **missing evidence** from **explicitly unavailable evidence**.
A decision artifact is not trustworthy merely because it contains a final decision string; it
must state enough evidence and provenance to reconstruct what was compared, what was known,
what was unavailable, and which claims remain unsupported.

This contract is deliberately narrower than production readiness. It answers:

> Does this decision bundle explicitly represent every evidence surface required to audit the
> decision, including fail-closed unknowns?

It does **not** answer:

- whether the candidate should ship;
- whether the workload represents a customer;
- whether cost evidence is provider-ledger or invoice truth;
- whether statistical power is sufficient;
- whether external validity is established;
- whether the product is commercially validated.

## Contract version

`decision-evidence-completeness-v1`

The contract has three presence states:

| State | Meaning |
| --- | --- |
| `present` | The required surface is explicitly represented and structurally usable. |
| `explicitly_unavailable` | The surface is explicitly known to be unavailable or insufficient, with fail-closed semantics. |
| `missing` | The required surface is absent, malformed, internally inconsistent, or unavailable without an explicit reason. |

The contract is **satisfied when no required surface is `missing`**.

`explicitly_unavailable` therefore satisfies the *representation* contract but cannot support
the underlying substantive claim. This distinction preserves the project invariant that
unknown cost, quality, statistics, provenance, or chronology must never be silently promoted
to evidence.

## Required surfaces

The v1 contract checks:

1. **Identity** — experiment id, workload classification, and final decision.
2. **Workload identity** — workload path, immutable hash, and item cardinality.
3. **Run definitions** — explicit baseline and candidate run ids.
4. **Runtime** — runtime facts, or an explicit empty/unavailable runtime surface.
5. **Execution accounting** — request, success, and failure counts that reconcile internally.
6. **Pairing** — matched-pair count, coverage, and ambiguity state.
7. **Quality** — trial/pass counts, including explicit empty quality coverage.
8. **Cost evidence** — baseline/candidate completeness flags, unknown-attempt counts, and totals.
9. **Route/cost reconciliation** — comparable and missing-route counts.
10. **Statistical evidence** — availability or an explicit unavailable reason.
11. **Change Gate** — final gate decision and check inventory, consistent with `final_decision`.
12. **Experiment provenance** — committed spec hash/SHA and committed-clean state.
13. **Pre-registration** — evidence class, reason, and Git chronology status.
14. **Claim boundaries** — explicit limitations and unsupported claims.

## Important semantics

### Completeness is not evidence strength

A report can satisfy this contract while still being `INCONCLUSIVE`.

Examples:

- complete cost provenance can still be execution-stack-reported rather than invoice evidence;
- complete statistical representation can explicitly report insufficient variation;
- complete pre-registration representation can explicitly state that Git-proven chronology is
  unavailable;
- complete quality representation can report zero accepted outcomes.

The contract prevents silent holes. It does not turn weak evidence into strong evidence.

### Internal contradictions fail closed

Some conditions are not merely unavailable; they make the representation internally
inconsistent. For example, if `change_gate_result.decision` disagrees with `final_decision`, the
`change_gate` surface is `missing` for contract purposes and the audit fails.

### Historical artifacts are immutable

This mission does not regenerate or relabel Mission 4, 5, 6B-OR, or 6C artifacts. The audit CLI
can be run against historical `decision.json` files, but its output is a **new post-hoc audit**.
Historical stored decisions remain authoritative for what those experiments concluded under
their frozen rules.

## CLI

The implementation provides:

```bash
python scripts/audit_decision_completeness.py \
  --decision-json benchmarks/reports/<experiment>/decision.json \
  --output /tmp/evidence-completeness.json
```

Exit semantics:

- `0` — contract satisfied; no required surface is silently missing.
- `2` — one or more required surfaces are missing or internally inconsistent.

The CLI performs no provider, account, model, or network calls.

## Product role

This addresses a remaining **evidence-packaging** gap identified in the progress tracker: a
reviewer should not need repository archaeology to discover that an evidence surface was absent.

The next strategic milestone remains comparative external decision-value validation, after only
the pilot-critical engineering required to make that study trustworthy. Broader infrastructure
is not justified by completeness alone.
