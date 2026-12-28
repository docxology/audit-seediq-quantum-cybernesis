# Wave-9 independent validation, discovery, and public-release readiness — audit-seediq-quantum-cybernesis

**Date:** 2026-12-27
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, DOI 10.5281/zenodo.22901503, 65 pp.
**Scope:** independent revalidation of all 140 prior issue files (001–140) plus fresh discovery across the 65-page paper, Appendices A–F, companions [1], [2], [3], [4], [36], public notebooks (Zenodo 20680917/20681133), Lean package (22226553), prior public audit (22243473), same-author follow-up *Game Over* (25309463, context only), references, live external updates, public data, and public-release hygiene.
**Boundary:** Seed IQ methods, operators, governance, certificates, internal splits, and private QPU records remain withheld and respected (Issue 001). No method reconstruction was attempted. All primary sources were frozen with checksums matching waves 1–8: main PDF MD5 `8c4d559012ec0d2ce721c14c4e415bc8`, SHA-256 `8f88aa67b72ae43864601ba33672419bfa8a63aae25b306ed3958c58ddabc137`; companion MD5s [1] `b33c8b7…`, [2] `72979cb9…`, [3] `6005a74c…`, [4] `7065810a…`, [36] `83efbe66…`; notebook MD5 `f7b9ceef…`; Lean v2 MD5 `99df5b03…`; GB1 CSV SHA-256 `14cfb23e…`; ARC JSON SHA-256 `1d367d8c…`.

## 1. Bottom line

