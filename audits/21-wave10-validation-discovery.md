# Wave-10 independent validation and discovery — audit-seediq-quantum-cybernesis

**Date:** 2026-12-27
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, DOI 10.5281/zenodo.22901503, 65 pp.
**Scope:** tenth-wave revalidation of all 143 prior issue files (001–143) plus fresh discovery across the main paper, companions [1], [2], [3], [4], [36], public notebook/Lean package, references/live updates, and prior public audit. Repository was already public (version 0.9.0) during this pass.
**Boundary:** proprietary Seed IQ methods, operators, governance, certificates, internal splits, and private QPU records were not requested or reconstructed (Issue 001). All sources were frozen with checksums matching waves 1–9; the frozen notebook contains 37 executed cells with outputs and 75 cells total (both notebook copies SHA-256 `d75044abee407b557f3acf447a20f540a6ec079818a189f7cce4552cebed3222`).

## 1. Bottom line

- **All 143 prior issues were revalidated against primary sources.** No retractions, downgrades, upgrades, or new merges of existing issues. The wave-9 downgrade of Issue 005 and the wave-9 new issues 141–143 were independently checked and retained.
- **Two new validated issues** were promoted (both **Minor**): **144** (companion [2] Figure 6(b) “QPE: no molecular hardware result at any n” contradicted by companion [1]’s own Quantinuum H₂-2 QPE record) and **145** (companion [3] Appendix C QASM uses `if (mc == 2)` on a shared 2-bit register, dropping the $109 lane correction when both lanes herald 1).
- **Eight discovery candidate headings** were triaged: 2 promoted to 144–145; 5 merged as addenda (135, 082, 106 ×2, 066); 1 already covered (083); an open binomial-glyph question was checked on rendered pages 30/42 and **discarded** (the PDF prints `C(n,k)(q-1)^k` and `C(L,k)(q-1)^k` correctly; flattened text extraction was the artifact).
- **Wave-9 artifact corrections:** Issue 137 line in report 20 corrected (single-qubit `−Y` cancels to `+Y⊗Y`; rotated Y₀Y₁ eigenvalue −1); Issue 066 bracket ordinate corrected to 999,999.793417127; Issue 142 nine-lane/four-qubit wording corrected; Issue 101 severity header normalized to Minor; Issue 008 5JYT tag wording aligned to PDB DBREF/SEQADV (tag `YKDDDDK` 100–106, native D99); check-script labels changed to smooth `N̄(10^6)`/`N̄(10^30)`.
- **Overall public-evidence verdict unchanged: no-go** on treating the deposit as established validation of its headline claims.
- **Version:** 0.10.0. **Register:** 145 total issue files, 144 active files including 001, **143 severity-counted active issues** (4 Critical, 13 Major, 57 Medium, 69 Minor), 1 merged duplicate, 21 detailed reports.

## 2. Method

Six read-only wave-10 slices ran in parallel: validation of 001–050, 051–100, 101–143; independent verification of wave-9 corrections and Issues 141–143; discovery in main/[1]/[2]; discovery in [3]/[4]/[36]/Lean/notebook/citations/prior audit. Every candidate was duplicate-checked against `issues/` and wave-9 reports, then the orchestrator verified the load-bearing primary quotes/arithmetic directly. The orchestrator rechecked the contested notebook-output claim: both notebook copies contain 37 executed cells with outputs (e.g. cells 39/41/45/47/49/56/57/62/69), contradicting a scout claim that outputs were absent; that claim was rejected. Similarly, a scout claim that Issue 083’s 15-dp zeros have three slips was rejected after direct `mpmath` rounding: true 15-dp values are 14.134725141734694 / 21.022039638771555 / 25.010857580145689 / 30.424876125859513 / 32.935061587739190, so four printed slips (t1, t2, t4, t5) — matching the existing Issue 083 addendum.

## 3. Validation of Issues 001–143

