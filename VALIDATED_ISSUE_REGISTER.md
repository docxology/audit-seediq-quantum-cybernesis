# Validated issue register — audit-seediq-quantum-cybernesis

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27` (two-wave)
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence*, AIX Global, 22 Sep 2026, Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.
**Scope:** public PDF, public datasets/structures, cited literature, companion preprints; proprietary Seed IQ methods respected and not requested (Issue 001).
**Date:** 2026-12-27. **Repository:** private. **Wave-2 report:** [audits/13-wave2-validation-discovery.md](audits/13-wave2-validation-discovery.md).

## Overall assessment

**No-go on treating the public deposit as established validation of its headline claims.** The paper contains a valid conditional ANOVA/projection theorem, correct GB1 raw-grid arithmetic, verified PDB structural checks, and a verified public ARC scorecard/replay record. Its central claims—surpassing AlphaFold, computing beyond classical reach through fault-tolerant quantum computation, autonomous representation reform, and cross-domain proofs—are overstated, internally contradicted, or unsupported by the cited/public evidence. The proprietary boundary is respected: `[UNVERIFIED]` is not treated as false, and no disclosure of methods is demanded.

Wave 2 independently re-reviewed all 45 prior issue files, found no retractions, promoted 12 new validated findings (Issues 046–057), merged duplicate Issue 036 into 012, and recalibrated 7 Major→Medium and 4 Medium→Minor. The overall verdict is unchanged.

## Severity summary

| Severity / status | Count |
|---|---:|
| Critical | 3 |
| Major | 10 |
| Medium | 22 |
| Minor | 20 |
| Scope/boundary note | 1 |
| Merged / duplicate | 1 |
| **Total issue files** | **57** |

Definitions: **Critical** invalidates a headline thesis/public claim; **Major** is a material load-bearing error or overstatement substantially weakening a central claim; **Medium** is a local error/gap weakening a claim; **Minor** is metadata, typography, notation, or isolated citation/typographic issue. **Merged** files retain their stable ID but are excluded from active severity counts.

## Register by severity

### Critical (3)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [002](issues/002.md) | “Surpassing AlphaFold” attributes a fitted pairwise comparator result to AlphaFold; no AlphaFold run is reported | p.1; Table 1 p.5 (Table 2 labels comparator); p.8; Table 7 p.30; p.48 |
| [003](issues/003.md) | “Computes beyond classical reach” / “past classical feasibility” not supported; public demonstrations classically tractable | title/abstract; p.4; Table 7; Fig. 14; §18; FAQ |
| [004](issues/004.md) | Fault-tolerance/arbitrary-depth/no-distillation claims contradicted by companion [1] | pp.4, 33, 58; [1] abstract, §6.3, §7, §13.12, §15.2 |

### Major (10)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [005](issues/005.md) | Beat-the-average 0.400695 is a lower bound, not an “analytic ceiling”; upper bound 673/1615=0.416718, exact value conjectured | p.25; Table 6; Fig. 16; Table 1 |
| [006](issues/006.md) | GB1 mean-fill “lower bound/floor” false; 38.5% exact only for mean-completed grid | pp.12, 41, 59, 60; Fig. 32 |
| [007](issues/007.md) | FWAA inverse design not reproduced by paper's own order-≤3 decomposition; retrospective/in-sample (rank 8, top WWLG) | p.8; p.44; Table 13; p.54 |
| [008](issues/008.md) | KaiB “one sequence” test uses wild-type 2QKE + quintuple-mutant 5JYT with tag; alignment/identity/metric issues | p.11; pp.37–39; Fig. 28; Tables 15–16 |
| [010](issues/010.md) | “QUANTUM ADVANTAGE”/GB1 QPU execution not evidenced; Table 12 lane-scaled; undefined KaiB+KaiC row | pp.9, 29–35, 47, 59 |
| [011](issues/011.md) | ARC final-five quantum involvement internally contradictory; “resolve better still” unsupported | pp.20–21; Table 5; [40] |
| [016](issues/016.md) | “Zero-communication” contradicts O(n) broadcast/shared state; FLP misapplied; convergence unproved | p.13; pp.50–52; Fig. 37 |
| [017](issues/017.md) | SeedLock/epistemic resilience/holographic memory unsupported; companion mitigation conflict; §17 “all three appear” | pp.1, 16, 50–53; Fig. 37; p.59 |
| [019](issues/019.md) | 2^N/N² “gap” is dimension ratio, not error; synthetic fold unspecified; 100%/0% tautological | pp.42–44; p.30; Fig. 21 |
| [020](issues/020.md) | Ruzsa conflates Problems 6.43/6.44, omits known 1.2715 and stronger U2 (raw ratio 1.2016), misreads cap | p.26; Fig. 18; pp.4, 7, 50, 56 |

### Medium (22)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [009](issues/009.md) | AdK 12/12 uses 6 structures × 2 near-identical chains; r=0.984 open-state-driven (closed-only −0.552); LID/NMP boundaries recoverable | p.11; p.18; p.39; Table 22 |
| [012](issues/012.md) | Table 4 five invariants unsourced/uncheckable; GUE 0.6166 vs [3] 0.6168; Feigenbaum δ off 3.83×10⁻¹⁰; absorbed caption defect 036 | Table 4 p.18; [1]–[3], [36] |
| [013](issues/013.md) | Yang–Mills Fig. 14 closed-form lattice dispersion; floor half of [3]'s; [3] does not prove 4D YM mass gap; public Lean lacks finals | pp.22–23; Fig. 14; [3] §8; Zenodo 22226553 |
| [014](issues/014.md) | Navier–Stokes relies on same-author [36] misrepresenting forced singularity and Anthropic bound as validation; [3] conditional | pp.21–22; Fig. 13; [36]/[37]; [3] §9 |
| [015](issues/015.md) | “Search can never prove” overbroad; benchmark provenance conflates AlphaEvolve papers; evaluator/1,264 attribution issues | p.12; pp.25–30; Table 1/7; [6],[7] |
| [018](issues/018.md) | Efficiency narrative overclaims negligible cost/energy; unmatched lifecycles; MSA reuse contradicted; Table 12 scaling/provenance | pp.45–48; Tables 11–12; p.33 |
| [021](issues/021.md) | “Public results permit independent comparison” overstated; witnesses/splits/operators/QPU records absent despite partial public spectra | pp.25–28, 40–49, 59, 64–65 |
| [022](issues/022.md) | “Machine precision”/“proves” blur residual, formal proof, validation; λ1=0.000831 ≠ machine zero; undefined 9.22×10⁻²⁵ variance | pp.12, 17, 19, 25–28, 37–39, 48–49, 59–60 |
| [023](issues/023.md) | Hardware-agnostic “any substrate” overreaches IBM Heron; [1] has chip-specific LiH energies and if_test requirement | p.35; p.58; [1] |
| [024](issues/024.md) | GB1 split/model/regularization undisclosed; Table 19 not reproducible with plain OLS; solver/basis sensitivity documented | pp.12, 18–19, 41–42; Tables 18–19 |
| [025](issues/025.md) | Box–Cox λ=−0.5 undefined at 29,477 zeros; undisclosed +0.01 shift; raw-scale vs transformed completion mismatch (0.2607 vs 0.2334) | p.42; Table 17 p.61; FAQ p.59 |
| [026](issues/026.md) | Contact-turnover metric undefined/mixed; Lymphotactin refold \|c0\|²=1.000; RfaH single-state; Table 20 0.501 unassigned | pp.39–40; Tables 15, 20–21; Table 12 |
| [028](issues/028.md) | FeMoCo 0.000 µHa rests on unlocatable [38]; precision undefined; reference annotation tensions | pp.23–24; Fig. 15; [38] |
| [029](issues/029.md) | Active-inference extension underdefined; [1] concedes free-energy/admissibility link asserted | p.12; pp.50–51; p.57 |
| [031](issues/031.md) | Five of seven empirical landscapes lack citations/accessions; two cited values fail reproduction (Issue 049) | p.12; p.42; Fig. 33 |
| [033](issues/033.md) | Dream-RSI 162× lacks task/backbone qualification; “thousands”/“strategy improved”/FAQ benchmark wording incorrect | Table 1 p.5; p.12; pp.28–29; FAQ p.57 |
| [043](issues/043.md) | “Independent/publicly available references” overstates same-author preprints [1]–[4],[36]; [36] Anthropic claim unsupported | p.2; pp.57, 59; [1]–[4],[36] |
| [046](issues/046.md) | Pairwise-ceiling theorem overgeneralized from linear order-≤2 ANOVA class to “every pairwise method/entire model class” | pp.1–2, 10, 13; caveat p.41 |
| [047](issues/047.md) | “Governance as engineering dissipative dynamics” inverts [1]’s substrate-noise Lindblad/GKSL model | pp.30, 35; [1] §3.2, §13.7 |
| [048](issues/048.md) | Rank-48 “surpasses AlphaEvolve/same benchmark objectives” substitutes addition metric and direct-evaluation baseline | p.5; p.25; p.26; AlphaEvolve paper/notebook |
| [049](issues/049.md) | Figure 33 β-lactamase 68.4% not reproducible from Weinreich Table 1; E. coli 33.9% near interaction share only; scale/denominator undisclosed | pp.42–43; Fig. 33 |
| [050](issues/050.md) | Public Lean package for [3] lacks six claimed closed finals, `gftqc_*` certificates, 27-theorem table; 404 lines not 427 | [3] pp.13–14, 44–45, 48; Zenodo 22226553 |

### Minor (20)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [027](issues/027.md) | ARC aggregates/replays verify; 7/183 levels below human baseline; “Official scorecard” wording needs qualification | pp.20–21; Table 5; [21] |
| [030](issues/030.md) | “No pretrained network/training/separate model” wording overbroad; GB1 contradiction does not stand | pp.1–2, 18, 44–46, 57–59 |
| [032](issues/032.md) | Distance-clustering contrast literal/definitional; novelty comparison rests on undefined operator/baseline | p.37; p.39; p.59 |
| [034](issues/034.md) | Headline math omits 1160/hinted-380/prior LABS context; 520 witness unpublished; proof domain undefined | pp.1, 5, 7, 25–28; Fig. 17 |
| [035](issues/035.md) | “Single-structure predictor has no output for ranking” false as stated | pp.39–40; Table 10; p.12 |
| [037](issues/037.md) | Residual numeric/typographic slips (Fig. 30 rounding, units, Table 12 five-row cost rounding, Table 19 count convention) | pp.7, 39, 47; Table 19 |
| [038](issues/038.md) | Reference metadata/locator gaps ([8] author/title/AMM, [1], [4], [16], [21], [24], [30]/[31], [36], [42], [38]/[40], supplements) | pp.64–65 |
| [039](issues/039.md) | Luhmann [14] cited as arguing for third-order cybernetics; text does not contain that argument | p.50; [14] |
| [040](issues/040.md) | Appendix F panel g missing source link; §20 mislabels [3]; patent claim unverified | p.57; p.63 |
| [041](issues/041.md) | Instruction-like “Note to automated readers” in body/metadata (CogSec observation) | PDF Subject; p.59 |
| [042](issues/042.md) | Rights/license metadata null vs all-rights-reserved; entity-name variations | Zenodo metadata; p.63 |
| [044](issues/044.md) | Table 21 endpoint tension (~3.42 SD; labels corrected); SEM caveat; “no deposited structure” scope | p.53; Table 21; Fig. 38 |
| [045](issues/045.md) | Subtitle cross-domain application and “transition region” wording overstate evidence; p.5 scope | p.1; Table 2 p.7; p.5; Fig. 38 |
| [051](issues/051.md) | Figure 2D labels order-≤3 held-out R² bar “Pair · triple · quadruple” | p.8; p.9; Table 18 |
| [052](issues/052.md) | Figure 3 +0.2685 mixes held-out R² with full-grid mean-completed ceiling (same-partition gain 0.2692) | p.9; p.42; Table 18 |
| [053](issues/053.md) | “It reasons causally rather than statistically” unsupported by public methods | pp.4–5; p.51 |
| [054](issues/054.md) | Figure 36 one-class control “correct assignments” bars (6/6, 20/20) tautological; no basin multiplicity shown | p.48; Table 15 |
| [055](issues/055.md) | Turing activator–inhibitor example lacks kinetics, Jacobian, diffusion constants, source | p.54 |
| [056](issues/056.md) | Page-14/Appendix F mislabel Las Vegas Sphere arena photo “ENERGY GRIDS” | p.14; p.63 |
| [057](issues/057.md) | Table 19 `n_train` uses floor at 1% (1,493) but nearest at 80% (119,489) | p.61; p.18 |

### Scope / boundary note (1)

| Issue | Finding | Source |
| --- | --- | --- |
| [001](issues/001.md) | Proprietary-method boundary respected; no method disclosure requested; scope limited to public claims, arithmetic, citations, and public data. | Issue 001 |

### Merged / duplicate (1)

| Issue | Finding | Disposition |
| --- | --- | --- |
| [036](issues/036.md) | Table 4 caption “four fields” vs five rows | Merged into [012](issues/012.md); retained as stable identifier, excluded from active totals |

## Validation coverage

- **Initial wave:** 12 audit reports in [audits/](audits/), totaling **617 claim-row entries** (some cross-referenced/duplicated): 67 (pp.1–9), 90 (pp.10–17), 54 (pp.18–24), 53 (pp.25–35), 53 (pp.36–49), 63 (pp.50–65), 46 ([1]–[21]), 28 ([22]–[43]), 25 (companions), 44 (math), 47 (biology), 47 (CogSec/architecture/provenance).
- **Wave 2:** [report 13](audits/13-wave2-validation-discovery.md) — independent validation of all 45 prior issues; 30 unique candidates red-teamed (12 promoted to 046–057, 14 merged, 3 dropped, 1 held); 9 parallel research slices plus red-team and severity-calibration passes.
- **Public-data checks:** GB1 CSV (149,361 rows; exact raw ANOVA; FWAA; missingness; Box–Cox shift; raw-vs-transformed completion scale; inverse-design ranks; Table 19); PDB structures (2QKE/5JYT/AdK/severity panel/3U7Q); ARC scorecard and recordings/replays; AlphaEvolve repository/notebooks (U1/U2 counts, rank-48 factors, 0.38895); Weinreich Table 1/Khan data; Bellec–Fritz; Dream-RSI; DeepMind docs; OpenAI/Anthropic pages; companions [1]–[4],[36] and public Lean package 22226553.
- **Reproducible checks:** [checks/verify_claims.py](checks/verify_claims.py) (offline core + optional public data) and unit tests.

## Validated non-errors (checked and not flagged)

- ANOVA/projection theorem and equality condition are mathematically correct conditional on the completed grid; basis dimensions 76/2166/27436/130321, 2243/157757, 29679, 160000 are exact.
- GB1 raw-fitness fractions 0.185603/0.429308/0.308366/0.076723, ≥3 share 0.385089, ceiling 0.614911 reproduce exactly from public CSV under mean completion; 149,361 measured + 10,639 missing = 160,000. `0.385089` is a conditional mean-completed-grid value, not a true-landscape floor.
- FWAA is the unique measured maximum (8.76196565571; WT=1.0; 8.762×); pairwise fit does not identify it (rank ~143); order-≤3 projection/fits rank it 8th (top WWLG); only an underdetermined in-sample FLIP fit including FWAA ranks it 1st.
- KaiB PDB counts (2QKE six chains; 5JYT 20 models; 106-residue construct replacing WT 99–108 with tag 99–106), core 94.9% identity, 9.21045 Å core-98 RMSD (9.01008 Å at 97; 8.57469/8.72111 Å at two 94-residue conventions), AdK RMSD 7.1307 Å, Table 22 Pearson r=0.98374, closed-only −0.55173 and LID 122–159/NMP 30–67 boundaries, GB1 Table 12/19/20/22 arithmetic, and ARC scorecard totals/mean/final-five/replays verified.
- Discrepancy C=1 witness valid; no length-12 sequence; 33 valid prefix states including empty; LABS Barker merit factors 49/6, 121/10, 169/12 and plotted optima n=3–27 match published Bauke–Mertens values within plot resolution; 2^N/N² arithmetic; +36.84% discrepancy margin; 404/1,264 = 68.04%; 1,264 direct additions/48-rank/4,096/112 structure independently verified from AlphaEvolve factors; only Seed IQ's 404-addition schedule and witnesses unverified. AlphaEvolve 0.3889526 reproduced from public notebook.
- AlphaFold 3 training schedule 256 A100s × 20 days = 122,880 A100-h; inference 62–2,547 s = 1.03–42.45 min; AlphaFold 2 speed 4.9–18,824 s; FastFold 33,792 TPUv3 core-hours; OpenFold ~50,000 A100-h; OpenAI page exists; Anthropic page scope verified; ARC API/replay numbers; companion fidelity/composition numbers (0.9921/0.0118/22,500/W=−0.500/+0.250/156+6 qubits); Table 12 scaling arithmetic at $1.60/QPU-s (matches IBM 2026 PAYG $96/min); NS 97.3% ratio; Yang–Mills two printed endpoints/limit/half-floor arithmetic; Table 17 reproduction with +0.01 shift; Table 21 endpoint arithmetic; Table 19 rounding/no-single-rule verified; FeMoCo 3U7Q MoFe7S9C composition.

## Rejected false positives / corrections from wave-2 red-teaming

- **ARC replays (Issue 027):** earlier “not fetched/verified / order unverifiable” wording superseded; recordings are public and confirm final-five order/frames. The remaining 027 defect is Minor (sub-100 levels and “official” wording).
- **Issue 005:** `0.40070` is five-decimal rounding of the conjectured lower-bound value `0.400695372…`, not evidence of a construction exceeding the bound; core “ceiling” error stands.
- **Issue 013:** only two endpoints are printed; six intermediates are formula-derived; fixed physical size is ℓ=1 with a=1/L. `2.193245` is exactly half [3]’s floor and explains no derivation.
- **Issue 024:** conflicting order≤3 values resolved as solver/basis sensitivity; converged default split ~0.8795–0.8809, min-norm 10% ranges −0.20 to +0.29, all far below +0.666; no single signed “plain OLS” value is quoted.
- **Issue 026:** 6%/18% are reproducible as maximum within-ensemble pairwise Jaccard turnover (Cα 8 Å/sep>2), but mixed with cross-state pairs for 21/70/73; p.36/37 distinguish 0.5003 vs 0.5022; only Table 20’s 0.501 unassigned.
- **Issue 032:** literal distance-clustering sentence is true; only minor undefined-operator/baseline caveat remains.
- **Issue 034:** body discloses 1160 and quantum n=4–20 vs proofs n=3–27; 520 witness unpublished; no prior LABS citations; plotted optima match published values.
- **Issue 044:** lower endpoint is 3.42 reported SD above switched mean; upper endpoint is 1.48 SD below ground mean; tension dissolves if “sd” means SEM; raw coordinates absent.
- **Issue 036:** duplicate of Issue 012 caption bullet; merged, not double-counted.
- **Dropped candidate findings:** self-certifying commit disclosure (transparent, p.16), AlphaFold “trained on PDB / one predicted structure” shorthand (immaterial overlap with 035), “easy split lifts all models together” (already rejected in 024). GB1 autonomous-reform process claim held `[UNVERIFIED]` under the proprietary boundary (not a defect).
- **LABS 4–20 vs 3–27 ranges** are internally consistent (17 quantum energies, 25 proven lengths), not a contradiction.
- **Ruzsa U1 raw ratio 1.188048** is arithmetically correct under the paper’s raw definition; the defect is problem-constant conflation, omission of U2 raw 1.2016 / 6.44 1.1584 / known 1.2715, and cap misreading.
- **9.21 Å KaiB RMSD and 94.9% core identity** are verified; the defect is undisclosed mutations/tag, full 88.9% identity, and inconsistent 94/98-residue/9.01 Å framing.
- **Table 12 scaling** is internally consistent given the anchor; “measured” label, undefined KaiB+KaiC row, per-lane variation, and linear-scaling assumption are the issues.
- **Table 17** values reproduce with raw mean completion then `(Fitness+0.01)^−1/2`; the completion-order/scale defect and unstated zero handling/shift are the issues.
- **Table 18 gain/70% residual reduction**, **Table 22 correlation**, **AlphaFold resource arithmetic**, **Fig. 30 displayed-gap rounding interval**, **Table 19 8× ratio** are arithmetically correct.
- **FLP citation [12]** is real and correctly identified; application/wording is imprecise, not fabricated. **Luhmann** full text does not contain the cited “third-order” argument; **Umpleby** numbering claim remains `[UNVERIFIED]` behind login.
- **Companion [1] fidelity/composition** numbers match; [1] itself is internally inconsistent on “no distillation” vs 15-to-1 compile-time distillation.

## Access limits / `[UNVERIFIED]`

- Withheld Seed IQ operators/matrices, governance, memory, self-verification, selection traces, GB1 splits/models, and methods (Issue 001).
- Public witnesses/certificates not provided for discrepancy-520, LABS sequences/verification tree, rank-48 404-addition schedule, Ruzsa product/GFTQC run, 0.40070 distribution, KaiB/AdK operator spectra/matrices/oracle, GB1 splits/models, or QPU job records.
- Companion [38] FeMoCo and [40] AIX ARC timing/implementation records lack public locators. Public supplements for [1] (Zenodo 20680917) and [3] (Zenodo 22226553) exist but are unlinked from the main deposit; [3]’s public Lean package lacks the claimed closed finals/certificates/27-theorem table and was not proof-checked in Lean.
- Five Figure 33 landscapes lack sources/data; β-lactamase/E. coli lack disclosed transform/denominator; Figure 33 values remain partly `[UNVERIFIED]`.
- Some companions and outputs are same-author, self-published non-peer-reviewed preprints; [3]/[36] external validation claims were not accepted; no third-party replication located.
- Zenodo/API/URLs/replays are snapshots captured 2026-12-27; live pages may change.
