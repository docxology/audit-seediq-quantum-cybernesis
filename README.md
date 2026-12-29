# audit-seediq-quantum-cybernesis

Public claim audit of the public claims in:

- D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo record [`22901503`](https://zenodo.org/records/22901503), DOI [`10.5281/zenodo.22901503`](https://doi.org/10.5281/zenodo.22901503), 65-page PDF, all rights reserved.

**Status:** public eleven-wave audit completed 2026-12-28 — **149 issue files** (1 scope/boundary note Issue 001; 1 merged duplicate Issue 036; **147 severity-counted active issues: 4 Critical, 13 Major, 58 Medium, 72 Minor**; **148 active files including 001**) plus **22 detailed reports**. The initial 12 reports contain 617 claim-row entries; waves 2–11 re-validate all prior findings, add companion/supplement/public-data checks and adversarial red-team passes, and add Issues 046–149. The overall public-evidence verdict remains **no-go on treating the deposit as established validation of its headline claims**.

**Scope and proprietary boundary.** The authors state that the Seed IQ methods are proprietary and withheld. We respect that boundary and request no disclosure; [Issue 001](issues/001.md) records it. This audit examines what is publicly available: the deposited PDF, its internal consistency, its arithmetic and definitions, its citations, companion preprints and public supplements, publicly retrievable datasets and structures, and independently checkable mathematical claims. Claims that depend on undisclosed mechanisms are recorded as `[UNVERIFIED]`, not treated as false. This is an internal, AI-assisted multi-pass analysis, not external peer review and not legal advice; see [METHODOLOGY.md](METHODOLOGY.md).

**Layout.**

- [`PROVENANCE.md`](PROVENANCE.md) — source inventory, checksums, rights, retrieval dates, and quotation policy.
- [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) — third-party rights, attribution, and correction/takedown contact.
- [`METHODOLOGY.md`](METHODOLOGY.md) — scope, evidence labels, severity rubric, methods, independence, corrections, verification gates.
- [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) — normalized, triaged issue register (Critical/Major/Medium/Minor + merged duplicate).
- [`CLAIM_LEDGER.md`](CLAIM_LEDGER.md) — page-by-page inventory of substantive claims and dispositions.
- [`issues/`](issues/) — itemized issue files; `001` is the proprietary-methods boundary; `036` is a merged duplicate; `046–057` are wave-2 discoveries; `058–072` wave-3; `073–084` wave-4; `085–102` wave-5; `103–116` wave-6; `117–131` wave-7; `132–140` wave-8; `141–143` wave-9; `144–145` wave-10; `146–149` wave-11. **GitHub Issues #1–#149 mirror these files**; #36 is closed as a duplicate of #12.
- [`audits/`](audits/) — section, citation, companion-paper, mathematical, biological, CogSec, and wave-2 through wave-11 validation/discovery reports.
- [`checks/`](checks/) — offline checks reproducing arithmetic and public-data results.
- [`sources/zenodo-22901503/`](sources/zenodo-22901503/) — source metadata and checksums; the all-rights-reserved PDF is not redistributed here.
- [`sources/public-data.md`](sources/public-data.md) — public datasets and external sources used by checks.
- [`docs/documentation-index.md`](docs/documentation-index.md) — complete document map.

**Evidence labels.** `[OBSERVED]` directly in the source or retrieved primary record; `[DERIVED]` independent calculation or logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` requires unavailable material or disclosure.

**License.** Audit notes, documentation, and original analysis are licensed under CC BY 4.0. Original code in `checks/`, `tests/`, and `run.sh` is licensed under the MIT License. Third-party PDFs, metadata, quotations, and datasets are not covered; see [LICENSE](LICENSE) and [PROVENANCE.md](PROVENANCE.md).

**Citation.** Cite this audit using [`CITATION.cff`](CITATION.cff). See the [changelog](CHANGELOG.md) for published versions and the [methods note](docs/manuscript/README.md) for the evidence labels. The audited paper is cited separately; this repository is not the paper.

**Independence, corrections, and contact.** This is an internal, AI-assisted multi-pass audit; “independent” waves are separate internal validation slices, not third-party peer reviewers. Corrections and right-of-reply requests: open an issue at [`docxology/audit-seediq-quantum-cybernesis`](https://github.com/docxology/audit-seediq-quantum-cybernesis) or contact the repository owner. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for rights/takedown contact.

**Third-party material.** The audited PDF is © 2026 AIX Global, Inc. and the authors, all rights reserved; it is not included in this repository. Audit notes and checks are original work of the auditor.
