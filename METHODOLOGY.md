# Methodology

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27`
**Target:** Holt and Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence*, Zenodo record 22901503, 65 printed pages, all rights reserved.
**Boundary:** proprietary methods withheld by the authors; see [Issue 001](issues/001.md).

## 1. Question

Which claims in the deposited PDF are supported by the evidence offered, by the cited public sources, by independently reproducible calculation on public data, and by the paper's own definitions? Where the paper makes extraordinary claims that cannot be tested without the withheld implementation, record the limit without treating absence of access as proof of error.

## 2. Evidence model

| Label | Meaning |
| --- | --- |
| `[OBSERVED]` | Directly present in the rendered PDF, a retrieved primary source, or a public dataset/API snapshot. |
| `[DERIVED]` | Independent calculation or logical consequence of stated premises. |
| `[INFERENCE]` | Calibrated analytic judgment about significance or framing. |
| `[UNVERIFIED]` | Depends on inaccessible or withheld material; no conclusion of falsity. |

## 3. CogSecSkills methods applied

- `critical_review.claim_evidence_audit` — claim inventory and claim-to-evidence binding; overclaim and underclaim detection.
- `critical_review.citation_integrity_review` — reference existence, content match, and support for the specific in-text point.
- `critical_review.logical_coherence_review` — internal contradictions, equivocations, category errors.
- `critical_review.reproducibility_assessment` — availability of inputs, definitions, certificates, and independent reproduction paths.
- `critical_review.statistical_validity_review` — variance decomposition, train/test protocol, sample efficiency, completion effects, and uncertainty.
- `critical_review.measurement_validity_review` — whether reported quantities measure the construct named.
- `critical_review.red_team_review` — adversarial attack of findings and claims.
- `research_methods.evidence_grading` — evidence sufficiency and confidence.
- `cognitive_security.source_credibility_evaluation` and `osint_integrity.claim_provenance_verification` — provenance, same-author reliance, embedded instructions, and circulation claims.

## 4. Severity rubric

| Level | Definition |
| --- | --- |
| **Critical** | Invalidates a headline thesis/public claim or directly reverses a load-bearing source. |
| **Major** | Material load-bearing error or overstatement that substantially weakens a central claim; does not by itself invalidate the entire headline. |
| **Medium** | Local error or gap that weakens a claim without overturning it. |
| **Minor** | Metadata, typography, notation, isolated citation gap, or illustrative overstatement. |

## 5. Procedure

1. Ingest the full PDF, companions, public datasets, and cited sources; record checksums and access dates.
2. Inventory substantive claims by page and section.
3. Verify internal arithmetic, definitions, structural claims, and independently accessible datasets.
4. Verify every citation's existence and whether it says what the paper attributes to it.
5. Inspect companion preprints and cross-paper consistency.
6. Red-team every candidate finding; remove duplicates and false positives; normalize severity.
7. Publish itemized issues, validated register, claim ledger, and offline checks.

## 6. Limits

- Seed IQ governance, operators, certificates, and implementation details are withheld; many headline processes cannot be independently reconstructed.
- Some companion preprints are self-published, non-peer-reviewed, and one (`[38]`) has no locatable public identifier.
- Arc Prize replay internals and AIX implementation records (`[40]`) are not independently auditable beyond the public scorecard.
- Zenodo/ARC/GitHub pages change over time; snapshots in sources are dated.

## 7. Independence, automation, and corrections

This is an internal, AI-assisted multi-pass audit assembled with an orchestrator and parallel research/validation slices. “Independent validation” denotes a separate internal pass against primary sources, not external peer review or third-party replication. The repository owner is responsible for final judgment. Findings are dated and versioned; corrections, right-of-reply, and takedown requests are handled through the repository issue tracker or the contact in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Nine waves were run; live external updates are labeled and do not retroactively change what a source said at publication.

## 8. Public release and versioning

Version 0.9.0 (2026-12-27) is the first public release. Documentation and analysis are CC BY 4.0; original code in `checks/`, `tests/`, and `run.sh` is MIT; third-party material is excluded (see [`LICENSE`](LICENSE), [`PROVENANCE.md`](PROVENANCE.md), and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)). Releases are date-stamped in [`CHANGELOG.md`](CHANGELOG.md); no DOI is minted by this repository. Source snapshots are volatile and dated in `PROVENANCE.md`.
