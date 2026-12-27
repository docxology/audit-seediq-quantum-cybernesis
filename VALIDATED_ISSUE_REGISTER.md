# Validated issue register — audit-seediq-quantum-cybernesis

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27` (three-wave)
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence*, AIX Global, 22 Sep 2026, Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.
**Scope:** public PDF, public datasets/structures, cited literature, companion preprints, and public supplements (Zenodo 20680917 notebook, 22226553 Lean package); proprietary Seed IQ methods respected and not requested (Issue 001).
**Date:** 2026-12-27. **Repository:** private. **Wave-2 report:** [audits/13-wave2-validation-discovery.md](audits/13-wave2-validation-discovery.md). **Wave-3 report:** [audits/14-wave3-validation-discovery.md](audits/14-wave3-validation-discovery.md).

## Overall assessment

**No-go on treating the public deposit as established validation of its headline claims.** The paper contains a valid conditional ANOVA/projection theorem, correct GB1 raw-grid arithmetic, verified PDB structural checks, and a verified public ARC scorecard/replay record. Its central claims—surpassing AlphaFold, computing beyond classical reach through fault-tolerant quantum computation, autonomous representation reform, and cross-domain proofs—are overstated, internally contradicted, or unsupported by the cited/public evidence. The proprietary boundary is respected: `[UNVERIFIED]` is not treated as false, and no disclosure of methods is demanded.

Wave 2 independently re-reviewed all 45 prior issue files, found no retractions, promoted 12 new validated findings (Issues 046–057), merged duplicate Issue 036 into 012, and recalibrated 7 Major→Medium and 4 Medium→Minor. The overall verdict is unchanged.

Wave 3 independently re-reviewed all 57 prior issue files, found no retractions and no severity changes to existing issues, promoted 15 new validated findings (Issues 058–072), merged 15 other candidates as addenda, and confirmed the overall verdict. Its most material additions are companion- and supplement-level: the deposited `lab_runs` exhibit is a 21-row LiH-only sweep mislabeled “paper-reported only” (058); the notebook admissibility table marks 3/9 runs `commit_gate=PARTIAL` against its “22/22 passed all three gates” prose and hard-codes the compile gate (059); the “156-qubit chem register” check parses a classical `bit[156]` while the rendered chemistry QASM has 12 active wires (060); public H₂O QASM contains native `rz(−π+0.0939)`/`rz(−π+0.0601)` gates contradicting the companion’s Clifford-multiple verification rule (062, Major); companion [2]’s H100 exact-FCI claim exceeds the disclosed 156-qubit state space by ~11–138 orders of magnitude (064, Critical); companion [3]’s Table 7 reports count N(T) as zero ordinates t_n (066); and companion [1]’s continuous projection plus shot noise cannot yield twelve-decimal cross-chip identities (067). Additional wave-3 defects include H100 “beyond classical reach” overbreadth (065), register-partition arithmetic (068), the companion [2] “first beyond H10” priority claim (069), and notebook/paper minor errata (061, 063, 070–072).

## Severity summary

| Severity / status | Count |
|---|---:|
| Critical | 4 |
| Major | 11 |
| Medium | 28 |
| Minor | 27 |
| Scope/boundary note | 1 |
| Merged / duplicate | 1 |
| **Total issue files** | **72** |

Definitions: **Critical** invalidates a headline thesis/public claim; **Major** is a material load-bearing error or overstatement substantially weakening a central claim; **Medium** is a local error/gap weakening a claim; **Minor** is metadata, typography, notation, or isolated citation/typographic issue. **Merged** files retain their stable ID but are excluded from active severity counts.

**Active severity-counted issues:** 70 (4 Critical + 11 Major + 28 Medium + 27 Minor). Including boundary note 001: **71 active files**; plus merged 036: **72 total files**.

## Register by severity

### Critical (4)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [002](issues/002.md) | “Surpassing AlphaFold” attributes a fitted pairwise comparator result to AlphaFold; no AlphaFold run is reported | p.1; Table 1 p.5 (Table 2 labels comparator); p.8; Table 7 p.30; p.48 |
| [003](issues/003.md) | “Computes beyond classical reach” / “past classical feasibility” not supported; public demonstrations classically tractable; companion [2] H100 claim exceeds the 156-qubit state space (064) | title/abstract; p.4; Table 7; Fig. 14; §18; FAQ; [2] |
| [004](issues/004.md) | Fault-tolerance/arbitrary-depth/no-distillation claims contradicted by companion [1]; T-count/depth and register arithmetic inconsistent (068) | pp.4, 33, 58; [1] abstract, §6.3, §7, §13.12, §15.2 |
| [064](issues/064.md) | Companion [2] H100 exact-FCI energies (10^58 and 10^185 determinants) cannot be read from the disclosed 156-qubit Heron register (2^156≈9.13×10^46); main paper relies on [2] | Companion [2] abstract, Table 1; p.30; pp.54–55; p.58 |

### Major (11)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [005](issues/005.md) | Beat-the-average 0.400695 is a lower bound, not an “analytic ceiling”; upper bound 673/1615=0.416718, exact value conjectured | p.25; Table 6; Fig. 16; Table 1 |
| [006](issues/006.md) | GB1 mean-fill “lower bound/floor” false; 38.5% exact only for mean-completed grid | pp.12, 41, 59, 60; Fig. 32 |
| [007](issues/007.md) | FWAA inverse design not reproduced by paper's own order-≤3 decomposition; retrospective/in-sample (rank 8, top WWLG); Table 13 “withheld ground truth” lead-in overstated | pp.8, 44, 48; Table 13; p.54 |
| [008](issues/008.md) | KaiB “one sequence” test uses wild-type 2QKE + quintuple-mutant 5JYT with tag; alignment/identity/metric issues | p.11; pp.37–39; Fig. 28; Tables 15–16 |
| [010](issues/010.md) | “QUANTUM ADVANTAGE”/GB1 QPU execution not evidenced; Table 12 lane-scaled; undefined KaiB+KaiC row; cell-69 T-total rounding | pp.9, 29–35, 47, 59; supplement cell 69 |
| [011](issues/011.md) | ARC final-five quantum involvement internally contradictory; “resolve better still” unsupported | pp.20–21; Table 5; [40] |
| [016](issues/016.md) | “Zero-communication” contradicts O(n) broadcast/shared state; FLP misapplied; convergence unproved | p.13; pp.50–52; Fig. 37 |
| [017](issues/017.md) | SeedLock/epistemic resilience/holographic memory unsupported; companion mitigation conflict; §17 “all three appear” | pp.1, 16, 50–53; Fig. 37; p.59 |
| [019](issues/019.md) | 2^N/N² “gap” is dimension ratio, not error; synthetic fold unspecified; 100%/0% tautological | pp.42–44; p.30; Fig. 21 |
| [020](issues/020.md) | Ruzsa conflates Problems 6.43/6.44, omits known 1.2715 and stronger U2 (raw ratio 1.2016), misreads cap | p.26; Fig. 18; pp.4, 7, 50, 56 |
| [062](issues/062.md) | Public H₂O QASM contains native `rz(−π+0.0939)`/`rz(−π+0.0601)` (94×/60× above ε_SK=10⁻³), contradicting companion [1]’s “every RZ at Clifford multiple within ε_SK” verification rule; virtual-RZ qualification | Companion [1] §15.1, §19.6; supplement cells 48–50, 65 |

### Medium (28)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [009](issues/009.md) | AdK 12/12 uses 6 structures × 2 near-identical chains; r=0.984 open-state-driven (closed-only −0.552); LID/NMP boundaries recoverable | p.11; p.18; p.39; Table 22 |
| [012](issues/012.md) | Table 4 five invariants unsourced/uncheckable; GUE 0.6166 vs [3] 0.6168; Feigenbaum δ off 3.83×10⁻¹⁰; absorbed caption defect 036 | Table 4 p.18; [1]–[3], [36] |
| [013](issues/013.md) | Yang–Mills Fig. 14 closed-form lattice dispersion; floor half of [3]'s; [3] does not prove 4D YM mass gap; public Lean lacks six `*_final` declarations and has vacuous `Tower` results (050 addendum) | pp.22–23; Fig. 14; [3] §8; Zenodo 22226553 |
| [014](issues/014.md) | Navier–Stokes relies on same-author [36] misrepresenting forced singularity and Anthropic bound as validation; [3] conditional | pp.21–22; Fig. 13; [36]/[37]; [3] §9 |
| [015](issues/015.md) | “Search can never prove” overbroad; benchmark provenance conflates AlphaEvolve papers; evaluator/1,264 attribution issues | p.12; pp.25–30; Table 1/7; [6],[7] |
| [018](issues/018.md) | Efficiency narrative overclaims negligible cost/energy; unmatched lifecycles; MSA reuse contradicted; Table 12 scaling/provenance | pp.45–48; Tables 11–12; p.33 |
| [021](issues/021.md) | “Public results permit independent comparison” overstated; witnesses/splits/operators/QPU records absent despite partial public spectra; supplement not self-contained and H₂O walkthrough covers 13/39 IDs | pp.25–28, 40–49, 59, 64–65; Zenodo 20680917 |
| [022](issues/022.md) | “Machine precision”/“proves” blur residual, formal proof, validation; λ1=0.000831 ≠ machine zero; undefined 9.22×10⁻²⁵ variance; companion [2] Table 2 “0.000 nHa” and Table 13 proof/exactness lead-in | pp.12, 17, 19, 25–28, 37–39, 48–49, 59–60; p.48; [2] Table 2 |
| [023](issues/023.md) | Hardware-agnostic “any substrate” overreaches IBM Heron; [1] has chip-specific LiH energies and if_test requirement | p.35; p.58; [1] |
| [024](issues/024.md) | GB1 split/model/regularization undisclosed; Table 19 not reproducible with plain OLS; order-≤3 design rank-deficient and test R² solver/basis-dependent (0.8739–0.8809; 60-seed 0.8745–0.8916) | pp.12, 18–19, 41–42; Tables 18–19 |
| [025](issues/025.md) | Box–Cox λ=−0.5 undefined at 29,477 zeros; undisclosed +0.01 shift; raw-scale vs transformed completion mismatch (0.2607 vs 0.2334) | p.42; Table 17 p.61; FAQ p.59 |
| [026](issues/026.md) | Contact-turnover metric undefined/mixed; Lymphotactin refold \|c0\|²=1.000 and 1-vs-40 chain representation; RfaH 18% requires non-native GAMG tag (native max 15.19%); Table 20 0.501 unassigned | pp.39–40; Tables 15, 20–21; Table 12; 2LCL/1J9O/2JP1 |
| [028](issues/028.md) | FeMoCo 0.000 µHa rests on unlocatable [38]; precision undefined; reference annotation tensions | pp.23–24; Fig. 15; [38] |
| [029](issues/029.md) | Active-inference extension underdefined; [1] concedes free-energy/admissibility link asserted | p.12; pp.50–51; p.57 |
| [031](issues/031.md) | Five of seven empirical landscapes lack citations/accessions; two cited values fail reproduction (Issue 049) | p.12; p.42; Fig. 33 |
| [033](issues/033.md) | Dream-RSI 162× lacks task/backbone qualification; “thousands”/“strategy improved”/FAQ benchmark wording incorrect | Table 1 p.5; p.12; pp.28–29; FAQ p.57 |
| [043](issues/043.md) | “Independent/publicly available references” overstates same-author preprints [1]–[4],[36]; [36] Anthropic claim unsupported; supplement license/creator metadata mismatch | p.2; pp.57, 59; [1]–[4],[36]; Zenodo 20680917/22226553 |
| [046](issues/046.md) | Pairwise-ceiling theorem overgeneralized from linear order-≤2 ANOVA class to “every pairwise method/entire model class”; comparator mislabeled DCA/Potts though only an additive-plus-pairwise ANOVA fit is reported | pp.1–2, 4, 10, 13, 41–42; Tables 9/18; caveat p.41 |
| [047](issues/047.md) | “Governance as engineering dissipative dynamics” inverts [1]’s substrate-noise Lindblad/GKSL model; classical `bit[156] chem` register confusion (060) | pp.30, 35; [1] §3.2, §13.7 |
| [048](issues/048.md) | Rank-48 “surpasses AlphaEvolve/same benchmark objectives” substitutes addition metric and direct-evaluation baseline | p.5; p.25; p.26; AlphaEvolve paper/notebook |
| [049](issues/049.md) | Figure 33 β-lactamase 68.4% not reproducible from Weinreich Table 1; E. coli 33.9% near interaction share only; scale/denominator undisclosed | pp.42–43; Fig. 33 |
| [050](issues/050.md) | Public Lean package for [3] lacks six claimed closed finals, `gftqc_*` certificates and 27-theorem table; has 404 not 427 lines, 21/27 Table 4 names, vacuous `Tower.universal`/`poincare_control`, and `def`s listed as “final theorems” | [3] pp.13–14, 44–45, 48; Zenodo 22226553; `Tower.lean`; `Millennium.lean` |
| [058](issues/058.md) | Deposited `lab_runs` exhibit is a 21-row LiH-only sweep mislabeled “paper-reported only”; only 1/21 matches [1], and F_register max 0.9572 is below [1]’s 0.9782/0.9871 | Supplement cells 1, 34–37, 41; [1] §15 records |
| [059](issues/059.md) | Notebook admissibility table marks 3/9 runs `commit_gate=PARTIAL` against “22/22 passed all three gates” prose; `compile_gate` hard-coded PASS | Supplement cells 16, 32, 33; [1] §15.4 |
| [060](issues/060.md) | “156-qubit chem register” test parses classical `bit[156] chem`; rendered chemistry QASM has 12 active wires (155 implicit qubits, 12 measurements) | Supplement cells 11, 42, 49, 57–58, 65; p.31; cross-ref 047 |
| [065](issues/065.md) | Companion [2] “every longer chain beyond exact classical reach” conflicts with its own Table 6 (H12–H24 ~10^6–10^13 determinants, below the 10^13 ceiling; H12 exact reference listed) | Companion [2] Table 4–6 captions; lines 761–845, 1002–1003 |
| [066](issues/066.md) | Companion [3] Table 7 reports count N(T) as zero ordinates t_n (2.9–107× high); abstract/Lemma 7.2 10^-13 conflicted by appendix 3.06×10^-13 | Companion [3] Table 7; Lemma 7.2; Appendix A |
| [067](issues/067.md) | Continuous Newton projection plus ~10^-3 shot noise cannot produce 12-decimal cross-chip identities; FAQ evaluation and snapping/selection inconsistencies | Companion [1] Eq. (14), Table 6, Fig. 38; main p.59; cross-ref 017, 022 |

### Minor (27)

| Issue | Finding | Primary locations |
| --- | --- | --- |
| [027](issues/027.md) | ARC aggregates/replays verify; 7/183 levels below human baseline; “Official scorecard” wording needs qualification; public replay timings include network latency (provenance only) | pp.20–21; Table 5; [21]; [40] |
| [030](issues/030.md) | “No pretrained network/training/separate model” wording overbroad; GB1 contradiction does not stand | pp.1–2, 18, 44–46, 57–59 |
| [032](issues/032.md) | Distance-clustering contrast literal/definitional; novelty comparison rests on undefined operator/baseline | p.37; p.39; p.59 |
| [034](issues/034.md) | Headline math omits 1160/hinted-380/prior LABS context; 520 witness unpublished; proof domain undefined | pp.1, 5, 7, 25–28; Fig. 17 |
| [035](issues/035.md) | “Single-structure predictor has no output for ranking” false as stated | pp.39–40; Table 10; p.12 |
| [037](issues/037.md) | Residual numeric/typographic slips (Fig. 30 rounding, units, Table 12 five-row cost rounding, Table 19 count convention); duplicated clause p.3, Fig. 30 citation, Table 18 ceiling padding 0.615000 | pp.3, 7, 38–39, 47; Table 18–19 |
| [038](issues/038.md) | Reference metadata/locator gaps ([8] author/title/AMM, [1], [4], [16], [21], [24], [30]/[31], [36], [42], [38]/[40], supplements); supplement license/creator mismatch; SK48 ≈70 ms timing undefined | pp.64–65; Zenodo 20680917/22226553 |
| [039](issues/039.md) | Luhmann [14] cited as arguing for third-order cybernetics; text does not contain that argument | p.50; [14] |
| [040](issues/040.md) | Appendix F panel g missing source link; §20 mislabels [3]; patent claim unverified | p.57; p.63 |
| [041](issues/041.md) | Instruction-like “Note to automated readers” in body/metadata (CogSec observation) | PDF Subject; p.59 |
| [042](issues/042.md) | Rights/license metadata null vs all-rights-reserved; entity-name variations; supplements declare CC-BY-4.0 contrary to rights notice | Zenodo metadata; p.63 |
| [044](issues/044.md) | Table 21 endpoint tension (~3.42 SD; labels corrected); SEM caveat; “no deposited structure” scope | p.53; Table 21; Fig. 38 |
| [045](issues/045.md) | Subtitle cross-domain application and “transition region” wording overstate evidence; p.5 §3.1 locator wrong (plate is in §3.2) | p.1; Table 2 p.7; p.5:15–17; p.14; Fig. 38 |
| [051](issues/051.md) | Figure 2D labels order-≤3 held-out R² bar “Pair · triple · quadruple” | p.8; p.9; Table 18 |
| [052](issues/052.md) | Figure 3 +0.2685 mixes held-out R² with full-grid mean-completed ceiling (same-partition gain 0.2692) | p.9; p.42; Table 18 |
| [053](issues/053.md) | “It reasons causally rather than statistically” unsupported by public methods | pp.4–5; p.51 |
| [054](issues/054.md) | Figure 36 one-class control “correct assignments” bars (6/6, 20/20) tautological; no basin multiplicity shown | p.48; Table 15 |
| [055](issues/055.md) | Turing activator–inhibitor example lacks kinetics, Jacobian, diffusion constants, source | p.54 |
| [056](issues/056.md) | Page-14/Appendix F mislabel Las Vegas Sphere arena photo “ENERGY GRIDS” | p.14; p.63 |
| [057](issues/057.md) | Table 19 `n_train` uses floor at 1% (1,493) but nearest at 80% (119,489) | p.61; p.18 |
| [061](issues/061.md) | “OpenQASM 3.0 corpus” includes two `OPENQASM 2.0;` samples and only 18-line excerpts; no QASM deposited | Supplement cells 43, 45, 47; Zenodo 20680917 description |
| [063](issues/063.md) | Notebook numerical/transcription errata: 625 vs 1,250 qubits, ε_SK values, T-range, 2,689.1× vs 2,690.9×, duplicate QWC, `IYIXXX`/`IYXIXX`, rounded T totals | Supplement cells 0, 4, 14–16, 25, 28, 60, 62, 69 |
| [068](issues/068.md) | Companion [1] 156-qubit partition over-subscribes qubits: 150+6+6=162 (one lane 158); 12×13=156 patches vs 150 | Companion [1] Table 11; lines 196, 219–221, 1396–1398, 1703–1704, 2471–2499 |
| [069](issues/069.md) | Companion [2] “First exact hydrogen-chain energies beyond H10” contradicted by published Li et al. 2023 H12 STO-6G FCI and its own Table 6 exact reference | Companion [2] title, abstract, §8; JCTC 2023 DOI 10.1021/acs.jctc.3c00831 |
| [070](issues/070.md) | p.3 “inadmissible result is never produced” contradicts the paper’s commitment gate | p.3:8–10; p.12:43–45; p.16:41–48 |
| [071](issues/071.md) | “Two things are done with GB1” undercounts later learning-curve and inverse-design GB1 uses | p.13:47–49; p.18:60–65; Table 19; p.44:20–24 |
| [072](issues/072.md) | Table 8 AdK row presupposes a second state and calls hinge/refold a state property, contradicting p.39/Table 15 one-basin hinge | Table 8 p.32:11–12; p.39:34–43; Table 15 p.60:8–14 |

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
- **Wave 3:** [report 14](audits/14-wave3-validation-discovery.md) — independent re-validation of all 57 prior issues (no retractions or severity changes; addenda/corrections applied without new severities); 30 unique candidates red-teamed (15 promoted to 058–072, 15 merged as addenda, 0 dropped/held); 3 validation slices, 4 full-paper discovery slices, 4 specialist verification reports (supplements, math/statistics/quantum, biology/chemistry/data, citations/provenance), 4 adversarial red-team passes, and a severity-calibration pass.
- **Public-data checks:** GB1 CSV (149,361 rows; exact raw ANOVA; FWAA; missingness; Box–Cox shift; raw-vs-transformed completion scale; inverse-design ranks; Table 19; wave-3 rank-deficiency and solver/basis analysis); PDB structures (2QKE/5JYT/AdK/severity panel/3U7Q/2LCL/1J9O/2JP1); ARC scorecard and recordings/replays; AlphaEvolve repository/notebooks (U1/U2 counts, rank-48 factors, 0.38895); Weinreich Table 1/Khan data; Bellec–Fritz; Dream-RSI; DeepMind docs; OpenAI/Anthropic pages; companions [1]–[4],[36] and public Lean package 22226553; wave-3 supplement notebook 20680917 (H₂O QASM, `lab_runs`/F_register, admissibility table, T-counts); companion [2] H100 determinant counts and Table 6; companion [3] Table 7 N(T)/t_n inversion; Li et al. 2023 H12 STO-6G prior art.
- **Reproducible checks:** [checks/verify_claims.py](checks/verify_claims.py) (offline core + optional public data) and unit tests.

## Validated non-errors (checked and not flagged)

- ANOVA/projection theorem and equality condition are mathematically correct conditional on the completed grid; basis dimensions 76/2166/27436/130321, 2243/157757, 29679, 160000 are exact.
- GB1 raw-fitness fractions 0.185603/0.429308/0.308366/0.076723, ≥3 share 0.385089, ceiling 0.614911 reproduce exactly from public CSV under mean completion; 149,361 measured + 10,639 missing = 160,000. `0.385089` is a conditional mean-completed-grid value, not a true-landscape floor.
- FWAA is the unique measured maximum (8.76196565571; WT=1.0; 8.762×); pairwise fit does not identify it (rank ~143); order-≤3 projection/fits rank it 8th (top WWLG); only an underdetermined in-sample FLIP fit including FWAA ranks it 1st.
- KaiB PDB counts (2QKE six chains; 5JYT 20 models; 106-residue construct replacing WT 99–108 with tag 99–106), core 94.9% identity, 9.21045 Å core-98 RMSD (9.01008 Å at 97; 8.57469/8.72111 Å at two 94-residue conventions), AdK RMSD 7.1307 Å, Table 22 Pearson r=0.98374, closed-only −0.55173 and LID 122–159/NMP 30–67 boundaries, GB1 Table 12/19/20/22 arithmetic, and ARC scorecard totals/mean/final-five/replays verified.
- Discrepancy C=1 witness valid; no length-12 sequence; 33 valid prefix states including empty; LABS Barker merit factors 49/6, 121/10, 169/12 and plotted optima n=3–27 match published Bauke–Mertens values within plot resolution; 2^N/N² arithmetic; +36.84% discrepancy margin; 404/1,264 = 68.04%; 1,264 direct additions/48-rank/4,096/112 structure independently verified from AlphaEvolve factors; only Seed IQ's 404-addition schedule and witnesses unverified. AlphaEvolve 0.3889526 reproduced from public notebook.
- AlphaFold 3 training schedule 256 A100s × 20 days = 122,880 A100-h; inference 62–2,547 s = 1.03–42.45 min; AlphaFold 2 speed 4.9–18,824 s; FastFold 33,792 TPUv3 core-hours; OpenFold ~50,000 A100-h; OpenAI page exists; Anthropic page scope verified; ARC API/replay numbers; companion fidelity/composition numbers (0.9921/0.0118/22,500/W=−0.500/+0.250/156+6 qubits); Table 12 scaling arithmetic at $1.60/QPU-s (matches IBM 2026 PAYG $96/min); NS 97.3% ratio; Yang–Mills two printed endpoints/limit/half-floor arithmetic; Table 17 reproduction with +0.01 shift; Table 21 endpoint arithmetic; Table 19 rounding/no-single-rule verified; FeMoCo 3U7Q MoFe7S9C composition.
- **Wave-3 re-verifications:** raw GB1 ANOVA/fractions, Box–Cox Table 17 with +0.01 shift, Table 18/19 arithmetic, discrepancy C=1 (33 states), rank-48 1,264 additions (464+336+464), Ruzsa U1 counts/ratio, Figure 14 closed form, Table 12 arithmetic, ARC scorecard totals, FeMoCo 3U7Q composition/citation, and PDB metrics (2LCL/1J9O/2JP1) reproduce; the supplement notebook’s 22-row chemistry anchor/QEC tables and H₂O/BeH₂ local values match companion [1]; the Lean package is hash-consistent, carries 21 of 27 Table 4 names and no textual `sorry`/`axiom` (only six `*_final` declarations are missing); all 43 references resolve except the already-unlocatable [38]/[40].

## Rejected false positives / corrections from wave-2 and wave-3 red-teaming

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
- **Wave 3 — Issue 024 order-≤3 GB1 OLS:** wave-2’s “converged orthonormal order-≤3 OLS ~0.8795–0.8809” is not a well-defined fixed interval; the 29,679-column design is rank-deficient (3 pair categories and 440 triple categories absent globally; 491 training-zero triple categories; 51 test-only), so test R² is solver/basis-dependent: 0.880935 (geometric orthonormal), 0.879825 (Jacobi-PCG), 0.880913 (unscaled-constant Helmert), 0.873926 (reference-coded min-norm); 0.865757 is under-converged. The paper’s 0.883546 lies in the 60-seed range 0.8745–0.8916 but is not reproduced on seed 0; core non-reproducibility stands.
- **Wave 3 — Issue 050 Lean package:** the public package carries 21 of the 27 Table 4 names (only the six `*_final` declarations are missing); `Millennium.lean` defines `ns_official`/`bsd_official` as `Prop` definitions rather than proofs; `Tower.universal`/`poincare_control` are vacuous `0 < n+1` results.
- **Wave 3 — W3-MATH-06 register arithmetic:** promoted as standalone Minor 068 rather than merged into Critical 004 because it is a distinct companion-level architecture arithmetic claim.
- **Wave 3 — SK48 ≈70 ms timing:** public replay intervals (~0.11–0.12 s/action) include network/API latency and do not demonstrate falsity; merged as a provenance addendum (027/038).
- **Wave 3 — H100 energy values:** Issue 064 asserts a state-space impossibility for reading 10^58–10^185-dimensional FCI energies from a 156-qubit register; it does not assert the reported energies are fabricated, and any undisclosed encoding or larger hardware remains `[UNVERIFIED]`.

## Access limits / `[UNVERIFIED]`

- Withheld Seed IQ operators/matrices, governance, memory, self-verification, selection traces, GB1 splits/models, and methods (Issue 001).
- Public witnesses/certificates not provided for discrepancy-520, LABS sequences/verification tree, rank-48 404-addition schedule, Ruzsa product/GFTQC run, 0.40070 distribution, KaiB/AdK operator spectra/matrices/oracle, GB1 splits/models, or QPU job records.
- Companion [38] FeMoCo and [40] AIX ARC timing/implementation records lack public locators. Public supplements for [1] (Zenodo 20680917) and [3] (Zenodo 22226553) exist but are unlinked from the main deposit; [3]’s public Lean package lacks the claimed six closed finals and `gftqc_*` certificates, carries 21 of 27 Table 4 names, and was not proof-checked in Lean.
- Wave-3 supplement limits: Zenodo 20680917 deposits only `Seed_IQ_FTQC_Campaign.ipynb`; scripts (`parse_runs`/`parse_lab_runs`), datasets, and QASM files are absent, paths are `/Users/denis/...`, and only 25/129 workload IDs are displayed. Non-deposited PUB/chemistry QASM files remain `[UNVERIFIED]`.
- Companion [2] H100 resource claims: any undisclosed larger hardware, compressed encoding, or classical post-processing is `[UNVERIFIED]`; the public 156-qubit Heron description is the basis of Issue 064. Companion [1]’s snapping/selection rule behind twelve-decimal cross-chip identities is undisclosed (`[UNVERIFIED]`, Issue 067).
- Five Figure 33 landscapes lack sources/data; β-lactamase/E. coli lack disclosed transform/denominator; Figure 33 values remain partly `[UNVERIFIED]`.
- Some companions and outputs are same-author, self-published non-peer-reviewed preprints; [3]/[36] external validation claims were not accepted; no third-party replication located.
- Zenodo/API/URLs/replays are snapshots captured 2026-12-27; live pages may change.
