# audit-seediq-quantum-cybernesis

Private defensive audit of the public claims in:

- D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo record [`22901503`](https://zenodo.org/records/22901503), DOI [`10.5281/zenodo.22901503`](https://doi.org/10.5281/zenodo.22901503), 65-page PDF.

**Status:** private three-wave audit completed 2026-12-27 — **72 issue files** (1 scope/boundary note; 1 merged duplicate Issue 036; **70 severity-counted active issues: 4 Critical, 11 Major, 28 Medium, 27 Minor**) plus **14 detailed reports**. The initial 12 reports contain 617 claim-row entries; the wave-2 report validates all 45 prior issues, triages 30 candidates, and promotes 12 new issues (046–057); the wave-3 report re-validates all 57 prior issues, triages 30 candidates, and promotes 15 new issues (058–072). **Overall:** no-go on treating the public deposit as established validation of its headline claims; proprietary methods respected and not requested. See [VALIDATED_ISSUE_REGISTER.md](VALIDATED_ISSUE_REGISTER.md), [COMPREHENSIVE_AUDIT.md](COMPREHENSIVE_AUDIT.md), and the [wave-2](audits/13-wave2-validation-discovery.md) and [wave-3](audits/14-wave3-validation-discovery.md) reports.

**Scope and proprietary boundary.** The authors state that the Seed IQ methods are proprietary and withheld. We respect that boundary and request no disclosure; [Issue 001](issues/001.md) records it. This audit examines what is publicly available: the deposited PDF, its internal consistency, its arithmetic and definitions, its citations, companion preprints and public supplements, publicly retrievable datasets and structures, and independently checkable mathematical claims. Claims that depend on undisclosed mechanisms are recorded as `[UNVERIFIED]`, not treated as false.

**Method.** CogSecSkills (Claim-Evidence Audit, Citation Integrity Review, Logical Coherence Review, Reproducibility Assessment, Statistical Validity Review, Measurement Validity Review, Evidence Grading, Source Credibility Evaluation, Red Team Review) applied to the complete 65-page text. Wave 2 added nine parallel independent validation/discovery slices, an adversarial candidate red team, and a separate severity-calibration pass. Wave 3 added three validation slices, four full-paper discovery slices, four specialist verification reports (public supplements, math/statistics/quantum, biology/chemistry/data, citations/provenance), four adversarial red-team passes, and a separate severity-calibration pass. See [METHODOLOGY.md](METHODOLOGY.md).

**Layout.**

- [`METHODOLOGY.md`](METHODOLOGY.md) — scope, evidence labels, severity rubric, methods, verification gates.
- [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) — normalized, triaged issue register (Critical/Major/Medium/Minor + merged duplicate).
- [`CLAIM_LEDGER.md`](CLAIM_LEDGER.md) — page-by-page inventory of substantive claims and dispositions.
- [`issues/`](issues/) — itemized issue files; `001` is the proprietary-methods boundary; `036` is a merged duplicate; `046–057` are wave-2 discoveries; `058–072` are wave-3 discoveries.
- [`audits/`](audits/) — section, citation, companion-paper, mathematical, biological, CogSec, and wave-2/wave-3 validation/discovery reports.
- [`checks/`](checks/) — offline checks reproducing arithmetic and public-data results.
- [`sources/zenodo-22901503/`](sources/zenodo-22901503/) — source metadata and checksums; the all-rights-reserved PDF is not redistributed here.

**Evidence labels.** `[OBSERVED]` directly in the source or retrieved primary record; `[DERIVED]` independent calculation or logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` requires unavailable material or disclosure.

**Third-party material.** The audited PDF is © 2026 AIX Global, Inc. and the authors, all rights reserved; it is not included in this repository. Audit notes and checks are original work of the auditor.
