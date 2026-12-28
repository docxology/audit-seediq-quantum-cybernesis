# Wave-5 independent validation and discovery — Quantum Cybernesis (Zenodo 22901503)

**Date:** 2026-12-27. **Artifact:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.

> **Wave-6 erratum (2026-12-27).** Wave-6 independent recomputation superseded the H₂O 4-orbital CAS(6e,4o) match (correct: **3-orbital CAS(4e,3o) {3,4,5}/frozen {0,1,2}**, 9 Sz=0 determinants), the Issue 026 lymphotactin/AdK wave-5 values (correct: lymphotactin 72.9064%, AdK 21.2422%, closed–closed 9.8472%), the Issue 049 68.4% “far from” / “ordinal 0.61008” labels (correct: 68.437% only under replicate-mean + average-rank; Table 1 median + average-rank 70.7242%; 0.61008 is rank-min; ordinal 68.800%), the hyperlink set (`[21]`, `[36]`, `[37]`, `[39]` RCSB, `[41]`–`[43]`; no `[38]`/`[40]`), the 006 synthetic ranges (construction-dependent), the 083 sampled range (full Table 5 5.0–8.1 orders; Table 6 frontier 7.7–8.6; t4 4.74×10⁷), and the 050 v1→v2 diff (also adds Riemann `corr`). All changes are detailed in `wave6/severity-calibration-wave6.md` and promoted in `audits/17-wave6-validation-discovery.md`; no wave-5 severity or core defect is retracted.
**Scope:** fifth-wave independent validation of all 84 existing issue files (001–084, including merged duplicate 036) plus fresh discovery across every page, table, figure, citation, companion, and public dataset. Parallel research slices: issue validation (001–021, 022–042, 043–063, 064–084), page discovery (pp.1–17, 18–34, 35–49, 50–65), citations/provenance, deep companion audits ([1], [2]/[3]/[36], [4], supplements), public-data/math reanalysis, CogSec architecture/security review, adversarial candidate red-teams, and a separate severity-calibration pass. Proprietary Seed IQ methods remained withheld and were neither requested nor reconstructed (Issue 001); dependent claims remain `[UNVERIFIED]`.
**Methods:** CogSecSkills `critical_review.claim_evidence_audit`, `citation_integrity_review`, `statistical_validity_review`, `measurement_validity_review`, `logical_coherence_review`, `reproducibility_assessment`, `red_team_review`, `project_critical_review`; primary PDF page text, companion layouts [1]–[4]/[36], public notebook and Lean v1/v2 zips, public GB1 CSV, ARC scorecard/replays and SK48 record, PDB structures, AlphaEvolve notebooks, Weinreich/Szendro/Khan primary tables, PySCF 2.15.0, mpmath 1.4.1, `qpdf`/`pdfinfo`, Zenodo/DataCite/OpenAlex/Crossref/arXiv/PMC/ORCID/publisher records.

## 1. Bottom line

- **All 84 prior issues revalidated across wave-5 slices; none was retracted, downgraded, upgraded, or newly merged.** Final severities are unchanged from the wave-4 register: **4 Critical, 11 Major, 35 Medium, 32 Minor** (82 severity-counted active, plus boundary note 001 and merged duplicate 036). Of the 84, **56 were confirmed as written**, **27 confirmed with corrections/addenda**, and 036 remains the merged duplicate of 012.
- **18 new validated findings were promoted to Issues 085–102:** **2 Major** (085–086), **10 Medium** (087–096), **6 Minor** (097–102). Four additional promoted-minor candidates were merged as addenda to existing issues rather than receiving new numbers: **W5-COMP1-05 → 063**, **W5-COMP23-04 → 014**, **W5-SUP-02 → 073**, **W5-C4-08 → 021**.
- **Final active register:** **102 total issue files**; **101 active files including boundary note 001**; **100 severity-counted active issues = 4 Critical + 13 Major + 45 Medium + 38 Minor**, plus merged duplicate 036.
- **54 wave-5 candidate headings triaged: 18 promote, 23 merge, 10 drop, 3 hold.** Every non-promoted heading is either absorbed into an existing issue's defect cluster or held as an unresolved external/source lead; no candidate was promoted as a complete false positive.
- **Issue 024 conflict resolved.** Converged CGLS/LSQR reference-coded min-norm test R² is **0.87392568 for baseline A(0)** (`0.8739256805`; train 0.93362988) and **0.88088781 for baseline Y(19)** (`0.8808878109`); all 20 references A–Y span **0.87392568–0.88095323**. Wave-4's `0.87463548` and W5PublicData's `0.87398288`/`0.88088681` are withdrawn. Nullity is **488 = 491 training-missing triple indicators − 3 linear relations from the three missing pair categories** `(A,D),(D,D),(T,D)`, not "488 plus 3".
- **Chemistry cluster (085–088) is load-bearing.** Companion [1]'s six-term H₂/STO-3G operator mixes the five-term parity-tapered diagonal with `cXX=cYY=+0.180931` (double the Bravyi–Kitaev/spin-symmetric weight), so its claimed "exact FCI" `−1.9153678 Ha` is not an H₂/STO-3G eigenvalue; all 10 H₂ commits are 57.503–58.077 mHa below true FCI (~36× chemical accuracy). Its LiH/H₂O/BeH₂ "exact FCI" references are truncated active-space CAS values, reversing the "matched/exceeded CCSD" comparison; active-space descriptions and the "full active-space configuration space" claim are also contradicted.
- **Overall public-evidence verdict unchanged: no-go** on treating the deposit as established validation of its headline claims. Wave-5 added material companion-level chemistry and finance findings but no new Critical or Major main-paper defect. It sharpened companion [1] (H₂ Hamiltonian, active-space references, classical angle seeding, post-selection denial, "nothing simulated", d=1 syndrome/decoder conflict, logical-memory/readout/metadata slips), companion [4] (path-count scaling, backtest table, FRTB PLA, VaR/ES constants, 7-T budget, exactness language, energy provenance), companion [2]/[3]/[36] (10⁸-zero certification claim, Hodge/BSD oracle circularity, Lean v2 residual claims), and the main paper (PDF outline, `[2]/[3]` subtitle omission in 038, table/metadata corrections).

## 2. Existing-issue validation (all 84 prior issues, grouped)

Verdicts: C = confirmed as written; CC = confirmed with corrections/details/addenda; M = merged/duplicate confirmed. No downgrades, upgrades, or retractions. Final severities are unchanged after the wave-5 calibration. New issues 085–102 are listed in §3.

### 2.1 Slice 001–021