- **No retractions, upgrades, downgrades, or new merges.**
- 001–050: 49 CONFIRMED, 1 CONFIRMED_WITH_CORRECTION (008; tag/native-D99 wording aligned; Major retained), plus notes that 005’s live external anchor is outside the frozen corpus.
- 051–100: all 50 issues confirmed; text/wording notes for 058/061/063/066/077/100 and the wave-9 H₂O geometry, `N(10^6)=1,747,146`, and 066 role-swap corrections were confirmed. A scout’s notebook output/cell-line concerns were checked and rejected as search artifacts; output content is present (the raw JSON uses pretty-printed fields and HTML outputs).
- 101–143: no retractions or severity changes; Issue 101 severity header normalized from “Minor (Medium)” to Minor; Issues 141–143 quotes/arithmetic verified; Issue 137 two-qubit sign confirmed (`U=S†H⊗S†H` maps Π to +Y⊗Y; rotated eigenvalue −1).
- **Wave-9 corrections verified:** H₂O 0.9572 Å/104.50° CAS match 0.180 µHa, full FCI −75.012413103, CCSD −75.012296805, CCSD−FCI 0.116298 mHa, commit gap 45.1463 mHa, 3-det gap 38.610 µHa; exact `N(10^6)=1,747,146` (OEIS A072080 and bracketing zeros); 10-face 0.5588629 and drop-one-locus 0.5469666; Issues 141–143 valid.

## 4. New issues 144–145

| Issue | Severity | Finding |
|---|---|---|
| [144](../issues/144.md) | Minor | Companion [2] Figure 6(b) says “QPE: no molecular hardware result at any n,” while companion [1] §2.2/§16 documents Quantinuum H2-2 QPE+QEC on H₂ (May 2025, Yamamoto et al. [6]). Unscoped figure label is false; prose is partly scoped to “this size.” |
| [145](../issues/145.md) | Minor | Companion [3] Appendix C QASM: `if (mc == 2)` on shared `bit[2] mc` requires `mc[1]=1 ∧ mc[0]=0`; when both lanes herald 1 (`mc==3`), the $109 correction is omitted. Contradicts Figure 13’s disjoint per-lane description. |

### 4.1 Merged/addendum candidates

- **W10-DISC-B** (Figure 6 d=3 ≈700,000-gate number has no criterion/derivation) → Issue 135 addendum.
- **W10-DISC-02** ([3] §2.1 “40–160× wall-clock reduction over a cold, unbatched baseline” unsupported) → Issue 082 addendum.
- **W10-DISC-03** ([3] §12.3 BKW 2003 cited for “best solver is 2^Θ(n/log n)” without a two-sided optimality theorem) → Issue 106 addendum.
- **W10-DISC-05** ([3] Appendix A “10³¹ zeros below” ambiguity) → Issue 066 addendum.
- **W10-DISC-06** ([3] δ≈0.31 governed constant undefined, universality unevidenced) → Issue 106 addendum.
- **W10-DISC-04** (Lemma 7.2 15-dp ordinate slips) → already covered by Issue 083 addendum; true slips are four (t1, t2, t4, t5), not three.
- **Open glyph (pp.30/42)** → false positive; rendered PDF prints binomials correctly.

## 5. Corrections to wave-9 artifacts

- `audits/20-wave9-validation-discovery.md` line 13: Issue 137 statement corrected to original Y₀Y₁ eigenvalue −1; bracket ordinate 999,999.793417127.
- `issues/066.md`: bracket ordinate corrected; Appendix A ambiguity addendum added.
- `issues/142.md`: corrected nine-lane/four-qubit wording (LiH four-qubit register has 13 lanes; BeH₂ six-qubit register has 9 lanes).
- `issues/101.md`: severity header normalized to Minor.
- `issues/008.md`: 5JYT tag wording aligned to DBREF/SEQADV.
- `checks/verify_claims.py`: smooth-count labels corrected to `N̄(10^6)`/`N̄(10^30)`.
- `issues/143.md`: added `WHY_THIS_IS_PROOF.md:56–59` locator.

## 6. Limits

- Seed IQ internals, private QPU records, complete 214-line QEC circuit, full 300/10⁸-prior Riemann data, Lean toolchain build, exact BeH₂ TS geometry, five Figure 33 landscapes, and [38]/[40] locators remain `[UNVERIFIED]`.
- Some scouts did not re-run heavy computations; the orchestrator independently verified the wave-9 corrections and new issues against primary text (and prior direct PySCF/mpmath runs for chemistry/zeros).
- The public repository remains public and clean; wave-10 scratch cleanup is attempted through the reviewed `vault` route.
