# Wave-2 independent validation and discovery — Quantum Cybernesis (Zenodo 22901503)

**Date:** 2026-12-27. **Artifact:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.
**Scope:** independent second-wave validation of all 45 existing issue files plus fresh discovery across every page, table, figure, citation, companion, and public dataset. Nine parallel research slices (two issue-validation, four page-discovery, citations/companions, math/data reanalysis, biology/structural reanalysis), followed by an adversarial candidate red team and a separate severity-calibration pass. Proprietary Seed IQ methods remained withheld and were neither requested nor reconstructed (Issue 001); dependent claims remain `[UNVERIFIED]`.
**Methods:** CogSecSkills `critical_review.claim_evidence_audit`, `citation_integrity_review`, `statistical_validity_review`, `measurement_validity_review`, `reproducibility_assessment`, `red_team_review`, `project_critical_review`; primary PDF page text, deposited PDBs, GB1 CSV, ARC scorecard/replays, companion and arXiv texts, public AlphaEvolve notebooks, Zenodo/Crossref/arXiv/NCBI records.

## 1. Bottom line

- **All 45 existing issues were independently reviewed; none was retracted.** 16 were confirmed as written, 17 confirmed with corrections/details, 11 were recalibrated in severity (7 Major→Medium; 4 Medium→Minor), and Issue 036 was merged into Issue 012.
- **12 new validated findings** were promoted to new issue files **Issues 046–057**: 5 Medium and 7 Minor. Thirty unique candidates were red-teamed: 12 promoted, 14 merged into existing issues, 3 dropped as non-defects/duplicates, 1 held as `[UNVERIFIED]` process claim.
- **Overall public-evidence verdict unchanged: no-go** on treating the deposit as established validation of its headline claims. The wave-2 audit strengthened several defects (pairwise-theorem scope, Table 17 completion scale, Figure 33 cited landscapes, companion [3] Lean package, matmul metric substitution, dissipative-governance attribution) while correcting several earlier overstatements (ARC replay availability, KaiB alignment/contact details, Table 22 boundaries, Yang–Mills printed endpoints, Table 19 witness/evidence wording).
- **Calibrated active register:** 56 active issue files (3 Critical, 10 Major, 22 Medium, 20 Minor, 1 boundary note) plus 1 merged duplicate (036); 57 files total.

## 2. Existing-issue validation (complete table)

Verdicts: C = confirmed; CC = confirmed with correction/details; D = downgraded. No upgrades/retractions. Final severities are shown after calibration.