| Issue | Wave-5 verdict | Final severity | Key evidence / correction |
|---|---|---|---|
| 001 | C (boundary note) | Boundary note | Withheld-method pages verified (pp.2, 10, 11, 16, 18, 24, 35, 36, 49, 51, 57, 59, 63); one PDF, no license, no code/data repo; boundary respected. |
| 002 | CC | Critical | Table 1 places ≈0.61 in the AlphaFold row; **Table 2 labels the row "classical pairwise comparator"** and only its block heading says "against AlphaFold 2 and AlphaFold 3." Correct any wording implying Table 2 itself attributes the value to AlphaFold. Critical retained. |
| 003 | CC | Critical | "26×26 and 12×12 operators" are `[DERIVED]` from 26/12 conformers, not printed; the 156-qubit state-space disclosure belongs to [1]/main p.31:39–40, not [2]. Critical retained. |
| 004 | CC | Critical | The `:73` four-requirement list and §15.2 `:3430–3432` are the same substantive four (only requirement (ii) wording differs); **two** lists exist, not three. Main p.33:25/35/44 reports only 0.0118 injection infidelity, not the Litinski 0.75→0.0135/63.5× framing (that is [1]/notebook cells 9/69). Add T-count units, d=1 syndrome contradiction, and 4-D Newton T-budget addenda. Critical retained. |
| 005 | C | Major | Bellec–Fritz bounds and lower-bound rounding reproduce; 0.40070 is the conjectured lower bound; locator corrected to `bellec-fritz.layout.txt` lines 675–677/1064–1068. Major retained. |
| 006 | C | Major | Mean-fill floor false (2×2 counterexample; +1 offset ≥3 share 0.357346); missingness 79.70%/37.95%; synthetic 1.8%/4.6% are illustrative only (construction-dependent independent 15-seed ranges 1.82–3.04%/3.27–4.01%; real-grid re-mask 0.4223–0.4284; treat all illustrative percentages as non-constants). Major retained. |
| 007 | C | Major | FWAA unique max 8.76196565571; full-grid order-≤3 projection FWAA rank 8, top WWLG 6.419161; order-4 component 3.050532; FLIP `sampled` 6,988 train + 1,745 test, FWAA in train. Major retained. |
| 008 | CC | Major | 2QKE WT vs 5JYT quintuple mutant + DYKDDDDK tag; core identity 93/98=94.90%, full 96/108=88.89%; soften "internally inconsistent on its face" — undisclosed mutations/tag is the defect. Major retained. |
| 009 | C | Medium | Table 22 r=0.983740, closed-only −0.5517; PDB-recomputed r=0.983719, closed-only −0.561; chain-pair RMSD 0.0526–0.6072 Å; 1E4Y P9L/G10V double variant. Medium retained. |
| 010 | CC | Major | 1,476 is the min–max midpoint of [1]'s 1,474/1,474/1,478 (mean 1,475.33), not a rounded mean; notebook cell 69 hard-codes 1,330/1,476, giving campaign 17,897 vs exact 17,894. Major retained. |
| 011 | C | Major | Frozen ARC scorecard independently recomputed: 25 environments, 183 levels, 6,921 actions, 168 at 115, mean 112.34742, baseline 17,135, 7 sub-100 levels, final-five 38 levels/2,008 actions; p.20 vs p.21 contradiction confirmed. Major retained. |
| 012 | C | Medium | Table 4 prints GOE reference 0.5307 beside recovered 0.5306; defect is unspecified ensemble/sample/estimator; Feigenbaum diff 3.83×10⁻¹⁰; no CFT content in [2]. Medium retained. |
| 013 | C | Medium | Figure 14 endpoints/limit/floor reproduce; floor 2.193245 is half of [3]'s; Lean `yang_mills_gap` tautology; no `_final`/`gftqc_`. Add cutoff-uniform floor and trivial `ym_flux_quantized` notes. Medium retained. |
| 014 | C | Medium | [36] self-contradiction, OpenAI/Anthropic prior dates and energy-premium internal inconsistency stand; add companion [3] §9 BKM/enstrophy intro misstatement (W5-COMP23-04; Lemma 9.1/9.3 state BKM correctly). Medium retained. |
| 015 | C | Medium | Proof-domain overbreadth and carve-out confirmed; AlphaEvolve math §13 explicitly ran Problem 6.28 (LABS-equivalent) for n≤100, but `169/12=14.08` is the pre-existing Barker lower bound, not an AlphaEvolve discovery; add citation ask. Medium retained. |
| 016 | C | Major | Shared-state O(n) broadcast contradicts "zero-communication"; FLP misapplied; uniqueness/convergence unproved. Major retained. |
| 017 | CC | Major | Post-selection/mitigation conflict confirmed; main paper never mentions post-selection/veto/ZNE, framing pre-commit admissibility and failed-result re-execution. Add W5-COG-01 (FAQ denies shot-level post-selection vs 83.8–91.3% retention), W5-COG-09 (SHA-256 "signed at commit time" overclaim). Major retained. |
| 018 | CC | Medium | Wall-time contradictions (823 s Fez vs "202 s QPU"; 362 s end-to-end/48 s QPU), cost caps ($1.60/QPU-s), H₂O-not-heaviest by T, QPU sum 1,568 s; add 202/362 s mislabel locators §16.2/§18.2. Medium retained. |
| 019 | CC | Major | 2^N/N² arithmetic exact; correct "GB1 inverse design uses a fitted predictor" — §13 uses the "committed order-≤3 GB1 landscape," whose fitted-vs-full-grid status is undisclosed; definite defect is the unspecified synthetic model/inverse map. Major retained. |
| 020 | C | Major | U1/U2 counts and bounds reproduce; evaluator cap 2×10⁹ entries; known AlphaEvolve 6.43 lower bound 1.2715533; "10³³⁰" is approximate. Major retained. |
| 021 | C | Medium | Public-comparison sentence and missing witnesses/splits confirmed; scope "QPU job IDs not published" to full public IDs (chemistry calibration windows/abbreviated prefixes are public). Add W5-COG-08 (per-Pauli expectation vectors are not in public per-run tables) and W5-C4-08 (Hang Seng/DAX universe definitions). Medium retained. |

### 2.2 Slice 022–042

