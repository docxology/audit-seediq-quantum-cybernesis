# Validated issue register — audit-seediq-quantum-cybernesis

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27` (four-wave)
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence*, AIX Global, 22 Sep 2026, Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.
**Scope:** public PDF, public datasets/structures, cited literature, companion preprints, and public supplements (Zenodo 20680917 notebook, 22226553 Lean package); proprietary Seed IQ methods respected and not requested (Issue 001).
**Date:** 2026-12-27. **Repository:** private. **Wave-2 report:** [audits/13-wave2-validation-discovery.md](audits/13-wave2-validation-discovery.md). **Wave-3 report:** [audits/14-wave3-validation-discovery.md](audits/14-wave3-validation-discovery.md). **Wave-4 report:** [audits/15-wave4-validation-discovery.md](audits/15-wave4-validation-discovery.md).

## Overall assessment

**No-go on treating the public deposit as established validation of its headline claims.** The paper contains a valid conditional ANOVA/projection theorem, correct GB1 raw-grid arithmetic, verified PDB structural checks, and a verified public ARC scorecard/replay record. Its central claims—surpassing AlphaFold, computing beyond classical reach through fault-tolerant quantum computation, autonomous representation reform, and cross-domain proofs—are overstated, internally contradicted, or unsupported by the cited/public evidence. The proprietary boundary is respected: `[UNVERIFIED]` is not treated as false, and no disclosure of methods is demanded.

Wave 2 independently re-reviewed all 45 prior issue files, found no retractions, promoted 12 new validated findings (Issues 046–057), merged duplicate Issue 036 into 012, and recalibrated 7 Major→Medium and 4 Medium→Minor. The overall verdict is unchanged.

Wave 3 independently re-reviewed all 57 prior issue files, found no retractions and no severity changes to existing issues, promoted 15 new validated findings (Issues 058–072), merged 15 other candidates as addenda, and confirmed the overall verdict. Its most material additions are companion- and supplement-level: the deposited `lab_runs` exhibit is a 21-row LiH-only sweep mislabeled “paper-reported only” (058); the notebook admissibility table marks 3/9 runs `commit_gate=PARTIAL` against its “22/22 passed all three gates” prose and hard-codes the compile gate (059); the “156-qubit chem register” check parses a classical `bit[156]` while the rendered chemistry QASM has 12 active wires (060); public H₂O QASM contains native `rz(−π+0.0939)`/`rz(−π+0.0601)` gates contradicting the companion’s Clifford-multiple verification rule (062, Major); companion [2]’s H100 exact-FCI claim exceeds the disclosed 156-qubit state space by ~11–138 orders of magnitude (064, Critical); companion [3]’s Table 7 reports count N(T) as zero ordinates t_n (066); and companion [1]’s continuous projection plus shot noise cannot yield twelve-decimal cross-chip identities (067). Additional wave-3 defects include H100 “beyond classical reach” overbreadth (065), register-partition arithmetic (068), the companion [2] “first beyond H10” priority claim (069), and notebook/paper minor errata (061, 063, 070–072).

Wave 4 independently re-reviewed all 72 prior issue files, found no retractions and no severity changes to existing issues, promoted 12 new validated findings (Issues 073–084: 7 Medium, 5 Minor), merged 18 candidates as addenda/corrections, and held 2 candidates; it also dropped the wave-4 PublicData “OCR misread” correction to Issue 049 after primary-scan verification confirmed the original 32/23 values and 0.12451/0.25729 figures. Its most material additions are companion- and supplement-level: companion [1] inverts Google Willow’s below-threshold error-suppression direction (073); says vetoed terms are excluded from the committed sum yet reports byte-identical energies across different accept sets (074); its QEC d=5 headline rests on 3 trials while the d=1 row mixes a binary pass-rate into a LER column (076); companion [4]’s 19,412 opt/s throughput conflicts with its own tens-of-seconds commits and 40–156 qubits per pricing instance (075); the public d=3 “surface-code” QASM declares only 4 syndrome bits and a 9+4 structure (077); companion [3]’s Hilbert–Pólya phase collapses to an arithmetic ladder (078), its P≠NP proof-complexity bridge is invalid for Resolution/PC/SOS (079), its Table 2 and Appendix A QPU-time/cost/scaling statements conflict (082), and its Hardy-Z residuals are not reproducible from printed ordinates (083); companion [36] treats a phenomenological She–Leveque fit as certified regularity evidence (084); companion [1] Table 9’s F_register mean (080) and per-fold shot budgets (081) contradict its own lanes/totals. Wave-4 addenda also extend Critical 004 (Litinski 15-to-1 arithmetic) and refine existing issues including 002, 009, 012, 014, 015, 017, 018, 021, 022, 024, 026, 027, 031, 037, 038, 042, 043, 045, 046, 048, 049, 050, 051, 059, 062, 063, 064, 065, 066, 067, and 068.

## Severity summary

| Severity / status | Count |
|---|---:|
| Critical | 4 |
| Major | 11 |
| Medium | 35 |
| Minor | 32 |
| **Active severity-counted** | **82** |
| Scope/boundary note | 1 |
| Merged / duplicate | 1 |
| **Active files incl. 001** | **83** |
| **Total issue files** | **84** |

Definitions: **Critical** invalidates a headline thesis/public claim; **Major** is a material load-bearing error or overstatement substantially weakening a central claim; **Medium** is a local error/gap weakening a claim; **Minor** is metadata, typography, notation, or isolated citation/typographic issue. **Merged** files retain their stable ID but are excluded from active severity counts.

**Active severity-counted issues:** 82 (4 Critical + 11 Major + 35 Medium + 32 Minor). Including boundary note 001: **83 active files**; plus merged 036: **84 total files**.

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

### Medium (35)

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
| [049](issues/049.md) | Figure 33 β-lactamase 68.4% not reproducible from Weinreich Table 1; E. coli 33.9% near interaction share only; scale/transform/aggregation conventions undisclosed | pp.42–43; Fig. 33 |
| [050](issues/050.md) | Public Lean package for [3] lacks six claimed closed finals, `gftqc_*` certificates and 27-theorem table; has 404 not 427 lines, 21/27 Table 4 names, vacuous `Tower.universal`/`poincare_control`, and `def`s listed as “final theorems” | [3] pp.13–14, 44–45, 48; Zenodo 22226553; `Tower.lean`; `Millennium.lean` |
| [058](issues/058.md) | Deposited `lab_runs` exhibit is a 21-row LiH-only sweep mislabeled “paper-reported only”; only 1/21 matches [1], and F_register max 0.9572 is below [1]’s 0.9782/0.9871 | Supplement cells 1, 34–37, 41; [1] §15 records |
| [059](issues/059.md) | Notebook admissibility table marks 3/9 runs `commit_gate=PARTIAL` against “22/22 passed all three gates” prose; `compile_gate` hard-coded PASS | Supplement cells 16, 32, 33; [1] §15.4 |
| [060](issues/060.md) | “156-qubit chem register” test parses classical `bit[156] chem`; rendered chemistry QASM has 12 active wires (155 implicit qubits, 12 measurements) | Supplement cells 11, 42, 49, 57–58, 65; p.31; cross-ref 047 |
| [065](issues/065.md) | Companion [2] “every longer chain beyond exact classical reach” conflicts with its own Table 6 (H12–H24 ~10^6–10^13 determinants, below the 10^13 ceiling; H12 exact reference listed) | Companion [2] Table 4–6 captions; lines 761–845, 1002–1003 |
| [066](issues/066.md) | Companion [3] Table 7 reports count N(T) as zero ordinates t_n (2.9–107× high); abstract/Lemma 7.2 10^-13 conflicted by appendix 3.06×10^-13 | Companion [3] Table 7; Lemma 7.2; Appendix A |
| [067](issues/067.md) | Continuous Newton projection plus ~10^-3 shot noise cannot produce 12-decimal cross-chip identities; FAQ evaluation and snapping/selection inconsistencies | Companion [1] Eq. (14), Table 6, Fig. 38; main p.59; cross-ref 017, 022 |
| [073](issues/073.md) | Companion [1] §5.2/notebook cell 7 invert Google Willow’s below-threshold error-suppression direction (0.95→0.93→0.91, “fidelity goes the wrong way” vs Λ=2.14±0.02 suppression and companion §5.1); uncited Quantinuum/QuEra values excluded | Companion [1] §5.2 :821–823; §5.1 :799–800; §2.2 :431; notebook cell 7; Nature 638:920–926 (2025) |
| [074](issues/074.md) | Companion [1] says vetoed terms are excluded from the committed sum, yet reports byte-identical energies across different accept sets: H₂O −74.967266785986 Ha with 16/0/2 vetoes; four vetoed ZZZZZZ coefficients sum 0.939 Ha; LiH 0.351 mHa veto vs 0.37 µHa energy difference; BeH₂ 28/33 vs 33/33 | Companion [1] §11.5 :1915–1918; Table 9 caption :1851–1855; FAQ :3966–3969; cross-ref 067, 059 |
| [075](issues/075.md) | Companion [4] 19,412 opt/s conflicts with tens-of-seconds commits, 40–156 qubits/pricing instance, and 0.5 kWh/commit (→34.94 GW per instrument); “independently audited” attaches to the NVIDIA/STAC record; main paper cites [4] only as execution context | Companion [4] :45, :50–54, :191, :218, :225, :249–252, :261–264, :316, :456–457, :512, :1273–1277 |
| [076](issues/076.md) | Companion [1] QEC d=5 LER 0.7556→0.0519 rests on 3 trials with no denominators/CI; absolute governed LER worsens 2.34× (0.0222→0.0519); d=1 row mixes binary Fgoverned/“0 errors” into the LER column | Companion [1] Table 1 :733–747; Table 2 :868–878; §4.2–4.3; FAQ :3855–3870, :3900–3915; main p.4:1–2/11, p.29:57–59, p.35:45–46, p.58:26–27 |
| [077](issues/077.md) | Public d=3 “surface-code” QASM declares only 4 syndrome bits (`x_syn[2]`, `z_syn[2]`) and a 9+4 structure, inconsistent with a rotated d=3 patch (17 qubits/8 checks) and matching a [[9,1,3]] Bacon–Shor-type subsystem code; full circuit `[UNVERIFIED]` | Notebook cells 44–45; companion [1] §4.1 :714–716, Fig. 12 :721–722, Table 2 :873–878; cross-ref 068, 060, 061 |
| [078](issues/078.md) | Companion [3] Hilbert–Pólya phase `2θ+2πS=2π(N−1)` is locally constant between zeros, so `Eℓ−ϑξ∈2πZ` is a uniform arithmetic ladder, not the zeta zero ordinates; Theorem 7.7 rests only on a private GFTQC oracle | Companion [3] :1147–1160; Theorem 7.7; cross-ref 050, 012 |
| [079](issues/079.md) | Companion [3] P≠NP proof’s all-algorithm bridge is invalid: polynomial-time SAT decision does not yield polynomial-size Resolution/PC/SOS refutations; unconditional weak-system lower bounds do not imply P≠NP; Lean `P_neq_NP_of_proof_lower_bound` consumes `bridge` as an explicit hypothesis | Companion [3] :2258–2272, Lemma 12.1 :2313–2320, Theorem 12.7 :2498–2503; cross-ref 050 |

### Minor (32)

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
| [080](issues/080.md) | Companion [1] Table 9 H₂O-Fez `F_register` mean 0.6643 contradicts its own 13 lanes (sum 8.4202, mean 0.6477; term-weighted 0.6207, accept-weighted 0.6383); BellQPU 0.9643, Terms/Accepts/Vetoes 61/45/16, Tinj 1,824 reproduce | Companion [1] :1727; Table 9 :1851–1874 (p.43); cross-ref 058, 063, 067 |
| [081](issues/081.md) | Companion [1] per-fold shot budgets are inconsistent with published run totals by 3–6× (LiH 4,096×3×2=24,576 vs 53,248=13×4,096; H₂O 8,192×3 vs 106,496; BeH₂ 1,024×3 vs 9,216; BeH₂ TS 9,216 vs 21,504); notebook shows 6 PUBs per lane | Companion [1] :1396–1402; notebook cells 4, 16, 17, 57; cross-ref 010, 018, 058, 063 |
| [082](issues/082.md) | Companion [3] Table 2 credits Riemann core 41,216 primitives/18 min/$1,728 on “single 156-qubit Heron r3,” but Appendix A says the “same governed run” took 319 s wall/31 s QPU at no additional cost (18 min=1,080 s is 34.84× 31 s); processor-count and linear-scaling statements also conflict | Companion [3] Table 2 :645–665; Appendix A :2679–2686; cross-ref 010 |
| [083](issues/083.md) | Companion [3] Tables 5/6 Hardy-Z residuals 10⁻²⁰–10⁻²¹ are not reproducible from printed ordinates (actual ~10⁻¹³: 2.43×10⁻¹³ vs 5.20×10⁻²¹, 5.06×10⁻¹³ vs 4.28×10⁻²¹, 6.35×10⁻¹³ vs 1.34×10⁻²⁰, 1.74×10⁻⁵ vs 3.74×10⁻¹³); 5-decimal frontier ordinates cannot support 10⁻¹³ residuals; [36] clause softened | Companion [3] Tables 5/6 :2702–2728; Appendix A; cross-ref 022, 066 |
| [084](issues/084.md) | Companion [36] §8.1 treats the phenomenological She–Leveque multifractal fit as “certified spectrum” regularity evidence; positive h≥1/9 does not imply global smoothness (BKM requires ∫‖ω‖∞ dt), and “singularity requires h<0” is unsupported | Companion [36] :543–568; cross-ref 014 |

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
- **Wave 4:** [report 15](audits/15-wave4-validation-discovery.md) — independent re-validation of all 72 prior issues (no retractions or severity changes; addenda/corrections applied, including Issue 049 scan-verified original values and the dropped wave-4 OCR claim); 32 candidates red-teamed (12 promoted to 073–084, 18 merged as addenda/corrections, 2 held; duplicate W4-VAL4-01 folded into the 067 cluster); 4 validation slices, 4 full-paper discovery slices, 6 specialist verification reports (companion [1], supplements, CogSec/architecture, companions [2]/[3]/[36], citations/provenance, public-data/math reanalysis), 4 adversarial red-team passes, and a severity-calibration pass.
- **Public-data checks:** GB1 CSV (149,361 rows; exact raw ANOVA; FWAA; missingness; Box–Cox shift; raw-vs-transformed completion scale; inverse-design ranks; Table 19; wave-3 rank-deficiency and solver/basis analysis; wave-4 exact nullspace reference-coded min-norm); PDB structures (2QKE/5JYT/AdK/severity panel/3U7Q/2LCL/1J9O/2JP1); ARC scorecard and recordings/replays (wave-4 SK48 382-record audit); AlphaEvolve repository/notebooks (U1/U2 counts, rank-48 factors, 0.38895); Weinreich Table 1/Khan data (wave-4 primary-scan verification); Bellec–Fritz; Dream-RSI; DeepMind docs; OpenAI/Anthropic pages; Google Willow published suppression values; companions [1]–[4],[36] and public Lean package 22226553; wave-3 supplement notebook 20680917 (H₂O QASM, `lab_runs`/F_register, admissibility table, T-counts); wave-4 companion [1] Table 9/shot budgets/QEC Tables 1–2, companion [4] 19,412 opt/s STAC-A2 records, companion [3] Table 2/Appendix A/Hardy-Z residuals, companion [36] She–Leveque fit, public d=3 QASM syndrome declarations; companion [2] H100 determinant counts and Table 6; companion [3] Table 7 N(T)/t_n inversion; Li et al. 2023 H12 STO-6G prior art.
- **Reproducible checks:** [checks/verify_claims.py](checks/verify_claims.py) (offline core + optional public data) and unit tests.

## Validated non-errors (checked and not flagged)

- ANOVA/projection theorem and equality condition are mathematically correct conditional on the completed grid; basis dimensions 76/2166/27436/130321, 2243/157757, 29679, 160000 are exact.
- GB1 raw-fitness fractions 0.185603/0.429308/0.308366/0.076723, ≥3 share 0.385089, ceiling 0.614911 reproduce exactly from public CSV under mean completion; 149,361 measured + 10,639 missing = 160,000. `0.385089` is a conditional mean-completed-grid value, not a true-landscape floor.
- FWAA is the unique measured maximum (8.76196565571; WT=1.0; 8.762×); pairwise fit does not identify it (rank ~143); order-≤3 projection/fits rank it 8th (top WWLG); only an underdetermined in-sample FLIP fit including FWAA ranks it 1st.
- KaiB PDB counts (2QKE six chains; 5JYT 20 models; 106-residue construct replacing WT 99–108 with tag 99–106), core 94.9% identity, 9.21045 Å core-98 RMSD (9.01008 Å at 97; 8.57469/8.72111 Å at two 94-residue conventions), AdK RMSD 7.1307 Å, Table 22 Pearson r=0.98374, closed-only −0.55173 and LID 122–159/NMP 30–67 boundaries, GB1 Table 12/19/20/22 arithmetic, and ARC scorecard totals/mean/final-five/replays verified.
- Discrepancy C=1 witness valid; no length-12 sequence; 33 valid prefix states including empty; LABS Barker merit factors 49/6, 121/10, 169/12 and plotted optima n=3–27 match published Bauke–Mertens values within plot resolution; 2^N/N² arithmetic; +36.84% discrepancy margin; 404/1,264 = 68.04%; 1,264 direct additions/48-rank/4,096/112 structure independently verified from AlphaEvolve factors; only Seed IQ's 404-addition schedule and witnesses unverified. AlphaEvolve 0.3889526 reproduced from public notebook.
- AlphaFold 3 training schedule 256 A100s × 20 days = 122,880 A100-h; inference 62–2,547 s = 1.03–42.45 min; AlphaFold 2 speed 4.9–18,824 s; FastFold 33,792 TPUv3 core-hours; OpenFold ~50,000 A100-h; OpenAI page exists; Anthropic page scope verified; ARC API/replay numbers; companion fidelity/composition numbers (0.9921/0.0118/22,500/W=−0.500/+0.250/156+6 qubits); Table 12 scaling arithmetic at $1.60/QPU-s (matches IBM 2026 PAYG $96/min); NS 97.3% ratio; Yang–Mills two printed endpoints/limit/half-floor arithmetic; Table 17 reproduction with +0.01 shift; Table 21 endpoint arithmetic; Table 19 rounding/no-single-rule verified; FeMoCo 3U7Q MoFe7S9C composition.
- **Wave-3 re-verifications:** raw GB1 ANOVA/fractions, Box–Cox Table 17 with +0.01 shift, Table 18/19 arithmetic, discrepancy C=1 (33 states), rank-48 1,264 additions (464+336+464), Ruzsa U1 counts/ratio, Figure 14 closed form, Table 12 arithmetic, ARC scorecard totals, FeMoCo 3U7Q composition/citation, and PDB metrics (2LCL/1J9O/2JP1) reproduce; the supplement notebook’s 22-row chemistry anchor/QEC tables and H₂O/BeH₂ local values match companion [1]; the Lean package is hash-consistent, carries 21 of 27 Table 4 names and no textual `sorry`/`axiom` (only six `*_final` declarations are missing); all 43 references resolve except the already-unlocatable [38]/[40].
- **Wave-4 re-verifications:** primary scan of Weinreich et al. Table 1 (Science 312, p.112) prints TEM-20 MIC 32/rank 6 and tenth-row “None” 23/rank 7; Issue 049’s original raw values 0.12451070/0.25729467 and log₂ 0.03665400/0.47651745 reproduce, while 320/230 yields the wave-4 PublicData figures 0.130084/0.272234; Figure 33 labels “share of interaction variance” and Szendro et al. (2013) Table 2 landscape E gives 39.6%; Table 17 Eq. (6)/Table 13 coefficients give R=0.8742748 Ha and E(−π/2)=−1.402955 Ha; exact reference-coded nullspace min-norm is 0.87463548 (baseline A(0))/0.88088780 (baseline Y(19)), 60-seed range 0.87491654–0.89201721; SK48 replay has 382 NDJSON records (1 RESET, 376 pre-win actions, winning ACTION2 at index 377, 4 post-WIN calls) = 381 non-reset action records; H30 C(30,15)²=2.406×10¹⁶ (log 16.3813); companion [1] Table 9 BellQPU 0.9643, Terms/Accepts/Vetoes 61/45/16, Tinj 1,824; rank-48 notebook decomposition reconstructs all 4,096 coefficients with 512/384/480 nonzeros and 1,264 additions.

## Rejected false positives / corrections from wave-2, wave-3 and wave-4 red-teaming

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
- **Wave 4 — Issue 049 OCR correction DROPPED:** primary scan of Science 312 p.112 Table 1 prints TEM-20 MIC 32 rank 6 and tenth-row “None” 23 rank 7 (no 3.2×10²/2.3×10²); original 0.12451/0.25729 and log₂ 0.03665/0.47652 reproduce, while 0.130084/0.272234 arise only from replacing 32→320 and 23→230. Issue 049 remains Medium; only the interaction-variance denominator and Szendro et al. 2013 attribution corrections were adopted.
- **Wave 4 — §22 allegation retracted (W4-SUP-03):** companion [1] does have §22 Conclusions (`:4534`) and §1.2 (`:370`) references it; notebook cell 43’s §22 reference is valid. Only cell 5’s “paper §4.4” → §4.3 typo survives, merged into 063.
- **Wave 4 — held / non-promoted observations:** the two held candidates are W4-COMP1-10 (cache wording tension; reconcilable if cache stores audit/consistency evidence) and W4-CIT-02 (external vendor-site date/page drift, not a deposit/Zenodo defect); W4-VAL-03 (Table 4 Ising c=0.5103 vs exact 1/2) is an optional validation observation only.
- **Wave 4 — W4-COG-04 split:** “no iterative optimizer” is not treated as a contradiction (deterministic Newton root-finding is disclosed); only companion [4]’s absolute “no error mitigation/no post-selection/no classical fitting … Nothing is fitted, sampled, or extrapolated” wording survives, merged into 017 as Minor/Medium.
- **Wave 4 — corrected agent claims:**
  - W4-COMP1-08: `:2063` is BeH₂ equilibrium Run 1, not TS; no published TS threshold; core LiH 0.050 vs H₂O 0.150/0.300 threshold variation stands (059).
  - W4-COMP23-05: [36] prints γ with an ellipsis, so its 7.6×10⁻²⁹ clause was softened; companion [3] Tables 5/6 remain the sharper defect (083).
  - W4-PUB-01: d=25 ~1,250 matches rotated 2d², not unrotated data (1,201); 85 is derived, not printed; count conventions merged into 068.
  - W4-COMP23-06: [36] does state energy baselines; the defect is internal inconsistency (102 MWh-scale vs ≈480 MWh vs 0.19 kWh; 5×10⁵ vs 2.6×10⁶), merged into 014.
  - W4-SUP-01: uncited Quantinuum/QuEra values dropped; main paper does not mention Willow.
  - W4-COG-03: shortfall corrected to 124× (one valuation/QPU-s) / 1,200–7,500× (10–60 s commits) / ~10⁴–10⁶× (40–156 qubits), not “three orders”; W4-COG-05 main-paper cites p.4/p.29/p.35/p.58; W4-COMP1-03 QPU sum 1,568 s; W4-COMP1-07 third occurrence at `:4639`.
- **Wave 4 — deduplicated/merged rather than standalone:** Litinski cluster (W4-COMP1-06 = W4-COG-02 → 004), Table 17 cluster (W4-COG-06 = W4-PUB-02 = W4-VAL4-01 → 067), W4-D1-01 title/date (042), W4-COMP23-02 zero-padded H10 MRCI+Q (022), W4-COMP1-03/04/05 (018), W4-COMP1-07 (067), W4-COMP1-08 (059), W4-COMP1-09 (062), W4-COG-04 (017), W4-SUP-03 (063), W4-CIT-01 (038/050), W4-D1-02 (026); no duplicate severity count.

## Access limits / `[UNVERIFIED]`

- Withheld Seed IQ operators/matrices, governance, memory, self-verification, selection traces, GB1 splits/models, and methods (Issue 001).
- Public witnesses/certificates not provided for discrepancy-520, LABS sequences/verification tree, rank-48 404-addition schedule, Ruzsa product/GFTQC run, 0.40070 distribution, KaiB/AdK operator spectra/matrices/oracle, GB1 splits/models, or QPU job records.
- Companion [38] FeMoCo and [40] AIX ARC timing/implementation records lack public locators. Public supplements for [1] (Zenodo 20680917) and [3] (Zenodo 22226553) exist but are unlinked from the main deposit; [3]’s public Lean package lacks the claimed six closed finals and `gftqc_*` certificates, carries 21 of 27 Table 4 names, and was not proof-checked in Lean.
- Wave-3 supplement limits: Zenodo 20680917 deposits only `Seed_IQ_FTQC_Campaign.ipynb`; scripts (`parse_runs`/`parse_lab_runs`), datasets, and QASM files are absent, paths are `/Users/denis/...`, and only 25/129 workload IDs are displayed. Non-deposited PUB/chemistry QASM files remain `[UNVERIFIED]`.
- Companion [2] H100 resource claims: any undisclosed larger hardware, compressed encoding, or classical post-processing is `[UNVERIFIED]`; the public 156-qubit Heron description is the basis of Issue 064. Companion [1]’s snapping/selection rule behind twelve-decimal cross-chip identities is undisclosed (`[UNVERIFIED]`, Issue 067).
- Five Figure 33 landscapes lack sources/data; Figure 33 labels its denominator “share of interaction variance,” while GB1’s 38.5% is a total-variance share (interaction share 0.47285); β-lactamase/E. coli lack disclosed scale/transform, replicate aggregation/genotype weighting, tie handling, and four-locus subgraph averaging; Figure 33 values remain partly `[UNVERIFIED]`.
- Wave-4 limits: the public d=3 “surface-code” QASM’s full circuit, ancilla completeness, and syndrome definitions are `[UNVERIFIED]`; companion [4] per-instrument STAC-A2 audit records and QPU accounting are undisclosed; companion [1] cache semantics (W4-COMP1-10) remain unproven; vendor-site date/page drift (W4-CIT-02) is external and not charged to the deposit.
- Some companions and outputs are same-author, self-published non-peer-reviewed preprints; [3]/[36] external validation claims were not accepted; no third-party replication located.
- Zenodo/API/URLs/replays are snapshots captured 2026-12-27; live pages may change.