| Issue | Wave-2 verdict | Final severity | Key evidence / correction |
|---|---|---|---|
| 001 | CC | Boundary note | Boundary confirmed; actual withheld-method pages are 2, 10, 11, 16, 18, 24, 35, 36, 49, 51, 57, 59, 63 (not 1/29/58); one PDF, no license metadata; supplements unlinked. |
| 002 | CC | Critical | Table 1 “published best” is the misattribution; Table 2 itself labels 0.6143 “classical pairwise comparator”; no AlphaFold run. |
| 003 | C | Critical | Public demos classically tractable; Figure 14 endpoints/sequence follow closed-form lattice dispersion. |
| 004 | CC | Critical | Critical contradiction retained; [1]’s own abstract also omits “offline” while §6.3/Fig.17/§15.2 describe 15-to-1 distillation; p.35 §5.6 was not a direct distillation sentence. |
| 005 | C | Major | Bounds 0.400695≤sup≤673/1615=0.416718, exact unknown, lower bound conjectured; 0.40070 is 5-decimal rounding of conjectured 0.400695372, not evidence of improvement; AlphaEvolve 0.3889526 reproducible from notebook. |
| 006 | C | Major | Raw ANOVA exact; floor false; 2×2 counterexample; real miss-mask fills give 0.423–0.432 vs +1 offset 0.357346; 79.7%/38.0% missingness is CSV-derived, not stated in paper. |
| 007 | C | Major | Full-grid order≤3 projection FWAA=5.711 rank 8 (top WWLG 6.4192); order-4 component +3.0505 vs order-3 +3.1034; FLIP underdetermined in-sample fit ranks FWAA 1st only with FWAA included, rank 4 without. |
| 008 | CC | Major | 2QKE wild type vs 5JYT 20-model engineered mutant; 106-residue construct (core 1–98 + tag 99–106 DYKDDDDK replacing WT 99–108); core identity 93/98=94.9%, full alignment 96/108=88.9%; RMSDs 9.21045/9.01008/8.57469/8.72111 Å; PDB-derived metrics attributed to Tseng [33] not in that text. |
| 009 | D | Medium | All facts verified; LID 122–159/NMP 30–67 reproduce Table 22; 12 chains are 6×2 near-duplicates (0.053–0.607 Å); closed-only r=−0.552; supporting control → Medium. |
| 010 | CC | Major | Table 12 lane-scaled anchor; compact qubit counts (5,5,4,6,3,5) are present; missing physical widths/backend/shots/cal windows/job IDs; 1,476 is midpoint of 1,478/1,474/1,474; undefined KaiB+KaiC N=29 row = 14.29% of totals. |
| 011 | C | Major | ARC final-five quantum contradiction; replays verify counts/frames/order but not quantum execution ([40] missing). |
| 012 | D | Medium | Table 4 five values absent from corpus; companion [3] GUE 0.6168 vs table 0.6166; Feigenbaum δ difference 3.83×10⁻¹⁰; caption defect merged from 036; secondary table → Medium. |
| 013 | D | Medium | Only two endpoints printed; both match 2L²(1−cos(2π/(3L))); six intermediates formula-derived; limit (2π/3)²; floor 2.193245 = half of [3]’s 4.38649; Lean YM tautology; ref [3] lists authors as “AIX Global preprint”; public package lacks yang_mills_final. |
| 014 | D | Medium | [36] §7 grid is 32³ (not 323³); six lanes × 8 verification shots/26.8 QPU-s but no per-shot records/IBM IDs; OpenAI forced C/D vs unforced A/B; [36] additionally misclaims Anthropic RH “validation”; [3] NS def/conditional; secondary example → Medium. |
| 015 | D | Medium | Proof-domain overbreadth/qualified search distinction; Problem 6.28 ±1 Littlewood = LABS merit factor up to n+1; evaluator “incremental” absent from AlphaEvolve; 1,264 additions direct evaluation, not published; public 0.38895; Medium. |
| 016 | C | Major | Shared-state O(n) broadcast contradicts “zero-communication”; FLP misapplied; uniqueness/convergence unproved. |
| 017 | CC | Major | Mitigation wording corrected to Hartree–Fock-anchored readout-error mitigation, ZNE/Path A/heralded post-selection/vetoes; [1] H2 table no post-selection vs later workloads; [2] later campaign; §17 “all three appear in results” unsupported. |
| 018 | D | Medium | “Negligible” cost/energy unsupported; non-matched comparison; MSA selective and “paid on every prediction” contradicted by [41] reuse; $1.60/QPU-s matches IBM 2026 PAYG ($96/min) though uncited; companion per-lane variation ~2× T and ~2.8× QPU-s contradicts linear anchor; Medium. |
| 019 | C | Major | 2^N/N² arithmetic exact but dimension ratio; synthetic fold unspecified; 100%/0% definitional. |
| 020 | CC | Major | U1/U2 counts exact; Problem 6.44 bounds 1.1479889/1.1584173; U2 raw ratio 1.2015936 > paper’s 1.188048; known 6.43 lower bound 1.2715533; evaluator cap is per-entry 2×10⁹ value, not 2×10⁶ cardinality; Ruzsa section has no in-text citation; p.56 not 57. |
| 021 | D | Medium | Missing witnesses/splits/operators/QPU records confirmed; partial spectra/eigenvectors ARE published (Tables 15/16/21/22); partial public reproducibility real; meta-level disclosure → Medium. |
| 022 | C | Medium | λ1=0.000831 not machine zero; undefined 9.22×10⁻²⁵ variance vs doublet population variance ~1.73×10⁻⁷; “proves/exact” blends numerical/formal/scientific claims. |
| 023 | CC | Medium | Hardware-agnostic overreach confirmed; [1] LiH chip-specific committed energies and “hardware without if_test cannot execute” strengthen; §18 conflict withdrawn. |
| 024 | CC | Medium | Split/model/regularization undisclosed; converged default split order≤3 ~0.8795–0.8809; 10% min-norm OLS basis/solver dependent (−0.20 to +0.29), all far below +0.666; 25% OLS ~0.60–0.62 vs 0.804; Table 19 count rounding split to 057. |
| 025 | CC | Medium | 29,477 zeros; raw mean-fill then `(F+0.01)^−0.5` reproduces Table 17; transform-first mean-fill gives ≥3 0.233380/ratio 0.458515 (raw-fill transformed value 3.3239 vs observed transformed mean 7.8669); λ≈−0.5275 is near-peak, not exact −0.5; FAQ floor fails on Table 17 scale. |
| 026 | CC | Medium | Metric undefined/mixed; values reproducible only by mixed selection (Cα 8 Å/sep>2/Jaccard): 6% max within-1D3Z 5.62%, 18% max within-2LCL 18.18%, 21% 4AKE–1AKE 20.60%, 70% 70.29%, 73% max cross 72.91% (60/93 res); 2JP1 homodimer 20×2 at 1–60; p.36/37 distinguish 0.5003/0.5022, Table 20 0.501 unassigned; RfaH 2LCL JRNL confirms domain switch. |
| 027 | D | Minor | Aggregates/Table 5 exact; public replays/recordings contain timestamp/action/frame, confirm final-five order DC22→SK48→S5I5→M0R0→LF52 and frame 3500 plausible; unique remainder: 7/183 sub-100 levels omitted, “Official scorecard” wording; quantum/no-prior duplicates 011/030. |
| 028 | C | Medium | [38] unlocatable; 0.000 µHa undefined; 3U7Q composition verified; ref annotation says intermediate energies while p.24 says withheld. |
| 029 | C | Medium | Active Inference undefined; companion [1] concedes free-energy/admissibility link asserted. |
| 030 | D | Minor | “No separate model is trained” is §12 p.44 synthetic-fold inverse, not GB1; GB1 uses linear ANOVA fits; p.18 distinguishes task fitting from pretraining; remaining wording/attestation only. |
| 031 | C | Medium | Five of seven landscapes uncited/undefined; cited landscapes fail standard exact reproduction (new Issue 049). |
| 032 | D | Minor | Literal “distance clustering yields neither eigenvalue multiplicity nor \|c0\|²” is true; only undefined-operator/baseline novelty caveat remains. |
| 033 | CC | Medium | 162× Lasso/SimpleTES different backbones; p.4 not a 162× location; “thousands of candidate strategies”/“strategy improved 162×”/FAQ Dream-RSI benchmark wording corrected/merged; Medium. |
| 034 | D | Minor | Body discloses 1160 and quantum 4–20 vs proofs 3–27; Fig. 17A plotted energies match Bauke–Mertens optima (max diff 0.121); no prior LABS citation at all; 520 witness unpublished; proof admissible-set domain undefined; headline framing → Minor. |
| 035 | C | Minor | Absolute single-structure-output sentence overbroad; AF output cardinality/training shorthand dropped as immaterial. |
| 036 | Merge | Merged into 012 | Exact duplicate of Issue 012 caption bullet; retained file as merged identifier, excluded from active totals. |
| 037 | CC | Minor | Fig 30 10.850055 within combined rounding interval; Table 2 units omission, Fig 2 has “operator units”; Table 12 five rows use unrounded cost times; Table 19 count rule split to 057; Table 12 scaling duplicates 010/018. |
| 038 | CC | Minor | Metadata errors confirmed; add [16] title, [21] scorecard URL/card_id, [8] published AMM DOI, [42] update date, [1] v1.0 not version 106, unlinked supplements 20680917/22226553. |
| 039 | C | Minor | Luhmann full text has 0 “third-order cybernetics”; Boxer–Kenny/Lepskiy supported; Umpleby numbering claim `[UNVERIFIED]`. |
| 040 | C | Minor | Panel g missing link; §20 mislabels [3]; provisional patent unverified; panel c Sphere “ENERGY GRIDS” split to 056. |
| 041 | C | Minor | Body/PDF Subject instruction-like note; no embedded files/JS/forms; treated as source content. |
| 042 | CC | Minor | Actual rights notice “© 2026 AIX Global, Inc. All rights reserved…”; entity names vary; “AIX Global Innovations, Inc.” is in companions not main PDF. |
| 043 | CC | Medium | Same-author companions; corrected locators p.2:1, p.59:9–10/35; [36] Anthropic claim false; [1]/[3] supplements exist but Lean package misses finals. |
| 044 | CC | Minor | Endpoint labels corrected: lower endpoint 3.422 SD above switched mean; upper endpoint 1.484 SD below ground mean; SEM interpretation dissolves tension; raw coordinates absent; “no deposited structure” limited to 26 sampled conformers. |
| 045 | C | Minor | Subtitle chemistry/finance/machine-reasoning scope and “transition region” wording overstate; p.5 plasma/grid/robots illustrative only; Sphere mislabel split to 056. |