- **All 140 prior issues were revalidated; none was retracted, upgraded, or merged into another existing issue.** One previous Major is downgraded: **Issue 005 Major → Medium**, after the post-publication Zaytsev–Bellec proof (arXiv:2611.29223, 22 Nov 2026) establishing the previously conjectured lower bound as exact. The historical overstatement remains.
- **Three new validated issues** were promoted: **141** (H₂ 90,000-shot per-run vs per-term unit conflict; Minor), **142** (selected coupling edges outside the named chemistry register; Minor), **143** (Lean/companion “kernel-checked” contextuality/superpolynomial overstatement; Minor).
- **46 discovery headings** were triaged: 3 promoted to Issues 141–143; 1 dropped (`W9-COMP1CHEM-02`); the remainder were merged as addenda/corrections/context or recorded as non-promoted (including the nine repository public-release hygiene candidates addressed by the public-release changes).
- **Important corrections to prior waves:** H₂O chemistry geometry is 0.9572 Å/**104.50°** (not 104.52°) — at that geometry the 3-orbital CAS matches printed −74.967318 to **0.180 µHa**, full FCI −75.012413103, CCSD −75.012296805, commit gap 45.1463 mHa, 3-det truncation 38.610 µHa above CAS; exact `N(10^6)=1,747,146` (not 1,747,145); Issue 137 two-qubit sign check confirms original Y₀Y₁ eigenvalue −1 (single-qubit sign cancels); Issue 121 constant-threshold intense set locator corrected; Issue 066 wave-4 “~10³⁰ zeros” correction withdrawn as mis-scoped.
- **Overall public-evidence verdict unchanged: no-go** on treating the deposit as established validation of its headline claims. The paper's valid conditional statistics/ARC/PDB checks do not support “surpassing AlphaFold,” “beyond classical reach,” fault-tolerant arbitrary-depth claims, or the companion-level chemistry/QEC/finance proof claims.
- **Public release:** version 0.9.0; repository visibility flipped to public after wave-9 integration; [`PROVENANCE.md`](../PROVENANCE.md), [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md), license/metadata/citation rewrite, local-path redactions, and independent/AI-assisted disclosure added.

## 2. Orchestration and method

Wave 9 ran twenty independent research/validation/discovery slices (four validation ranges covering 001–035, 036–070, 071–105, 106–140; companion [1] chemistry and QEC/architecture; companion [2]/[3]/[36]/Lean; companion [3] proofs and companion [4]/Game Over; public supplements; public-data reanalysis; citations/live updates; CogSec/governance; four fresh page-range discoveries; figure/table visual pass; prior-audit/appendix comparison; unresolved-source leads; public-release readiness). Every slice read primary artifacts directly and treated prior reports as claims.

Two adversarial red-team reports completed (**quantum chemistry/QEC/supplements** and **CogSec/Game Over/finance**). Four additional red-team dispatches (math/Lean, discovery/citations, corrections A/B) failed at the provider with an API credit/key limit; the orchestrator completed the remaining adjudication directly from primary files, including independent PySCF/NumPy recomputation of the H₂O geometry and 3-determinant truncation, direct verification of the arXiv:2611.29223 abstract, direct Lean source inspection, and direct cross-checks of the contested Issue 066 and chemistry values. Red-team outcomes are adopted where independently verified; no unverified agent claim was promoted.

## 3. Validation of Issues 001–140

**Verdicts:** 140 prior issue files revalidated; **0 RETRACT**, **0 UPGRADE**, **0 new MERGE_OR_DUPLICATE of existing issues** (036 remains the only merged duplicate, of 012); **1 DOWNGRADE (005)**; all other active issues retained severity with corrections/addenda. New issues 141–143 are additive.

### 3.1 Downgrade

- **Issue 005 — Major → Medium.** At publication (22 Sep 2026) 0.400695 was a proven lower bound with the exact supremum conjectured; the paper's “analytic ceiling” wording was an overstatement. Zaytsev–Bellec, arXiv:2611.29223 (22 Nov 2026), state they prove the conjecture and formalize it in Lean 4. The numerical ceiling is therefore now theorem, but the paper still supplies no attainment construction and the historical defect remains. The abstract was checked directly; the proof/Lean formalization was not independently verified. Counts: Major 14→13, Medium 56→57.

### 3.2 Corrections and addenda applied (selected; all in issue files)

- **Chemistry/active space:** H₂O geometry corrected from 104.52° to **104.50°** at 0.9572 Å (reproduces RHF −74.962934461, CAS −74.967317820, FCI −75.012413103, CCSD −75.012296805, CCSD−FCI 0.116298 mHa, commit gap 45.1463 mHa; 3-det truncation −74.967279210, 38.610 µHa above CAS); 5-orbital range −74.969001 to −75.011282; QWC counts order-dependent (101 insertion vs 103 coefficient-descending for stated H₂O; LiH 15 vs 13); LiH 5-orbital? Confirmed matching CAS; BeH₂/TS unchanged. Issues 086–088 updated inline + wave-9 notes.
- **Issue 066:** exact `N(10^6)=1,747,146` (bracket zeros 999999.793417127 and 1,000,000.584…), correcting wave-6/audit reports; Table 7 role swap and Appendix A wording clarified; wave-4 “should be ~10^30” correction withdrawn as mis-scoped. Core Table 7 mislabel/residual threshold stands.
- **Issue 076:** citation markers corrected (p.29:63, p.33:33/:45, p.35:38/:53, p.58:22); d=5 baseline 0.7556 > 0.5; MWPM/Bare Bell identical; “UF” undefined.
- **Issue 049:** 10-face 0.5588629 and drop-one-locus 0.5469666 reproduced; wave-8 HOLD resolved; no single convention across the two public datasets; five other landscapes remain uncited `[UNVERIFIED]`.
- **Issue 066/005/038/042:** live external updates (Zaytsev–Bellec; AIX→Inception Dynamics rename 22 Dec 2026; AMM online 7 Aug 2026/print 2 Jan 2027; Willow correction content-neutral).
- **Issue 078:** `S(0+)=−1`, `e^{iϑξ}` unimodular.
- **Issue 079/106/143:** λ_min>0⇒P≠NP invalid; §12 undefined s/α/γ; planted-parity Lemma 12.4 under-specified; Lean kernel-checked overstatement documented.
- **Issue 109/110/111/113/114/119/121/131/134/137:** Q-H2 hardware label; Figure 51 worst-run error; LiH Heron r3; BIS 250-day gloss; Table 6 nine rows/13-row composition; Pittsburgh Bell unmatched; constant-threshold intense set/[36] §3 locators; cell-55 code cell; fourth-processor locator; Y-basis two-qubit sign check (original result stands).
- **Other addenda:** 013 (YM 1/a), 017/021 (38/129 IDs; dataset/access contradictions), 022 (multiplicity wording), 037 (TS 35.682), 050 (README:147; rfl tautologies), 058/059/060/062/063 (notebook/table/QASM errata), 064 (p.54 locator), 073 (Willow correction), 081 (TS per-fold qualification), 085 (H₂ ±0.397937), 092 (Hodge p=2/cycles), 107 (locator), 131 (cell 55), 134 (locator), 137 (two-qubit sign check).

### 3.3 Recomputations and primary checks

- **H₂O geometry:** PySCF 2.11/CCSD/full FCI/CAS(4e,3o) at 0.9572 Å/104.50° reproduces printed RHF and CAS to 0.18 µHa; 104.52° does not (7.284 µHa); stated 0.958 Å/104.5° gives CAS 131.8 µHa below printed. 3-determinant truncation value verified as the normalized 3-determinant projection (−74.967279210); its lowest-subspace eigenvalue is slightly lower (−74.967279695).
- **Other chemistry:** LiH CAS 9.22×10⁻¹¹ Ha; BeH₂ eq 2.31 nHa; full CCSD gaps 0.0105/0.1163/0.3997 mHa; H₂ 57.50–58.08 mHa below true FCI; 3-orbital CAS matches for all three; QWC counts reproduce with ordering caveat.
- **GB1/ARC/PDB:** raw ANOVA fractions 0.185603/0.429308/0.308366/0.076723, ≥3 0.385089, Box–Cox 0.472441/0.266872/0.116495/0.144191, FWAA 8.76196565571, ARC 25/183/6,921/112.3474/17,135, PDB RMSDs 9.21045 Å (KaiB) and 7.1307 Å (AdK) all reproduced; contact turnover and Table 22 r reproduced.
- **Math/Lean:** 4 signed length-11 discrepancy sequences (2 up to sign), 0 length-12, 32 nonempty states; H14 STO-6G −7.584390822328 vs printed −7.5844683993 (77.577 µHa below FCI); H12 control matches; BeH₂ TS spin-sector/JW contradiction (62 terms, 0/62 odd parity, H[54,57]=0) confirmed; public Lean package counts/prints and `pvsop` declarations inspected; no Lean toolchain build run.
- **Citations/live:** 43 refs exist/cited; [38]/[40] unlocatable; 24 DOI-bearing refs resolve; no retractions except content-neutral Willow correction; OpenAlex target citations 0; arXiv:2611.29223 verified; AIX→Inception Dynamics owner announcement noted.

## 4. New issues 141–143

| Issue | Severity | Finding |
|---|---|---|
| [141](../issues/141.md) | Minor | Companion [1] gives H₂ shots as ≈90,000 per run (Table 5/29, §9.3/§19.5) and as 90,000 per per-Pauli-term circuit (Table 15 footer/§13.4); σ=3×10⁻³ only follows from 90,000 per term, while per-run distribution gives σ=7.45–8.16×10⁻³. |
| [142](../issues/142.md) | Minor | “Selected coupling edges” include 2/5 edges outside the named 6-qubit register (1/3 for 4-qubit) in LiH/H₂O/BeH₂ records, while §13.12/Table 19 say each lane is dispatched on its own coupling edge. |
| [143](../issues/143.md) | Minor | Companion [3]/Lean comments call `pvsnp_theta_gap_strict` a kernel-checked `ϑ(C5)=√5>2=α(C5)` inequality, but Lean proves only `2<√5`; `pvsnp_size_superpoly` is a generic real-analysis fact and is not used by `P_neq_NP_of_proof_lower_bound`, whose `hlb` remains an explicit hypothesis. |

### 4.1 Candidate dispositions (46 headings)

- **Promoted:** `W9-COMP1QEC-01`→141; `W9-COMP1QEC-02`→142; `W9-COMP2LEAN-02`→143.
- **Merged/addenda to existing issues:** `W9-COMP1CHEM-01`→085; `-03`→111; `-04`→037; `W9-PUBDATA-01`→110; `W9-SUPP-01/02`→063; `W9-COMP2LEAN-01`→121; `-03`→079/106; `W9-COMP3-01`→078; `-02`→013; `-03`→092; `-04/-05`→106; `-06`→121; `W9-COMP4-01`→089; `-02`→021; `-03`→101; `-GO-01`→043 (context); `-GO-02`→042/038; `W9-COG-01/-07`→017; `-02`→003; `-03`→004; `-04`→070; `-05`→067; `-06`→067/088; `W9-PRIOR-01/-02`→050; `-03`→022; `W9-VALID4-01`→139; `-02`→126; `W9-CIT-01`→005; `-02`→042; `-04`→038; `W9-DISC4-01`→029 context; `-02`→008/038; `W9-CIT-03` context only.
- **Dropped/non-promoted:** `W9-COMP1CHEM-02` (BeH₂ informal “mean” wording); `W9-DISC1-01`–`05` (non-promoted editorial/qualification items); `W9-DISC4` context only.
- **Context-only follow-up:** `Game Over` candidates were not promoted into target issues; they are recorded in the wave-9 source reports and, where directly relevant, as context addenda (003, 004, 017, 021, 042, 043, 067, 070, 089, 101). They do not change target severity counts.
- **Public-release hygiene (W9-PUBREL-01–09):** addressed by this release (public metadata, PROVENANCE/THIRD_PARTY_NOTICES, license, path redactions, version 0.9.0, independence disclosure, README sections, .gitignore/cache cleanup, quotation policy). Not paper issues.

## 5. Public-release changes

- Visibility: private → **public** (owner authorization in the task); branch `main`.
- Added `PROVENANCE.md`, `THIRD_PARTY_NOTICES.md`; expanded `README.md`, `METHODOLOGY.md`, `LICENSE`, `CITATION.cff`, `codemeta.json`, `pyproject.toml`, `sources/public-data.md`, `sources/zenodo-22901503/README.md`.
- Removed self-identifying “private” metadata; version 0.9.0; license split CC BY 4.0 (docs/analysis) + MIT (checks/tests/run.sh); full MIT text included.
- Redacted machine-local absolute paths and third-party author-local username strings in audit/issue text; no secrets/credentials or PDFs/extractions were present.
- Added public-release verification section to `docs/verification.md`; updated counts/indexes to nine-wave/143 files; bumped `.gitignore`.

## 6. Limits and access

- Seed IQ internals, private QPU records, certificates, and proprietary thresholds remain `[UNVERIFIED]` and were not requested/reconstructed.
- The full 214-line QEC QASM, full 22-run QPU/portfolio records, full 300/10⁸-prior Riemann data, Lean toolchain build, exact BeH₂ TS geometry/active orbitals, and five Figure 33 landscapes remain unavailable.
- [38] FeMoCo and [40] ARC timing/implementation still lack public locators.
- Four red-team API dispatches failed on provider credit/key limits; their adjudication was completed directly by the orchestrator as documented above.
- No repository checks/tests/lint/formatters/git were run by subagents; final gates were run by the orchestrator against the integrated tree.