| Issue | Wave-5 verdict | Final severity | Key evidence / correction |
|---|---|---|---|
| 022 | C | Medium | Exactness language, λ1=0.000831, undefined variance 9.22×10⁻²⁵ and companion [2] zero-padded references confirmed. Add companion [4] exactness addendum consolidating W5-C4-02, W5-C4-04, W5-C4-06 and W5-COG-07 (American put/Le Floc'h, CVA error, Greek machine-precision claims). Medium retained. |
| 023 | C | Medium | Hardware-agnostic overreach; [1] reports chip-specific committed energies; `if_test` requirement. Medium retained. |
| 024 | CC | Medium | Wave-5 corrected exact reference-coded min-norm: A(0) **0.87392568** (0.8739256805; train 0.93362988), Y(19) **0.88088781** (0.8808878109), span 0.87392568–0.88095323 across 20 references; nullity 488 = 491 training-missing triple indicators − 3 pair-category relations. Wave-4 0.87463548 withdrawn. 60-seed range retained as prior. Medium retained. |
| 025 | C | Medium | 29,477 zeros; Table 17 exact only under raw mean fill then `(F+0.01)^−0.5`; transform-first ≥3 0.233380/ratio 0.458515; λ peak −0.5275; raw-fill 3.3239 vs observed transformed mean 7.8669. Medium retained. |
| 026 | CC | Medium | Turnover values reproduce under stated mixed convention; RfaH 18% requires tag 97–100; lymphotactin 72.9064% reproduces as max across 40 1J9O–2JP1 chain pairs (2JP1 model 3 chain B; 60/93); chain A max 72.7273%, chain B max 72.9064%/min 69.1892%; AdK full 12-chain open–closed mean 21.2422% reproduces, chain-A-only 21.0323%, closed–closed 9.8472%; 7 Å parenthetical not reproduced. Undefined-metric defect confirmed. Medium retained. |
| 027 | C | Minor | Scorecard aggregates and live SK48 382 records/381 non-reset/377 intervals reproduce; visible text omits scorecard URL but PDF has two working hyperlink annotations; add wave-5 addendum. Minor retained. |
| 028 | C | Medium | [38] FeMoCo unlocatable; "0.000 µHa" undefined; 3U7Q `FORMUL 6 ICS 2(C FE7 MO S9)` verified. Medium retained. |
| 029 | C | Medium | Active Inference beyond variational formulation underdefined; [1] concedes free-energy/admissibility link is "asserted." Medium retained. |
| 030 | C | Minor | "No separate model" is §12 synthetic-fold text, not GB1; GB1 fits task regressions; absolute no-pretraining/attestation claims remain overbroad/withheld. Minor retained. |
| 031 | C | Medium | Five landscapes uncited; Szendro et al. (2013) Table 2 C/D/E values verified; 59.4%/85.9% source still unidentified; Harmslab candidate datasets do not reproduce plotted values (held lead). Medium retained. |
| 032 | C | Minor | Literal distance-clustering sentence true; undefined-operator/baseline novelty caveat remains. Minor retained. |
| 033 | C | Medium | 162× Lasso/SimpleTES different backbones (Flash ≈27×); M=4 policy versions; no matched Seed IQ–Dream-RSI experiment. Medium retained. |
| 034 | C | Minor | Body discloses 1160, 380 hinted/200 unguided; LABS optima checked; no prior LABS citation; 520 witness unpublished. Minor retained. |
| 035 | C | Minor | Absolute single-structure-output sentence overbroad; standard structural outputs can be ranked/scored. Minor retained. |
| 036 | M | Merged into 012 | Exact duplicate of Issue 012 caption bullet; retained as merged identifier, excluded from active counts. |
| 037 | C | Minor | All arithmetic adds up; units omission confined to Table 2; 10.850056 vs printed 10.850055 benign; add W5-DISC4-02 residual §17 prose slips. Minor retained. |
| 038 | CC | Minor | Metadata defects confirmed; [21] visible text omits the ARC URL but the PDF carries three hyperlink annotations; add the PDF title-page subtitle nuance ([2]/[3] main refs match Zenodo titles) and the W5-CIT-05 hyperlink-set correction (wave-4 did not write it), DOI fix-list (W5-CIT-02/CIT-05), and companion [4] reference locators (W5-C4-09). Minor retained. |
| 039 | C | Minor | Luhmann 0 "third-order"/2 "second-order"; Boxer–Kenny/Lepskiy supported; Umpleby `[UNVERIFIED]`. Minor retained. |
| 040 | C | Minor | Panel g lacks link; §20 mislabels [3]; provisional patent unverified. Minor retained. |
| 041 | C | Minor | Instruction-like body/PDF Subject note confirmed; no embedded files/JS/forms. Minor retained. |
| 042 | CC | Minor | DataCite records `All rights reserved` while Zenodo license is null; copyright holder/deposit permission not encoded; notebook records list both creators (not Ovseyenko alone), Lean records omit Holt. Add companion [4] license/entity and title/date metadata (W5-C4-09). Minor retained. |

### 2.3 Slice 043–063

| Issue | Wave-5 verdict | Final severity | Key evidence / correction |
|---|---|---|---|
| 043 | CC | Medium | Same-author framing stands; [21] is a third-party ARC platform record of AIX's result, not independent replication; OpenAlex cited_by_count 0; newer same-author deposit 25309463; correct locators p.2:1 and p.21:37–38. Medium retained. |
| 044 | C | Minor | Endpoint/SD arithmetic reproduces; RCSB "KaiB" search 29 entries; raw 26 path coordinates absent (`[UNVERIFIED]`). Minor retained. |
| 045 | CC | Minor | Transition wording at p.53:20 (not Fig. 38 caption); §3.1→§3.2 locator confirmed. Chemistry is not only a companion pointer (FeMoCo 0.000 µHa claim); finance is companion-only. Minor retained. |
| 046 | CC | Medium | Theorem overgeneralization confirmed; public comparator is additive-plus-pairwise only; 80/20 split fraction is reported but exact realization/seed is undisclosed; add p.40:36 locator. Medium retained. |
| 047 | CC | Medium | GKSL/Lindblad noise-model inversion confirmed; [1] says entanglement is "not as a downstream effect to be stabilized"; companion [4] also asserts engineered GKLS/Lindblad dissipative dynamics (same-author context, addendum). Medium retained. |
| 048 | C | Medium | Rank-48 decomposition independently reproduced: factors (16,48), nnz 512/384/480, direct additions 1,264, exact tensor; 404 schedule absent. Medium retained. |
| 049 | C | Medium | Weinreich over 68.4%: reproducible at 68.437% only via Harmslab replicate mean/geomean + average-rank + interaction denominator; canonical Table 1 median + average-rank 70.7242%; raw MIC 0.12451/0.25729 and log₂ 0.03665/0.47652; rank-min 0.61008 (not ordinal; ordinal 68.800%, dense 0.66531, rank-max 76.3172%); four-locus drop-one 54.697%, 10-face 55.886%; Szendro E 39.6%; *E. coli* 33.9% unreproduced; no single convention reproduces all seven bars. Medium retained. |
| 050 | C | Medium | `print_axioms.lean` prints 6 names (4 declarations + `ns_official`/`bsd_official` defs); `Millennium.lean:383–404` prints 22 names (20/21 Table 4 + 2 others); v1→v2 diff only README/audit.py; Zenodo description still overstates; add residual v2 certificate wording; Lean rebuild not run. Medium retained. |
| 051 | C | Minor | Figure panel D places "Pair · triple · quadruple" lower-left, not under the 0.8835 bar; order-4 implication remains. Minor retained. |
| 052 | C | Minor | Figure 3's +0.2685 mixes held-out R² with full-grid mean-completed ceiling; same-partition gain 0.2692. Minor retained. |
| 053 | C | Minor | No causal graph/intervention/counterfactual test reported. Minor retained. |
| 054 | C | Minor | One-class control bars are tautological; Table 15 self-reported basin evidence remains `[UNVERIFIED]`. Minor retained. |
| 055 | C | Minor | tr J=−0.5, det 0.5, eigenvalues −0.25±0.6614i, 2π/0.378=16.62; kinetics/Jacobian/source absent. Minor retained. |
| 056 | C | Minor | Las Vegas Sphere panel mislabeled "ENERGY GRIDS." Minor retained. |
| 057 | C | Minor | Table 19 n_train rounding inconsistent across seven rows (1,493 floor vs 119,489 nearest). Minor retained. |
| 058 | C | Medium | Notebook `lab_runs` is 21 LiH-only "paper-reported only" rows; only 1/21 matches [1]; F_register 0.8351–0.9572 vs [1] 0.9782/0.9114/0.9871. Medium retained. |
| 059 | CC | Medium | 3/9 cell-33 rows `commit_gate=PARTIAL` vs 22/22 prose; `compile_gate='PASS'` hard-coded; thresholds vary (LiH 0.050, H₂O Fez 0.150, Kingston 0.300; FAQ soft 0.150/hard 0.300); posterior-width gates vary (Fez 200 mHa, Marrakesh 30 mHa); §3.7 and §13.12/§22 say "unchanged." Medium retained. |
| 060 | C | Medium | `bit[156] chem` is a classical measurement register vs qubits; Qiskit sees 155 implicit wires, 12 active; add cell 70 gate-frequency table omits all measurements. Medium retained. |
| 061 | CC | Minor | "OpenQASM 3.0 corpus" includes two `OPENQASM 2.0;` samples; three H₂O chemistry samples are shown (circuits 00/01/02), not two; cell 57 prints 40 lines; no QASM deposited. Minor retained. |
| 062 | C | Major | Arbitrary-angle native `rz` contradiction confirmed (distances 93,876×/60,069× above ε_SK=10⁻⁶); §13.4 rule locators; RY sign `RZ(−θ)`; circuit_00/01 HF-anchor attribution issue. Major retained. |
| 063 | CC | Minor | Notebook errata confirmed; add W5-D2-02 (only cell 46 misreads ten operations as six; [1] §7.1/Table 4 correct), cell 52 cz doubling (21→63→105), cell 55 chip/window label, LiH 14–29 iterations (not 14–23), H₂O T-range nuance. Minor retained. |

### 2.4 Slice 064–084

| Issue | Wave-5 verdict | Final severity | Key evidence / correction |
|---|---|---|---|
| 064 | C | Critical | H100/STO-6G log₁₀ D=58.0077 and cc-pVTZ 184.8775 vs 2¹⁵⁶≈9.13×10⁴⁶ confirmed; [2] has 0 occurrences of "156"; carrier is [1]/main p.31; 10³–10⁵ lanes contradict ≤78/≤156 qubits. Critical retained. |
| 065 | C | Medium | H30 C(30,15)²=2.406×10¹⁶ (floor-exponent `10^16`); H12–H24 all below the stated 10¹³ ceiling, exact H12 reference in table; "every longer chain beyond exact classical reach" contradicted. Medium retained. |
| 066 | C | Medium | Table 7 values are smooth N(T), not literal ordinates; smooth inverses and 2.9–107× ratios reproduce; Table 7 10²¹ row present; Appendix A "~10³¹ zeros below" should be ~10³⁰; residual threshold conflict (10⁻¹³ vs 3.06×10⁻¹³) stands. Medium retained. |
| 067 | CC | Medium | Printed-model arithmetic stands; corrected H₂ Hamiltonian values: R=0.816179, θ*=−0.223538, E_min=−1.857272 (electronic; −1.137306 total), E(−π/2)=−1.222024, 0.5Rδθ²=0.204 µHa. Table 17 misprint and "different days" fixed (runs 95 min apart on 9 May 2026). Medium retained. |
| 068 | CC | Minor | 13/41 are unrotated data-qubit counts; rotated totals 17/49/97/1,249; 3×85=255 is unrotated data, full unrotated is 169 (3×169=507), rotated 97 (3×97=291); only rotated data-only 3×49=147 fits. Add "last three patches" vs six shared ancillas addendum. Minor retained. |
| 069 | C | Minor | Li et al. prior art and H12 STO-6G FCI references confirmed; "first beyond H10 by any method" contradicted. Minor retained. |
| 070 | C | Minor | "Inadmissible result never produced" vs post-computation commitment gate confirmed. Minor retained. |
| 071 | C | Minor | "Two things are done with GB1" undercounts §3.5 learning curve and §13 inverse design. Minor retained. |
| 072 | C | Minor | Table 8 AdK "second state" contradiction and locator confirmed. Minor retained. |
| 073 | C | Medium | Willow direction inversion confirmed; merged W5-SUP-02 adds QuEra/Quantinuum check: QuEra values match pre-distillation inputs; source reports distilled outputs 99.4%/98.6%; Quantinuum figures unlocated; qualitative decline with d not overturned. Medium retained. |
| 074 | C | Medium | Vetoed terms excluded yet identical energies; H₂O ZZZZZZ coefficient sum 0.939 Ha; LiH −0.351 mHa veto vs 0.3705 µHa difference; BeH₂ estimate 0.176 Ha; FAQ vs §11.4 contradiction. Medium retained. |
| 075 | C | Medium | Throughput/energy/audit arithmetic confirmed; add main p.57:33–34 locator and W5-C4-07 (1.7 kWh not in public STAC record; 561 opt/s and 364,945 options/kWh imply 5.53 kW/0.922 kWh for 10 min). Medium retained. |
| 076 | CC | Medium | d=5 headline based on 3 trials; absolute governed LER worsens 0.0222→0.0519 (2.338×); d=1 row mixes binary Fgoverned and "0 errors"; add W5-SUP-01 (undefined governed logical fidelity F 0.9790/0.8273) and W5-D2-01 (four-decimal primitives/readouts on 3-trial/unstated basis). Medium retained. |
| 077 | CC | Medium | Four syndrome bits and 9+4 structure confirmed; Bacon–Shor-type checks are weight-6, not weight-3; full QASM `[UNVERIFIED]`. Medium retained. |
| 078 | C | Medium | Hilbert–Pólya phase locally constant and collapses to uniform 2π/ℓ ladder; printed `2πN(t)−1`; gaps non-uniform; Theorem 7.7 private GFTQC oracle. Medium retained. |
| 079 | CC | Medium | P≠NP proof-complexity bridge invalid; quote in Proof of Lemma 12.1 (`:2337–2340`), Theorem 12.7 `:2486–2490`, Lean `:324–334`; public Lean lacks `p_neq_np_final`/`gftqc_bridge`. Medium retained. |
| 080 | C | Minor | Table 9 H₂O-Fez `F_register` mean 0.6643 misprinted vs lane mean 0.64770769; term/accept-weighted 0.620685/0.638347; Bell column 0.9643 and totals 61/45/16/1,824 reproduce. Minor retained. |
| 081 | C | Minor | Per-fold shot budgets conflict with published run totals by 3–6×; published totals equal one allocation without ×3. Minor retained. |
| 082 | CC | Minor | Table 2 vs Appendix A accounting confirmed (18 min/1,080 s vs 31 s QPU; $1,728 vs $49.60); correct companion [3] locator to Zenodo 22179463 (22226553 is Lean supplement). Minor retained. |
| 083 | CC | Minor | Tables 5/6 residuals not reproducible from printed ordinates: all 24 Table 5 rows ratios 1.02×10⁵–1.32×10⁸ (5.0–8.1 orders); three Table 6 frontier rows 7.67–8.57 orders; t₄ factor 4.74×10⁷; ~22.5 orders only [36] 999.791571; correct companion [3] locator 22179463. Minor retained. |
| 084 | CC | Minor | She–Leveque phenomenological fit is not "certified" regularity evidence; positive h≥1/9 does not imply smoothness; remove spurious 578–610 locator (use 542–568). Minor retained. |

## 3. New validated findings (Issues 085–102)

Eighteen candidates survived red-team verification and severity calibration: **2 Major, 10 Medium, 6 Minor**, with no new Critical.

| New issue | Severity | Finding | Candidate origin |
|---|---|---|---|
| [085](../issues/085.md) | **Major** | Companion [1] H₂ Hamiltonian mixes the five-term parity-tapered diagonal with `cXX=cYY=+0.180931` (double the Bravyi–Kitaev/spin-symmetric weight) and misstates nuclear repulsion; claimed "exact FCI" `−1.9153678 Ha` is not H₂/STO-3G FCI. True electronic FCI is `−1.857275030 Ha` (`−1.137306036` total); all 10 H₂ commits are 57.503–58.077 mHa below (~36× chemical accuracy); correlation 20.307 vs 78.403 mHa. Cross-ref 067 (corrected printed-model values) and 022/003. | W5-COMP1-01 |
| [086](../issues/086.md) | **Major** | Companion [1] "exact FCI" references for LiH/H₂O/BeH₂ are truncated active-space CAS energies (CAS(2e,3o)/CAS(4e,3o) active {3,4,5} frozen {0,1,2} (9 Sz=0 determinants)/CAS(4e,3o)), while full-basis CCSD is <1×10⁻⁹ (effectively 0)/0.0105/0.1163–0.1167/0.3997/0.443 mHa from full FCI; CCSD is numerically exact in the actual 1-virtual active spaces (<1e-8 mHa), reversing "matched/exceeded CCSD." 12/22 commits use truncated refs and 10/22 H₂ runs are invalid via 085. | W5-COMP1-02 |
| [087](../issues/087.md) | **Medium** | Companion [1] active-space descriptions contradict Hamiltonians/references: H₂O reported reference/coefficients match a 3-orbital CAS(4e,3o) active {3,4,5}/frozen {0,1,2} (−74.9673107 Ha; 62 total/61 measured terms, 22 all-Z incl id/21 non-id, 13 QWC groups 21+7+7+4+4+4+4+2+2+2+2+1+1, 6 qubits; ground indices 54/27/45/30/51), not the declared 5 (all 5-orbital CAS ≥1.68 mHa lower); BeH₂ matches 3-orbital CAS(4e,3o), not 4 (all 4-orbital CAS ≥2.85 mHa lower); TS "CASSCF(6e,6o)" is impossible with 6 qubits/3 spatial orbitals. Exact orbital identities `[UNVERIFIED]`. | W5-COMP1-03 |
| [088](../issues/088.md) | **Medium** | Companion [1] state-preparation angles are seeded from the classically diagonalized dense active-space ground eigenvector; §13.11's claim that the trial subspace spans the "full active-space configuration space" is false (2-parameter manifold vs 9/9/9-dim Sz=0 spaces; TS rank 5 vs 9). Classical seeding is the defect, not the disclosed §8.2 procedure itself. | W5-COMP1-04 |
| [089](../issues/089.md) | **Medium** | Companion [4] Table 2 ε⁻² path counts (10⁻⁶→2.1×10¹⁴) conflict with Table 5's "2,097,152 paths reach 10⁻⁶" by 1.0×10⁸; 2²¹ matches Table 2's requirement at 10⁻², likely an exponent typo. Payoff-variance and MC/QMC basis undisclosed. | W5-C4-01 |
| [090](../issues/090.md) | **Medium** | Companion [4] Table 3 crisis counts 25/12/16/14 of 200 (12.5/6.0/8.0/7.0%) do not reconcile with breach rates 4.97/5.72/3.58/2.66% (implied full samples 503/210/447/526); caption "1.4–3.2 points" should be 1.08–3.22; EWMA crisis count 12 < governed 14; denominators/window definition absent. | W5-C4-03 |
| [091](../issues/091.md) | **Medium** | Companion [36] claims certification of 10⁸ zeros at |ζ|≤5.3×10⁻²⁴, inconsistent with [3]'s public record of first 300 zeros, worst 3.06×10⁻¹³ (5.8×10¹⁰× weaker); [3] never states 5.3×10⁻²⁴ or "hundred-millionth." 4.27×10⁷ height is compatible with N(T)≈10⁸, so not impossible; hidden run `[UNVERIFIED]`. | W5-COMP23-01 |
| [092](../issues/092.md) | **Medium** | Companion [3] universal Hodge Theorem 10.7 relies on an unproved GFTQC oracle; public Lean has only finite Künneth `decide` and vacuous `Tower` aliases, so finite-family validation cannot establish the universal claim. Public-Lean absence already tracked in 050 (cross-ref, not double-counted). | W5-COMP23-02 |
| [093](../issues/093.md) | **Medium** | Companion [3] BSD "proof" assumes m-Selmer equality (requires Sha[m]=0 unproved), misapplies functional-equation parity to algebraic rank (parity conjecture), and invokes a GFTQC oracle in Theorem 11.10; `ralg:=rank E(Q)` and `ran:=ord_{s=1}L` are distinct (candidate's "ralg = analytic rank" error dropped); Lemma 11.4 empirical for ran≥2. | W5-COMP23-03 |
| [094](../issues/094.md) | **Medium** | Companion [1] FAQ "Nothing was simulated. Every fidelity is real hardware output" contradicts its disclosed GKLS/Lindblad substrate model and model-derived substrate fidelities/LER/boundary-flux/runtime gates; actual simulated share `[UNVERIFIED]`. | W5-COG-02 |
| [095](../issues/095.md) | **Medium** | Companion [4] Table 6 VaR 99% 2.32634787 and ES 99.9% 3.36709008 are unlabeled standard-normal constants with no portfolio/scale/horizon/quantile algorithm; abstract's "every risk number is an expectation" elides VaR's inverse-CDF step. Constants themselves are correct N(0,1) values. | W5-COG-05 |
| [096](../issues/096.md) | **Medium** | Companion [4] "7-T magic-state budget by direct injection" for the full STAC-A2 risk workload is undefined and implausible against companion [1] T-count accounting (~37–90 T/rotation; ~17 T per per-Pauli-term circuit; H₂O 1,824–1,830 T/run); no definition or distillation factory. Inference confidence Medium. | W5-COG-06 |
| [097](../issues/097.md) | **Minor** | Companion [1] Table 20 Pauli-term counts mix total/measured conventions; BeH₂ equilibrium 33 contradicts §12.1/Fig. 31/notebook 34 (33 measured + identity); LiH 52/51, TS 62/61, H₂ 6/5; H₂O identity accounting ambiguous. | W5-COMP1-06 |
| [098](../issues/098.md) | **Minor** | Logical-memory "~100× lifetime extension" contradicts "F<0.5 by round 12" (threshold-crossing 8.33×; exponential models ~29–60×); no baseline curve/lifetime definition (`[UNVERIFIED]`). | W5-COMP1-07 |
| [099](../issues/099.md) | **Minor** | Readout-error calibration conflicts across Table 16 (0.84–1.42%), Fig. 45 (1.25–1.85%) and §19.5 certificate (0.0125=1.25%); cz and Bell-loss agree; T1 1-µs snapshot differences dropped. Authoritative calibration snapshot `[UNVERIFIED]`. | W5-COMP1-08 |
| [100](../issues/100.md) | **Minor** | Audit-ledger/metadata slips: "30 identifiers per run" vs 30 total H₂/198 campaign; Pittsburgh log filename June 1 vs printed May 31 00:43:25 UTC; Table 18 ±0.911 vs Table 17 ±0.910 (printed model); Marrakesh/Fez mean cz ratio 0.695 vs "roughly 0.65×". LiH 94.6 "tightening" false positive dropped. | W5-COMP1-09 (corrected) |
| [101](../issues/101.md) | **Minor** | Companion [4] FRTB P&L Attribution claim misstates Basel MAR32 PLA: 250-day RTPL-vs-HPL Spearman/KS traffic light, not run-to-run identity; "governed commit passes by construction"/"Monte Carlo structurally fails" wrong. | W5-C4-05 |
| [102](../issues/102.md) | **Minor** | Main PDF outline has 54 entries and omits printed Appendix F (p.63:17) and References (p.64:1); §14–§21 are bookmarked beneath the unnumbered p.39 "Higher-order interaction structure" divider. Regenerate bookmarks and validate outline dump. | W5-DISC4-01 |

## 4. Candidate triage: promote / merge / drop / hold

**Disposition of the 54 wave-5 candidate headings: 18 promote, 23 merge, 10 drop, 3 hold.** Totals: 18+23+10+3 = 54. Four promoted-minor candidates were redirected to existing issue addenda (W5-COMP1-05, W5-COMP23-04, W5-SUP-02, W5-C4-08), leaving 18 new issue numbers.

**Promoted to new issues (18):**

| Candidate | Issue | Severity |
|---|---|---|
| W5-COMP1-01 | 085 | Major |
| W5-COMP1-02 | 086 | Major |
| W5-COMP1-03 | 087 | Medium |
| W5-COMP1-04 | 088 | Medium |
| W5-COMP1-06 | 097 | Minor |
| W5-COMP1-07 | 098 | Minor |
| W5-COMP1-08 | 099 | Minor |
| W5-COMP1-09 | 100 | Minor |
| W5-C4-01 | 089 | Medium |
| W5-C4-03 | 090 | Medium |
| W5-C4-05 | 101 | Minor |
| W5-COMP23-01 | 091 | Medium |
| W5-COMP23-02 | 092 | Medium |
| W5-COMP23-03 | 093 | Medium |
| W5-COG-02 | 094 | Medium |
| W5-COG-05 | 095 | Medium |
| W5-COG-06 | 096 | Medium |
| W5-DISC4-01 | 102 | Minor |

**Merged into existing issues (23):**

| Candidate | Target(s) | Addendum scope |
|---|---|---|
| W5-COMP1-05 | 063 | LiH 14–29 iteration slip; [1] Table 7 has no iteration column |
| W5-C4-02 | 022 | CVA 10⁻⁶ bp error claim vs Table 8 errors; cross-ref 075 |
| W5-C4-04 | 022 | Greek "machine precision" vs Table 10 errors; cross-ref 075 |
| W5-C4-06 | 022 | American put Le Floc'h benchmark is "published reference", not exact |
| W5-C4-07 | 075 | "~1.7 kWh" run-energy provenance conflicts with public STAC summary |
| W5-C4-08 | 021 | Hang Seng (31)/DAX (85) index-universe definition missing |
| W5-C4-09 | 042 + 038 | Companion [4] license/entity metadata and reference locators |
| W5-COMP23-04 | 014 | Companion [3] §9 BKM/enstrophy intro misstatement |
| W5-COG-01 | 017 | FAQ denies shot-level post-selection vs 83.8–91.3% retention |
| W5-COG-03 | 004 | d=1 no-syndrome-decode claim vs parity checks/syndrome stream/QASM |
| W5-COG-04 | 068 | Bell-pair patches modeled as 4×4 density matrices; 300-qubit reading conditional |
| W5-COG-07 | 022 | Duplicate companion [4] CVA/Greek table contradictions |
| W5-COG-08 | 021 | Per-Pauli expectation vectors not in public per-run tables |
| W5-COG-09 | 017 | SHA-256 "signed at commit time" / cryptographic-integrity overclaim |
| W5-COG-10 | 004 (+063) | 4-D Newton T-injection budget identical to 2-D run |
| W5-SUP-01 | 076 | Governed logical fidelity F 0.9790/0.8273 undefined |
| W5-SUP-02 | 073 | QuEra/Quantinuum vendor fidelity figures; QuEra values pre-distillation |
| W5-D2-01 | 076 | Four-decimal primitive fidelities/readouts on 3-trial or unstated basis |
| W5-D2-02 | 063 | Notebook cell 46 "six distinct operations" vs ten operations in [1]/Table 4 |
| W5-DISC4-02 | 037 | Duplicate Hopfield citation, punctuation, "neither" with three items |
| W5-CIT-02 | 038 | Systematic missing DOIs and metadata consistency |
| W5-CIT-04 | 049 + 015 | Rank transform 0.70724; AlphaEvolve LABS Problem 6.28 with corrected 14.08 attribution |
| W5-CIT-05 | 038 | [2]/[3] DOIs printed but not hyperlinked |

**Dropped (10):**

| Candidate | Reason |
|---|---|
| W5-D1-01 | "All three systems" scope looseness adds nothing beyond 002/033 (no AlphaFold or Dream-RSI run) |
| W5-D1-02 | "Cut by two-thirds" vs 68.04% is an ordinary approximation; p.4 card does not print the phrase |
| W5-D1-03 | "10³³⁰" vs 1.4726×10³³⁰ already recorded in 020 as approximate |
| W5-D1-04 | AlphaFold "PDB/one predicted structure" shorthand explicitly dropped in wave-2 (002/035) |
| W5-D1-05 | "No central controller" location p.1:37/44, not p.6/p.13; duplicate of 016 |
| W5-D1-06 | Table 3 "proves it to machine precision" already inside 022 (pp.12,17,38–39,59–60) |
| W5-PUB-O1 | Ising c=0.5103 vs exact 0.5 optional calibration observation already in 012 family |
| W5-PUB-O2 | Table 19 1% pairwise R² overparameterization already in 024 |
| W5-PUB-O3 | H12 exact-reference precision already in 022/069 |
| W5-PUB-O4 | Verified non-error: first-300 spacing ratio 0.61680195 and first-100 mean 1.003638871 reproduce from mpmath |

**Held (3):**

| Candidate | Reason |
|---|---|
| W5-CIT-01 | ORCID records minimally populated; ORCID sync is opt-in, absence is not a defect |
| W5-CIT-03 | AIX vendor pages drifted (June 7 date, 183 environments, redirect); external page drift not charged to deposit |
| W5-D3-LEAD-01 | Harmslab/Sailer–Harms datasets match the five uncited Figure 33 labels, but exact decompositions reproduce none of the seven plotted percentages; unresolved source lead for 031/049 |

## 5. Key corrections

### 5.1 Issue 024 — exact reference-coded baselines and nullity

Converged CGLS and LSQR on the seed-0 split (119,489 train / 29,872 test) agree: reference-coded exact nullspace min-norm is baseline-dependent, giving **test R² 0.87392568 for reference category A(0)** (`0.8739256805`; train R² 0.93362988) and **0.88088781 for reference category Y(19)** (`0.8808878109`). Across all 20 references A–Y the reference-coded min-norm spans **0.87392568 (A) to 0.88095323 (R)**.

- **Withdrawn:** wave-4's `0.87463548` A(0) value is not reproduced by any converged method, matches none of the 20 reference baselines, and does not occur on the CGLS trajectory (early max 0.87409; converged 0.87392568 by ~10,000 iterations). W5PublicData's `0.87398288`/`0.88088681` are not converged (gradient relative norms 3.2×10⁻⁷/1.7×10⁻⁷ at 6,000 iterations; their own design at 6,000 iterations yields the exact values). Both are dropped.
- **Nullity:** the 491 training-missing triple-category indicators (440 globally absent + 51 test-only; 59 test rows) span rank **488**, with **3 linear relations from the three missing pair categories on positions 0×3/sites 39×54: (A,D), (D,D), (T,D)**. Nullity = 488, not 488+3.
- **Prior values:** geometric min-norm CGLS 0.88093521, Jacobi-PCG 0.87982470, unscaled-constant Helmert 0.88091330 (reproduced in wave 5), and 60-seed geometric range 0.87491654–0.89201721 (mean 0.88357358) are retained as prior/not re-run. The reproducibility defect and non-unique test predictions remain **Medium**.

### 5.2 Chemistry cluster (085–088)

- **H₂ Hamiltonian convention (085).** Standard H₂/STO-3G has both a five-term parity-tapered XX-only form (`cXX=+0.180931`, `E_nuc=0.719969` added separately) and a six-term Bravyi–Kitaev/spin-symmetric form with `cXX=cYY≈+0.090466`. Companion [1] mixes the five-term diagonal with `cXX=cYY=+0.180931` (double the six-term weight), cancelling the single-excitation exchange splitting and doubling the HF–double coupling to 0.361862; its `−1.9153678 Ha` is not any H₂/STO-3G eigenvalue. Do not claim "YY never appears"; state the hybrid/double-weight error.
- **Energy conventions.** H₂ energies in [1] are electronic-only; true electronic FCI is `−1.857275030 Ha` (`−1.137306036` total with `E_nuc`). LiH/H₂O/BeH₂ `E_HF` values are total; `cII=−1.052373` is the electronic constant, not nuclear repulsion plus constant. True correlation is 20.307 mHa vs the paper's 78.403 mHa (3.86× too large).
- **H₂ commit errors.** The exact 10 H₂ commits are 57.5033–58.0771 mHa below true FCI (35.94–36.30× chemical accuracy); reference shift 58.0927 mHa (full precision). For Issue 067, the printed wrong-H arithmetic (R=0.874275, θ*=−0.4267, E_min=−1.915368, E(−π/2)=−1.402955, 0.5Rδθ²=0.219 µHa, 3-point fit R=1.3401) remains correct for that wrong Hamiltonian; corrected H5 values are R=0.816179, θ*=−0.223538, E_min=−1.857272 (six-digit; −1.857275 full), E(−π/2)=−1.222024, 0.5Rδθ²=0.204 µHa, expectations −0.9751/+0.9751/−1/−0.221681.
- **Active-space FCI references (086).** H₂ is not an active-space truncation (full 2-orbital space; its error is 085). 12/22 commits use truncated active-space references (3 each LiH/H₂O/BeH₂-eq/TS) and 10/22 H₂ runs are invalid via 085. LiH/H₂O/BeH₂ CAS gaps to full STO-3G FCI are 5.217/45.086/32.158 mHa; commit errors vs full FCI are LiH +5.27–5.39, H₂O +45.14–45.36, BeH₂ +32.16, TS ≈+54–55 `[INFERENCE]`; full-basis CCSD−FCI 0.000003/0.0105/0.1163–0.1167/0.3997/0.443 mHa. CCSD is exact in the actual 1-virtual active spaces (<1e-8 mHa), so "CCSD is not exact on H₂O/BeH₂" and "matched/exceeded CCSD" reverse. The paper's general CCSD residual ranges are consistent with full-basis CCSD; the defect is comparing active-space-FCI-relative commit errors against full-basis CCSD residuals.
- **Active-space descriptions (087).** H₂O’s reported reference/coefficients match a **3-orbital CAS(4e,3o)** active canonical MOs {3,4,5}, frozen {0,1,2}, E=−74.9673107 Ha (7.3 µHa from printed), 62 total/61 measured terms (22 all-Z incl id/21 non-id), 13 QWC groups, 6 qubits, ground support 54/27/45/30/51; all 5-orbital CAS choices ≥1.676 mHa lower. 4-orbital CAS(6e,4o) {0,3,4,5}/frozen {1,2} is a false match (168–193 terms/46–64 QWC groups depending mapping; wave-6 script 175/47; 8 qubits; different CI indices). BeH₂ reference, 34 terms and c(ZIIIII)=+0.320544 match 3-orbital CAS(4e,3o) (all 4-orbital CAS ≥2.85 mHa lower); LiH CAS(2e,3o) exact; TS ‘CASSCF(6e,6o)’ impossible for 6 qubits/3 spatial orbitals. Exact orbital identities remain `[UNVERIFIED]`.
- **Classical angle seeding (088).** §8.2 explicitly derives state-prep angles from the dense active-space ground eigenvector; angles match `2 arcsin(FCI coefficient)` (H₂O 0.093821/0.060006 vs 0.0939/0.0601; BeH₂ 0.118956/0.012752 vs 0.1190/0.0128; LiH 0.23187/0.06171 vs 0.2320/0.0621). §13.11's claim that the trial-state subspace spans the full active-space configuration space is false: a two-Pauli-rotation manifold supports up to 4 determinants (paper lists 3), FCI supports 2–5 (H₂O 5, two of weight 0.005443 omitted), full Sz=0 spaces are 9/9/9, TS rank 5 vs 9. Literal `PQ|HF⟩=|000000⟩` amplitude ≈0.00141 (H₂O)/0.00038 (BeH₂) `[INFERENCE]`/`[UNVERIFIED]` gate convention.

### 5.3 Companion [4] exactness and merge-target resolution

- **Exactness cluster → Issue 022.** W5-C4-02 (CVA "tracks analytic to 10⁻⁶ bp" vs Table 8 errors 0.000026–0.000358 bp; Table 6 vs Table 8 same-quantity 39.81642100 vs 39.816447), W5-C4-04 (Greeks "machine precision" vs Table 10 errors Δ 1.0×10⁻⁹, Γ 7.7×10⁻¹⁴, vega 2.6×10⁻¹³, ρ 6.7×10⁻⁸, θ 1.4×10⁻¹¹; exotic 3.48×10⁻⁷), W5-C4-06 (American put 6.0874933186 is Le Floc'h's fixed-ΔS published benchmark, not exact; Table 4 column is "Published reference"), and W5-COG-07 (duplicate CVA/Greek contradictions) merge into **022**, cross-ref 075.
- **Issue 075 scope.** Retains throughput/energy/audit scope and receives main p.57:33–34 plus W5-C4-07 (public STAC NVDA231030: 561 options/s, 364,945 options/kWh, implied 5.53 kW and 0.922 kWh for the 10-min run; 1.7 kWh requires 18.4 min; sub-benchmark duration undisclosed).
- **Other dispositions.** W5-C4-08 goes to **021** (missing public universe definitions). C4-01, C4-03 and C4-05 become standalone **089, 090, 101**. W5-COG-05's VaR/ES constants are mathematically correct for N(0,1) but undefined as applied risk measures → **095** (definition/measurement validity, not arithmetic). Companion [4] PDF is **25 pages**, not 10.
- **Candidate-text corrections.** W5-C4-06's quote is corrected: Table 4 column is "Published reference"; Table 6's "Exact reference" column does not contain the American put; overstatement is Table 4 "Governed: exact", caption `:764`, and text `:749`.

### 5.4 Companion [2]/[3]/[36] and Lean

- **10⁸-zero claim (091).** [36] §10.2/§13.1 claims certification to the 100-millionth zero at |ζ|≤5.3×10⁻²⁴; [3]'s public record is first 300 zeros, worst residual 3.06×10⁻¹³ (5.8×10¹⁰× weaker), and never states 5.3×10⁻²⁴ or "hundred-millionth." The 4.27×10⁷ height is compatible with N(T)≈10⁸, so the contradiction is scope/threshold vs public record; a private later run remains `[UNVERIFIED]`.
- **Hodge (092).** [3] Theorem 10.7 closes universal Hodge via an unproved GFTQC oracle (`gftqc_hodge`); public Lean has only finite Künneth `decide` and vacuous `Tower` aliases; finite 7 families cannot establish the universal claim; K3 "rank 2=ρ" holds only generically (special K3s up to ρ=20). Public-Lean absence is already in 050 (cross-ref, not double-counted).
- **BSD (093).** Candidate's "ralg = analytic rank" error dropped: `ralg(E):=rank E(Q)` at `:2049`, `ran(E):=ord_{s=1}L(E,s)` at `:2068`. The proof asserts m-Selmer equality (requires Sha[m]=0), misapplies functional-equation parity to algebraic rank (parity conjecture, not proved), and Theorem 11.10 is a GFTQC oracle; Lemma 11.4 supplies empirical support for ran≥2. Medium proof-status gap.
- **Navier–Stokes (014 addendum).** [3] §9 intro says "control of enstrophy Ω precludes blow-up"; BKM requires ∫₀^{T*}‖ω‖_{L∞}dt (Lemma 9.1 and [36] state it correctly, and Lemma 9.3 restores a conditional argument). Isolated intro misstatement merged into 014.
- **Lean counts and provenance.** `print_axioms.lean` prints 6 names (4 Table 4 declarations + `ns_official`/`bsd_official` definitions); `Millennium.lean:383–404` prints 22 names (20 of 21 non-final Table 4 declarations, all except `bsd`, plus `klein_frame_strict_ratio_two`/`Promote.tower_closes`); six `*_final` declarations absent and 0 `gftqc_`. v1→v2 diff is only README.md and audit.py (BSD/P-vs-NP CLOSED→CONDITIONAL in v2; Lean file identical); public Lean lacks `p_neq_np_final` and `gftqc_bridge`.

### 5.5 Other material corrections

- **Wave-5 agent-error register corrected before adoption.** W5PublicData's 0.87398288/0.88088681 dropped (not converged); wave-4's 0.87463548 dropped; wave-4's "0.87392568 is under-converged" and "nullity 488 plus 3" wording withdrawn; W5CitationsProvenance/Issue 015 corrected (AlphaEvolve Problem 6.28 ran, but 14.08 is pre-existing Barker lower bound); W5Validate1's Issue 004 "only two substantive variants" nuance retained; Issue 049 rank refinement (0.70724 orders ≥3 vs 0.69024 orders 3–4 only); Issue 038 missing `[2]/[3]` subtitle bullet now supplied; W5-COMP1-09 item 4 LiH 94.6 false positive dropped; W5-COG-04 300-qubit reading conditional on 4×4 Bell-pair model; W5-D2-02 confined to notebook cell 46; W5-C4-06 "Published reference" label corrected; W5-COMP23-03 `ralg` corrected; W5-COMP1-08 §14.1 locator `:3248–3255`; W5-COMP1-06 H₂ 5-vs-6 and H₂O identity reported as open tensions; companion [4] is 25 pages.
- **Main-paper corrections.** 002 Table 2 row label; 003 derived 26/12 operator dimensions and 156 attribution; 004 two four-requirement variants and main p.33 0.0118-only; 005 Bellec–Fritz locator; 006 synthetic 1.8/4.6 illustrative only; 008 soften "internally inconsistent"; 010 midpoint vs mean; 019 inverse-design landscape wording; 027/038 PRINTED URL vs PDF hyperlinks; 038 missing subtitles; 042 DataCite rights and creator records; 043 locators and third-party-record qualification; 045 chemistry scope/transition locator; 046 split realization vs fraction; 059 FAQ locator (`:3933–3934`); 061 three H₂O samples; 062 §13.4/§19.6 locators and RY sign; 067 "different days" → same-day 95 minutes apart; 068 3×85 data vs 3×169 full unrotated; 076 FAQ locator and binary Fgoverned wording; 077 weight-6 Bacon–Shor checks; 079 Proof/Theorem/Lean locators; 082/083 companion [3] Zenodo 22179463; 084 remove 578–610 locator.
- **Citation/provenance corrections.** All 43 references are cited at least once and exist; all tested live URLs return HTTP 200; no fabricated reference. [21] carries three working hyperlink annotations for the ARC scorecard even though the visible text omits the URL. [2]/[3] and [39] printed DOIs are not hyperlinked; hyperlinked refs are [21] (scorecard ×2 + AIX), [36] (DOI), [37] (OpenAI ×2), [39] (RCSB 3U7Q), [41]–[43] (GitHub); [38]/[40] have no external link (only [40] internal GoTo to [21]); [2]/[3] main refs match Zenodo titles, with subtitles only on PDF title pages. Companion [4] reference [1] lacks DOI/version and [26] lacks URL/date/report ID. ORCID records are minimally populated (Holt 3 works; Ovseyenko 0), but ORCID sync is opt-in and not charged as a deposit defect. AIX vendor pages remain drifted (external, not a deposit defect). Newer same-author deposit *Game Over* (Zenodo 25309463, 17 Dec 2026) contains no correction/retraction and does not cite the target by DOI.

## 6. Verified non-errors / negative results (wave-5)

- **Discovery slices.** pp.1–17 yielded 0 new material defects beyond Issues 001–084 (6 near-misses rejected/duplicated); pp.18–34 yielded no new Critical/Major/Medium defect (only W5-D2-01/D2-02); pp.35–49 yielded 0 new material defects; pp.50–65 yielded no new Critical/Major/Medium defect (only W5-DISC4-01/02). All arithmetic in Tables 4–22, value-bearing Figures 10–25, Table 22 correlation (r=0.98373955→0.984), Table 21 centroid separation 0.4522, Table 16 v2 vector norm²=1.00000714, raw GB1 variance sum 1.000000 and pairwise ceiling 0.614911 reproduce. PDF outline facts reproduce (54 entries; Appendix F/References missing; p.39 nesting). The main PDF subject note is source content (041). All 43 references are cited; no broken link or new citation metadata error.
- **Public-data / math reanalysis.** GB1 CSV SHA-256 matches; 149,361 rows, 10,639 missing (6.65%), 29,477 exact zeros; raw ANOVA orders 1–4 = 0.1856030963/0.4293075551/0.3083659970/0.0767233515, ≥3 share 0.3850893485, ceiling 0.6149106515; Box–Cox raw-fill Table 17 reproduces exactly; Box–Cox λ peak ≈−0.5275; FWAA measured 8.76196565571 and full-grid order-≤3 projection rank 8/top WWLG 6.4192; ARC scorecard SHA-256 matches and all aggregates reproduce (25/25 environments, 183/183 levels, 6,921 actions, 168 at 115, mean 112.34742, baseline 17,135, 7 sub-100 levels); SK48 replay has 382 records/381 non-reset/377 intervals with matching timing stats; PDB metrics (KaiB 9.210452/9.010081/8.574686 Å; 93/98 core; 96/108 full; AdK distances/Table 22 correlation), Weinreich/Khan ANOVA, Szendro Table 2 C/D/E, LABS optima n=3–27, first-24 zero ordinates, first-300 spacing ratio 0.61680195, first-100 mean 1.003638871, and mpmath smooth N(T) evaluations reproduce. Table 12 scaling/qubit totals, Table 22, Yang–Mills endpoints, Table 5 sums, Table 6 margins, Figures 16–19/21/23/24 and Table 10/11/12/13 values verify.
- **Chemistry positive controls.** H₂O matching 3-orbital CAS(4e,3o) {3,4,5}/frozen {0,1,2} gives −74.9673107 Ha (7.3 µHa from printed), 62 total/61 measured terms, 13 QWC groups, 22 all-Z incl id/21 non-id, and indices 54/27/45/30/51; 4-orbital CAS(6e,4o) gives −74.9673307 but 168–193 terms/46–64 groups and different CI indices; BeH₂ 3-orbital CAS(4e,3o) gives −15.5628731537 (2.3 nHa), 34 terms, and matching `c(ZIIIII)=+0.320544`; LiH CAS(2e,3o) exact; full-basis CCSD residuals as listed; H₂O RHF at stated geometry −74.963049. Companion [1] H₂O energies, BeH₂ Pauli terms, Bell/cz metrics, Table 9 F_register weighted means, totals 61/45/16/1,824, and Figure 24 values/primitive fs reproduce. The H₂ five-term convention itself is standard; the defect is the hybrid/double-weight operator.
- **Companion [4] positive controls.** Heston European 16.070154917028834 matches Lewis 48-digit reference; VaR 99% 2.32634787 and ES 99.9% 3.36709008 are exact N(0,1) constants; American put published-reference label is correct in Table 4 (the overstatement is "Governed: exact"/caption/text); 19,412/561=34.60×; 19,412×0.5 kWh/s=34.94 GW; STAC public constants verify (561 options/s, 364,945 options/kWh); companion [4] page count is 25.
- **Companion [2]/[3]/[36] and Lean.** All Table 5–9 FCI dimensions and H30 C(30,15)²=2.406×10¹⁶; H10/H100 determinant arithmetic; companion [3] Tables 5/6 first-24 ordinates and Table 7 N(T) values; Appendix A worst 3.06×10⁻¹³; Table 2 cost rows sum 37,440 s/$59,904, condition numbers, table gaps, and Hodge convolution; BSD curve ranks 0,1,2,3; [36] vorticity attribution 97.25%, cost/time arithmetic, and 10^16 windings. Public Lean zip hashes match; `Millennium.lean` 404 lines, `Tower.lean` 30 lines, no textual `sorry`/`axiom`; 21/27 Table 4 names present; `audit.py` reproduces committed output; v1/v2 diff confirmed; public `Promote.tower_closes` is generic; `Tower.universal`/`poincare_control` vacuous; `P_neq_NP_of_proof_lower_bound` consumes the bridge as an explicit hypothesis.
- **Validation negative results.** All 84 prior issues survived; no prior severity changed. 60-seed geometric range, geometric/Helmert/Jacobi-PCG values were not all re-run (Helmert 0.88091330 reproduced); earlier-wave values otherwise stand as prior. Issue 006's 1.8%/4.6% are illustrative only. Issue 008's alignment ambiguity is real; 010's midpoint correction is arithmetic only; 027/038 URL issue is visible-text-only; 042's DataCite rights and creator records are verified; Issue 062's RY sign/arbitrary-rz contradiction is confirmed; Issue 073's Quantinuum values remain unlocated; Issue 077's full QASM remains withheld.

## 7. Limits and access

Withheld Seed IQ methods/operators/governance/memory/self-verification/certificates/internal splits and QPU records remain `[UNVERIFIED]` (Issue 001) and were not requested or reconstructed. Live external checks (Zenodo/DataCite/OpenAlex/arXiv/Crossref/PMC/publisher/ORCID/vendor pages, ARC scorecard and SK48 replay, STAC/NVIDIA pages) are snapshots dated 2026-12-27 and may change. Specific wave-5 access limits and non-reproductions:

- **Issue 024:** 60-seed geometric range 0.87491654–0.89201721 and geometric/Helmert/Jacobi-PCG solver values were not all re-run in red-team (Helmert 0.88091330 reproduced in validate2); full rank-revealing factorization proving no extra null direction outside the 491 missing-triple span was not completed, though SVD rank of the missing-triple indicator matrix is exactly 488 and converged solvers are orthogonal to it to 1.7×10⁻¹³/5.2×10⁻¹⁴.
- **Issues 006/007/009/026:** synthetic exact spurious ≥3 shares construction-dependent (1.82–3.04%/3.27–4.01%; real-grid 0.4223–0.4284); 21% AdK contact turnover not recomputed; lymphotactin 72.9064% reproduces exactly under Cα 8 Å/common-residue Jaccard (2JP1 model 3 chain B); AdK open–closed 21.2422%, closed–closed 9.8472%.
- **Issue 018:** IBM PAYG $96/min was not re-fetched in wave 5; companion wall-time/cost/T arithmetic verified; prior $1.60/QPU-s source retained.
- **Issues 021/062/077/099:** full 214-line QEC QASM and non-displayed PUBs are not deposited; chemistry calibration windows/abbreviated job prefixes are public while full 32-character workload IDs are NDA-gated; circuit_01/circuit_02 beyond excerpts are withheld; authoritative readout calibration snapshot is `[UNVERIFIED]`.
- **Issues 038/042/043:** external [8] AMM DOI, [16] Crossref, [42] live update, and ORCID creation dates were not re-checked in wave-5 red-team; DataCite rights/creators and Zenodo JSONs were verified; vendor pages are external and not charged.
- **Issues 044/050/064/065/066/067/074/085:** raw 26 conformer coordinates not deposited; Lean toolchain build not run (static source inspection only; prior "compile exit 0" unverified); H100 QPU energies/records and exact `t₁,₀₀₀,₀₀₀` not computed; proprietary commit/snapping/selection pipeline, per-term QPU vectors, exact active-space orbital identities, and literal gate definition for the product term remain `[UNVERIFIED]`.
- **Issues 075/089/095/096/101:** companion [4] QPU job records, portfolio/constituent data, elapsed times, "7-T" definition, FRTB RTPL/HPL data, and the STAC-A2 premium audit report are not deposited; public STAC summary and companion arithmetic were verified. [38] FeMoCo and [40] ARC timing remain unlocatable; the five Figure 33 landscapes still lack sources (Harmslab candidate datasets do not reproduce plotted values).
- **Companion [1] / [3] ownership and source drift:** companion [4] is 25 pages, not the 10 pages in the wave-5 context; [2]/[3]/[39] printed DOIs are not hyperlinked while [21],[36],[37],[39] RCSB,[41]–[43] are linked; companion [4] license/entity metadata unsettled. Proprietary boundary remains in force.

## 8. Reproducibility and change control

Wave-5 staging materials, frozen layouts, fetched records, and scripts are kept in machine scratch at `/Volumes/GitVault/Local/tmp/audit-seediq-wave5-20261227/wave5/` (with working artifacts under `work/`) outside the repository and are not committed. No repository checks, tests, linters, formatters, or git operations were run for this report; wave-5 arithmetic was verified in frozen scratch, and durable wave-5 checks are added in [checks/verify_claims.py](../checks/verify_claims.py) by the integration phase (not run during wave-5 authoring). Prior-wave source checksums and retrieval notes remain under [sources/zenodo-22901503/manifest.json](../sources/zenodo-22901503/manifest.json) and [sources/public-data.md](../sources/public-data.md); new wave-5 checksums recorded in scratch include `arc/scorecard.json` SHA-256 `1d367d8cf961530c5f80cc714b2204aef7d0f1a2d1fd47526848e9017f47cb1f`, `data/gb1/four_mutations_full_data.csv` SHA-256 `14cfb23e04edcaf99daa106743782b9289c1c673fcb6193ed90f8f19d33755f3`, and the main PDF SHA-256 `8f88aa67b72ae43864601ba33672419bfa8a63aee25b306ed3958c58ddabc137`. Version metadata bumped **0.4.0 → 0.5.0** in `pyproject.toml`, `CITATION.cff`, and `codemeta.json` to mark the wave-5 register expansion (102 total issue files; 100 active severity-counted issues). The wave-5 severity calibration in `severity-calibration-wave5.md` is authoritative for final dispositions; any conflict with earlier wave drafts is resolved there. Wave-4 report corrections required by §7.1 and the wave-3 Issue 024 historical note have been applied to `audits/15-wave4-validation-discovery.md` and `audits/14-wave3-validation-discovery.md`.