## 3. New validated findings (Issues 046–057)

Twelve candidates survived red-team promotion. Five are Medium, seven Minor:

| New issue | Severity | Finding | Candidate origin |
|---|---|---|---|
| [046](../issues/046.md) | Medium | Pairwise-ceiling theorem overgeneralized from linear order-≤2 ANOVA class to “every pairwise method / entire model class” | RT-01 |
| [047](../issues/047.md) | Medium | “Governance as engineering dissipative dynamics” inverts [1]’s substrate-noise Lindblad/GKSL model | RT-08 |
| [048](../issues/048.md) | Medium | Rank-48 “surpasses AlphaEvolve / same benchmark objectives” substitutes secondary addition metric and direct-evaluation baseline | RT-09 |
| [049](../issues/049.md) | Medium | Figure 33 β-lactamase 68.4% not reproducible from Weinreich Table 1 under raw/log MIC; E. coli 33.9% near interaction share only; denominator/scale undisclosed | RT-14 |
| [050](../issues/050.md) | Medium | Public Lean package for [3] lacks six claimed closed finals/`gftqc_*` certificates/27-theorem table; 404 lines not 427 | RT-25 |
| [051](../issues/051.md) | Minor | Figure 2D labels the order-≤3 held-out bar “Pair · triple · quadruple” | RT-02 |
| [052](../issues/052.md) | Minor | Figure 3 +0.2685 mixes held-out R² with full-grid mean-completed ceiling (same-partition gain 0.2692) | RT-03 |
| [053](../issues/053.md) | Minor | “It reasons causally rather than statistically” unsupported by public methods | RT-07 |
| [054](../issues/054.md) | Minor | Figure 36 one-class control “correct assignments” bars (6/6, 20/20) are tautological and do not display basin multiplicity | RT-16 |
| [055](../issues/055.md) | Minor | Turing activator–inhibitor example gives tr/det/k* without kinetics, Jacobian, diffusion constants, or source | RT-20 |
| [056](../issues/056.md) | Minor | Las Vegas Sphere entertainment arena photo mislabeled “ENERGY GRIDS” | RT-22 |
| [057](../issues/057.md) | Minor | Table 19 n_train uses floor at 1% (1,493.61→1,493) but nearest at 80% (119,488.8→119,489) | RT-30 |

## 4. Candidate triage: merged, dropped, held

**Merged into existing issues (14):** Erdős 380 hinted qualifier and 200 unguided → 034; Table 1 1,264 “published best” and “incremental evaluator” attribution → 015; Dream-RSI “thousands”/“strategy improved 162×” and FAQ benchmark wording → 033; LABS admissible proof-domain → 034; undefined KaiB+KaiC N=29 row → 010; MSA “paid again on every prediction” → 018; Table 17 raw-vs-transformed completion scale → 025; §17 “all three appear in results” → 017; “no deposited structure” scope → 044; companion [36] Anthropic validation → 014; KaiB metrics attributed to Tseng → 008; unlinked public supplements → 038; ARC replay/recording correction → 027.

**Dropped (3):** self-certifying commit definition (transparently disclosed p.16; not a contradiction); AlphaFold “trained on PDB / one predicted structure” shorthand (immaterial overlap with 035); “easy split lifts all models together” (already rejected in Issue 024).

**Held (1):** GB1 as “autonomous representation reform” (p.56 vs pre-specified model-class comparison p.41–42). Public evidence demonstrates representation benefit, not the internal selection/reformation trace; internal mechanism is withheld under Issue 001. Recorded as a bounded observation, not a defect.

## 5. Major corrections to earlier audit claims

- **ARC (Issue 027):** earlier statement that replays were “not fetched/verified” and final-five order unverifiable is superseded; public recordings confirm traces, frames, and order (DC22→SK48→S5I5→M0R0→LF52). Only sub-100 levels and “official” wording remain (Minor).
- **Table 17 / 025:** earlier report of transform peak “exactly λ=−0.5” corrected; under the inferred +0.01 shift the continuous additive maximum is λ≈−0.5275 (near-peak). The completion-order defect (raw-scale mean before transform vs transform-first) is now explicit.
- **Yang–Mills (Issue 013):** only the two endpoints are printed; six intermediates are formula-derived; fixed physical size is ℓ=1 with a=ℓ/L (equivalently a=1/L), not ℓ=a.
- **Table 22 (Issue 009):** LID–NMP boundaries are undocumented but recoverable: LID 122–159 vs NMP 30–67 Cα centroids reproduce all six distances to 0.01 Å; “cannot be recomputed” is withdrawn.
- **Issue 024:** conflicting implementation numbers resolved: converged default-split order≤3 OLS ~0.8795–0.8809 (0.8739 was under-converged/near-null sensitive); min-norm 10% is basis/solver-dependent (−0.20 to +0.29), all far below +0.666; ridge on third order can approach ~0.65.
- **Issue 026:** 6% and 18% are reproducible as maximum within-ensemble pairwise turnover under Cα 8 Å/sep>2/Jaccard, but mixed with cross-state choices for 21/70/73; p.36/37 distinguish 0.5003 vs 0.5022, only Table 20’s 0.501 unassigned.
- **Issue 034:** “520 is a valid new witness” unsupported (no witness published); no prior LABS citation at all; Fig. 17A plotted energies match Bauke–Mertens (pixel max diff 0.121); body discloses 1160 and ranges.
- **Issue 005:** 0.40070 is 5-decimal rounding of the conjectured lower bound 0.400695372; not evidence of an exact score exceeding it; AlphaEvolve 0.3889526 is in the public notebook.
- **Issue 042/043/044:** corrected rights quote/entity attribution, page locators, and endpoint labels; endpoint tension holds under literal sample “sd” but dissolves if “sd” is SEM.
- **Issue 014:** [36] grid is 32³, not 323³; [36] does report six lanes × 8 verification shots and 26.8 QPU-s (but no per-shot/IBM IDs); Anthropic claim added.

## 6. Verified non-errors / negative results (wave-2)

- GB1 counts/ANOVA/mean-fill ceiling/Box–Cox exact reproduction; FWAA unique max; Table 9/18/19 arithmetic; Table 22 Pearson/Spearman; Table 12 scaling; AF2/AF3/OpenFold/FastFold resource arithmetic; ARC aggregates/Table 5; discrepancy C=1 33 states/no length 12; LABS optimal values n=3–27 and Barker merits; rank-48 exactness/1,264 additions; U1/U2 counts and bounds; Yang–Mills endpoints/limit; FeMoCo 3U7Q composition; PDB counts/mutations/identity/RMSD; Table 15/17/18/21/22 arithmetic.
- Public AlphaEvolve notebooks reproduce `0.3889526`, U1/U2 counts, rank-48 factors, and 1,264 direct additions; IBM’s 2026 PAYG rate matches $1.60/QPU-s; ARC recordings verify final-five order/frames; Figure 17A LABS plotted energies match published optima within plot resolution; Appendix F non-panel-c/g links resolve; no fabricated references; only [38]/[40] unlocatable; PDF metadata has no hidden attachments.
- No new arithmetic error was found in the core ANOVA theorem or verified table arithmetic beyond the corrected display/count/convention issues above.

## 7. Limits and access

Withheld Seed IQ methods/operators/governance/certificates/splits/QPU records remain `[UNVERIFIED]` (Issue 001). Public supplements exist for [1] (Zenodo 20680917, lite notebook; full ledger NDA-gated) and [3] (Zenodo 22226553, Lean zip; lacks claimed finals); [38] and [40] remain unlocatable. The public Lean package was inspected structurally, not proof-checked in Lean. The five uncited Figure 33 landscapes remain unverified; the two cited landscapes were recomputed from their published primary tables/data under standard transforms only. Live pages/APIs were snapshots on 2026-12-27. `[UNVERIFIED]` labels are access limits, not assertions of falsity.

## 8. Reproducibility and change control

Wave-2 scripts/logs were kept in machine scratch during the run and removed at closeout; durable arithmetic checks were folded into [checks/verify_claims.py](../checks/verify_claims.py) and [tests/test_checks.py](../tests/test_checks.py). Source checksums remain in [sources/zenodo-22901503/manifest.json](../sources/zenodo-22901503/manifest.json) and [sources/public-data.md](../sources/public-data.md). All issues 046–057 cite exact page/line locations and wave-2 candidate IDs; issue 036 is retained as a merged duplicate identifier. The audit remains private and respects the all-rights-reserved source PDF.
