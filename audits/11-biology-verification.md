# Audit 11 — Molecular-Biology Verification

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27`
**Slice:** KaiB, adenylate kinase (AdK), GB1, severity ladder, claimed AlphaFold comparison, and associated biological inputs/provenance
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, 65 pages
**Date:** 2026-12-27
**Boundary:** Authors' Seed IQ operators, spectra, oracle values, and fitting implementation are withheld. This report treats withheld mechanisms as `[UNVERIFIED]`, not false, and does not attempt reconstruction.

---

## 1. Scope and methods

### 1.1 Scope

This report independently checks the molecular-biology claims in pages 1–12, 32, 36–44, 47–49, 53, 56–57, and appendices A–E (pages 59–63), using the public PDB structures and the FLIP/Wu-et-al. GB1 dataset already fetched into scratch:

- PDB structures: `2QKE`, `5JYT`, `4AKE`, `1AKE`, `1ANK`, `1E4V`, `1E4Y`, `2ECK`, `1D3Z`, `2LCL`, `1J9O`, `2JP1`.
- GB1 dataset: `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/data/gb1/four_mutations_full_data.csv` (149,361 rows; SHA-256 `14cfb23e04edcaf99daa106743782b9289c1c673fcb6193ed90f8f19d33755f3`).
- PDB SHA-256 checksums were computed for all input files (e.g., `2QKE` `2dfdbb6b…`, `5JYT` `27bd9e0b…`, `4AKE` `ff798ee8…`, `1AKE` `651e952f…`, `1D3Z` `21099cb8…`, `2LCL` `48743abd…`, `1J9O` `e8d99188…`, `2JP1` `450932dd…`).

Independent calculations were performed in scratch (`/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/scratch`) with Python 3.14/NumPy 2.5. No project gates, tests, or formatters were run, per assignment.

### 1.2 Methods

- **Sequence identity:** residue-wise comparison over explicitly aligned residue numbers from PDB ATOM/SEQRES records; identity = matching positions / aligned positions.
- **Structural comparison:** Cα Kabsch superposition (proper rotation, no reflection) and RMSD over stated aligned-residue subsets. Basin-mean and cross-group pairwise RMSDs were also computed as alternative definitions.
- **Contact turnover:** Cα–Cα contact sets at 7.0–7.5 Å cutoff with sequence separation abs(i−j) ≥ 3, scored by Jaccard distance `|C1 Δ C2| / |C1 ∪ C2|`; alternative cutoffs, atom selections (Cβ), and all NMR-model pairwise comparisons were tested. The paper states no definition, cutoff, or model-pair selection.
- **GB1 variance decomposition:** exact four-site q-ary ANOVA on the 20⁴ = 160,000 grid under uniform measure. Missing cells were filled with the observed mean, reproducing the paper's stated convention. Order components were computed as orthogonal conditional-expectation projections; order≥3 = orders 3 + 4.
- **GB1 fitting:** reference-coded one-hot ANOVA feature design (intercept + main + pairs + triples; 1 + 4·19 + 6·19² + 4·19³ = 29,679 columns) fitted by ordinary least squares on an 80/20 random split (`numpy.random.default_rng(0)`, train 119,489/test 29,872), plus ridge scans, full-data fits, minimum-norm fits, and full-grid order≤3 projections. These are standard public implementations of the paper's stated function class; withheld fitting details remain `[UNVERIFIED]`.
- **GB1 inverse design:** argmax over all 160,000 sequences of (a) full-grid order≤3 projection, (b) full-grid pairwise projection, (c) OLS and ridge fits of the stated class, and (d) an exclusion test with FWAA removed from the data.
- **Box–Cox:** λ = −0.5 transform tested under multiple zero-handling conventions because 29,477 measured fitness values are exactly 0.0; λ profiles were also scanned to test the "maximally additive" claim.

### 1.3 CogSecSkills methods applied

- `critical_review.claim_evidence_audit` — claim inventory and claim-to-evidence binding.
- `critical_review.reproducibility_assessment` — reproducibility of PDB-derived numbers, GB1 splits, fits, and inverse-design claims.
- `critical_review.statistical_validity_review` — variance decomposition, mean completion, Box–Cox zeros, held-out status, learning-curve model capacity.
- `critical_review.measurement_validity_review` — what the "severity" contact-turnover metric and 12/12/26/26 benchmarks measure.
- `critical_review.logical_coherence_review` — internal contradictions (one sequence vs 94.9% identity; 94 vs 98 residues; order≤3 vs 4-way FWAA).
- `critical_review.red_team_review` — adversarial testing of findings and rejection of false positives.
- `research_methods.evidence_grading` — evidence sufficiency and confidence.
- `osint_integrity.claim_provenance_verification` — provenance of PDBs, constructs, and seven-landscape data.

### 1.4 Evidence labels

`[OBSERVED]` directly in PDF/PDB/dataset; `[DERIVED]` independent calculation or logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` depends on withheld material. Verdicts use `supported`, `partial`, `overclaim`, `underclaim`, `unsupported`, `contradicted`, `unverified`.

---

## 2. Claim ledger

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A11-C01 | p. 1–2, title/abstract | "Surpassing AlphaFold, AlphaEvolve, and Dream-RSI"; KaiB "assigning all 26 unlabelled conformers correctly"; GB1 "38.5% … R2 = 0.88 … FWAA 8.76×" | Public PDBs, GB1 data, withheld Seed IQ operator; no AlphaFold run | Mixed: public data + withheld operator + literature | partial | 38.5% verified on mean-filled grid; FWAA inverse claim contradicted (A11-01); AlphaFold part not an empirical AlphaFold test (A11-02); 26/26 is `[UNVERIFIED]`. |
| A11-C02 | p. 5, Table 1 | AlphaFold 2/3 column: "one predicted structure; pairwise class, held-out R2 ≈ 0.61"; Seed IQ "captures ≥3-body structure, R2 = 0.88; inverts to design (FWAA 8.76×)" | No AlphaFold output; 0.61 is the fitted GB1 pairwise comparator | None for AlphaFold R2; literature only | overclaim | Paper itself says GB1 score "is not an AlphaFold inference score" (p. 12), Tables 13 ("not an AlphaFold run") and p. 8 (AlphaFold 3 is nonlinear, not additive-plus-pairwise). |
| A11-C03 | p. 7, Table 2 | "KaiB: two folds; all 26/26 conformers assigned correctly with fold labels withheld" | 2QKE (6 chains) + 5JYT (20 models); withheld operator; Table 16 | PDB counts public; operator withheld | partial | Counts verified (6 + 20 = 26); blind operator output cannot be independently reproduced. Labels correspond exactly to PDB source; sequences differ (A11-07). |
| A11-C04 | p. 7, Table 2 | "KaiB: the single-fold reference lies +10.850055 above ground; absolute energy error 7.1 × 10−15" | Withheld operator/oracle | Operator only | unverified | Internal arithmetic: E0 = −13.991065, +10.850055 gives −3.141010; Fig. 30 displays −3.141009 (1e−6 rounding). |
| A11-C05 | p. 7, Table 2 | "Adenylate kinase: 12/12 blind open–closed recoveries; hinge motion distinguished from refolding" | Six PDBs (12 chains); withheld operator | PDB public; operator withheld | partial | Six PDBs each contain chains A/B = 12 chains; §16 lists only six PDB IDs; 2 open chains + 10 closed chains (A11-10). |
| A11-C06 | p. 7, Table 2 | "GB1 quantum result: held-out R2 = 0.8835, versus 0.6143 for the classical pairwise comparator" | GB1 fit on 80/20 split | Public data; fitting details withheld | partial | Pairwise roughly reproduced (0.614255 vs 0.614285); order≤3 not reproduced by standard OLS (0.8658 vs 0.883546) or ridge (best ~0.876); split/model unspecified (A11-05). |
| A11-C07a | p. 7, Table 2; p. 53 | "KaiB: coordinate-gap midpoint v2* = 0.1689" | Pathway operator, Table 21 | Operator only | unverified | Internal arithmetic consistent with reported gap 0.4413 and midpoint 0.1689; 0 conformers in gap is tautological because gap defined between sampled groups. |
| A11-C07b | p. 7, Table 2; p. 53; p. 63 | "AdK: correlation with domain closure r = 0.984" | Table 22 values; six structures | Public coordinates | supported | Recomputed r = 0.98372 from Table 22 distances/coords; closed-only r = −0.552 (A11-11). |
| A11-C07c | p. 7, Table 2; p. 44 | "GB1: FWAA, the measured landscape optimum at 8.762× wild-type activity" | Wu et al. GB1 dataset | Public dataset | supported | FWAA measured 8.76196565571; VDGV = 1.0; FWAA is maximum of 149,361 measured variants (top next FYAA 8.04515). |
| A11-C08 | p. 8 | "complete four-site GB1 space of 160,000 dimensions, everything expressible at orders zero through two occupies 2,243; remaining 157,757 belong to orders three and four" | Analytical count | Combinatorial | supported | 1 + 4·19 + 6·19² = 2,243; 4·19³ + 19⁴ = 27,436 + 130,321 = 157,757; sum 160,000. |
| A11-C09 | p. 8, p. 12, p. 48 Table 13 | "GB1 experiment measures this advantage against an explicitly fitted pairwise comparator… reported GB1 R2 values identify their comparator precisely"; "not an AlphaFold run" | Disclosure | Textual | supported | Correct qualification; conflicts with title/Table 1 framing (A11-02). |
| A11-C10 | p. 11 | KaiB "share 94.9% sequence identity, with a backbone separation of 9.21 Å and 70% of its contact map rewritten"; "6 ground-state chains and 20 NMR models" | PDB 2QKE/5JYT; Tseng 2017; contact map | Public coordinates | partial | 94.9% = 93/98 exact over 98 aligned residues, but from five engineered mutations in 5JYT; 9.21 Å exact only for 2QKE chain A vs 5JYT model 1 over 98 Cα; 70% ≈ 69.9–71.5%; 26 counts verified. |
| A11-C11 | p. 11 | AdK "7.1 Å excursion but only 21% contact turnover"; rigid-body domain motion | 6 PDBs; contact turnover | Public coordinates | supported | 4AKE–1AKE Cα RMSD 7.131 Å over 214 residues; contact turnover 20.8% using Cα 7–7.5 Å, abs(i−j)≥3, Jaccard (21.6% at 6.5 Å cutoff); 4AKE open 36.66 Å vs closed 20.91–21.45 Å. |
| A11-C12 | p. 11 | GB1: "204 = 160,000 possible variants, with 149,361 measured"; "10,639 unmeasured entries (6.65%)" | FLIP data | Public dataset | supported | 160,000 total, 149,361 rows, 10,639 missing; coverage 93.3506%, missing 6.6494%. |
| A11-C13 | p. 11–12; p. 59 | "mean-filled entry carries zero deviation and so contributes no interaction variance at any order, so the higher-order share … is a lower bound … not an inflation"; "can only lower … never inflate it; reported share is a floor" | Mean completion of 10,639 cells | Public data + derivation | contradicted | Missing cells contribute 0.010883 total variance to order≥3 (2.83% of the 0.385089 share); artificial masking and mean-filling increases order≥3 share from 0.3851 to 0.4263 (6.65% extra hidden) / 0.4456 (10%) / 0.5084 (20%). Not a floor (A11-03). |
| A11-C14 | p. 12; p. 59 | "models fitted to measured variants are evaluated under an 80/20 train/test split, every model scored on the identical split" | No split file/seed provided | Public data; protocol incomplete | partial | Near-seed-0 additive/pairwise values match, but order≤3 and learning-curve values not reproduced without disclosed fitting/regularization; split indices absent (A11-05). |
| A11-C15 | p. 12; p. 39–43 | Five-protein family and seven complete empirical landscapes support generalization | Figure 31; Figure 33 | Public PDBs partly; landscape data absent | partial | Ubiquitin/RfaH inputs single-state; seven-landscape raw data absent and five landscapes uncited (A11-12, A11-13, A11-14). |
| A11-C16 | p. 37, §8 | "KaiB … interconverts between two distinct folds with 94.9% sequence identity between the solved states (Tseng et al., 2017)"; "26 experimentally determined conformers—6 ground-state chains and 20 NMR models" | Tseng 2017; PDBs | Public coordinates | partial | 93/98 vs 5JYT; 5JYT has five engineered mutations (Y8A, N29A, G89A, D91R, Y94A) + FLAG tag; 2QKE is WT; not "one sequence" (A11-07). |
| A11-C17 | p. 37, §8; p. 38 Fig. 29 | "near-zero doublet… second eigenvector partitions ensemble into 6 and 20… correct for all 26 (100% purity)"; "separation 9.01 Å against crystallographic 9.21 Å" | Compiled operator; Table 15/16 | Operator withheld | partial | Counts and clean v2 separation verified internally; 9.21 exact for 98-Cα chain A/model 1, 8.72 over the 94-common subset; 9.01 not reproduced by standard RMSD definitions (A11-08). |
| A11-C18 | p. 37; p. 60 Table 15; p. 62 Table 21 | "abs(c0)² ≈ 0.5 (0.5003 blind record; 0.5022 pathway)"; controls | Withheld operator | Operator only | unverified | Table 20 later gives 0.501, matching neither 0.5003 nor 0.5022; minor provenance inconsistency. |
| A11-C19 | p. 38 Fig. 28 | "2QKE and 5JYT · 98 aligned Cα residues"; "one sequence, 94.9% identical between the states"; "whole-chain RMSD 9.21 Å" | PDB coordinates | Public coordinates | partial | 98 aligned chain A: residues 1–98; RMSD 9.2105 Å; "one sequence" false for 2QKE vs mutant 5JYT; 5JYT length 106 and 2QKE chains 98–108 (A11-07, A11-08). |
| A11-C20 | p. 38, §9; p. 60 | single-fold reference +10.850055; E error 7.1×10−15; abs(cref)² ≃ 4.07×10−7 | Withheld operator/oracle | Operator only | unverified | Internal value consistent; oracle not public. |
| A11-C21 | p. 39, §10 | AdK "recovers open–closed axis 12/12 … one basin carrying a soft mode, abs(c0)² = 1.000—a hinge" | Withheld operator; 12 chains | Operator withheld; PDB public | partial | 12 chains are 2 copies × 6 PDBs; 2 open + 10 closed; two G-loop mutants (1E4V G10V, 1E4Y P9L) included; recovery unverified. |
| A11-C22 | p. 39; p. 40 Fig. 31 | "order parameter is monotone across five proteins: 6% < 18% < 21% < 70% < 73%"; rigid <15%, hinge 15–50%, refold >50% | Contact turnover; Table 20 | Public coordinates for 3 pairs; single-state definitions absent | partial | Numeric order and thresholds internally consistent; 21/70/73% reproducible with a standard Cα contact map; 6%/18% for single-PDB ensembles not defined or exactly reproduced (A11-12). |
| A11-C23 | p. 41, §11 | Raw order 1–4 fractions 0.185603, 0.429308, 0.308366, 0.076723; orders 3+4 = 0.385089; ceiling 0.614911 ≃ 0.615 | Full 20⁴ mean-completed grid | Public data; exact calculation | supported | Fractions reproduced to all displayed digits; total variance 0.1459380; missing mean 0.0805097; missing 10,639 blank cells. |
| A11-C24 | p. 41–42, Table 9 | Held-out R2: additive 0.1994, pairwise 0.6143, order≤3 0.8835; gain 0.2692; ~70% residual reduction | 80/20 split | Public data; method incomplete | partial | Additive 0.199377/pairwise 0.614255 reproduced on default_rng(0); order≤3 OLS 0.8658 (range 0.866–0.878 across 8 seeds) vs 0.8835; gain arithmetic 0.8835−0.6143=0.2692 correct. |
| A11-C25 | p. 42; p. 61 Table 17 | "maximally additive Box–Cox scale (λ* = −0.5)"; orders 3+4 carry 0.260687 of total variance and 0.494138 of non-additive variance | Box–Cox-transformed grid | Public data, but 29,477 zeros make y^−0.5 undefined | unsupported | Table 17 internal sum/ratio consistent; zero handling unstated; standard λ=−0.5 conventions give different fractions; positive-only additive fraction peaks near λ≈−0.1, not −0.5 (A11-04). |
| A11-C26 | p. 42–43, Fig. 33 | Seven landscapes: range 34–86%, median 66%, mean 63%; values 72.0, 53.1, 65.8, 59.4, 85.9, 68.4, 33.9% | Figure only; no data/citations for five landscapes | Not available in scratch/source | unverified | Figure arithmetic correct (range 33.9–85.9; median 65.8; mean 62.64); data and references for yeast/Krug landscapes absent (A11-14). |
| A11-C27 | p. 44, §13; p. 32 Table 8 | "Solving the inverse problem over the committed order-≤3 GB1 landscape returns FWAA"; "higher-order object locates the experimentally measured maximum" | Order≤3 landscape; measured FWAA | Public data + withheld operator | contradicted | Full-grid order≤3 projection gives FWAA 5.711, rank 8, top WWLG 6.419; FWAA has order4 component 3.051; OLS rank 4–8; pairwise projection rank 143 (A11-01). |
| A11-C28 | p. 44, Fig. 34; p. 48 Table 13 | "FWAA, measured at 8.762× wild-type activity"; "F39 · W40 · A41 · A54"; "experimentally measured optimum returned by inverse design" | Wu et al. dataset | Public dataset | partial | FWAA sequence/metadata verified (positions 39, 40, 41, 54; V39F, D40W, G41A, V54A); fitness ratio 8.762 exact; "returned by order≤3" contradicted (A11-01). |
| A11-C29 | p. 47, Table 12 | Workload counts: KaiB 26, KaiB+KaiC 29, AdK 12, lymphotactin 41, controls 6/20; QWC/T/QPU/cost totals | Scaling from 21-lane anchor | Counts partly derivable; 29 unexplained | partial | 26, 12, 41 (=1 + 40), 6, 20 verified; KaiB+KaiC N=29 has no stated PDB inputs; lane/T/QPU/cost arithmetic is internally consistent (totals 490, 34,440, 1,587–1,960, $2,539–3,136). |
| A11-C30 | p. 48, Table 13 | Six biological outcome rows: GB1 R2, KaiB folds/separation, KaiB energy, AdK recovery, five-protein monotonicity, GB1 inverse FWAA | Mixed | Mixed | partial | Rows inherit the issues above; GB1 inverse row claims FWAA returned, 8.762× (fitness true, order≤3 return false); "not an AlphaFold run" disclosure correct. |
| A11-C31 | p. 49, §16 | Inputs: KaiB 2QKE/5JYT; AdK 4AKE, 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK; severity adds 1D3Z, 2LCL, 1J9O, 2JP1; labels withheld; GB1 mean completion; 80/20 split | Evaluation protocol | Textual; incomplete chain/split/construct specs | partial | Does not say 12 AdK conformers = 2 chains × 6 PDBs, nor 5JYT is engineered, nor 2QKE chain ranges; no split seed/indices; no GB1 fitting/regularization. |
| A11-C32 | p. 53; p. 62 Table 21 | KaiB pathway: means −0.0579 / +0.3943; unoccupied interval width 0.4413; midpoint 0.1689; centroid separation 0.4522 | Pathway operator | Operator withheld | unverified | Arithmetic: difference of means 0.4522; midpoint of width-0.4413 gap 0.1689; "0 deposited conformers in gap" is by construction; gap endpoints not independently public. |
| A11-C33 | p. 53; p. 63 Table 22 | AdK six-structure coordinate correlates with LID–NMP centroid separation at r = 0.984; distances 36.66 to ~21 Å | Six PDBs; chain A | Public coordinates | supported | Distances reproduced exactly to 0.01 Å with Cα centroids of NMP 30–67 and LID 122–159; r = 0.98372; open–closed contrast drives r; closed-only r = −0.552 (A11-11). |
| A11-C34 | p. 59, FAQ | "6.65% of unmeasured cells … carry zero interaction variance, so they can only lower the measured higher-order share, never inflate it; reported share is a floor" | Mean completion | Public data + derivation | contradicted | Same as A11-C13/A11-03; missing cells contribute positive order≥3 component variance; masking raises share. |
| A11-C35 | p. 60, Table 15 caption | "KaiB: 94 residues; adenylate kinase: 214 residues, apo–holo Cα RMSD 7.13 Å, open–closed axis recovered 12/12" | PDB counts/coordinates; operator | Public coordinates + withheld operator | partial | AdK 214 and 7.131 Å verified; 2QKE A–F observed lengths 98/108/98/107/104/100; common all-26 subset = 5–98 = 94; Fig. 28 reports 98 aligned; 12/12 operator unverified (A11-08, A11-10). |
| A11-C36 | p. 60, Table 16 | 26 assignments: v2 +0.3843…+0.4050 for 2QKE chains; −0.0490…−0.0557 for 5JYT; 26/26 | Withheld operator; Table 16 | Operator withheld; labels public | partial | Table 16 internally consistent with 6/20 labels and clean separation; operator provenance/withheld labels cannot be checked; sequence shortcut exists if residue types provided (A11-07). |
| A11-C37 | p. 60, Appendix C | GB1 "149,361 measured variants out of 160,000 (93.35% coverage)"; mean completion for remaining 10,639; raw fractions/ceiling | GB1 dataset | Public dataset | supported | Counts and raw fractions exactly verified; mean completion uses overall mean 0.0805097; raw decomposition exact for completed grid. |
| A11-C38 | p. 61, Table 17 | Box–Cox λ* = −0.5 order fractions: 0.472441, 0.266872, 0.116495, 0.144191; ≥3 0.260687 total / 0.494138 non-additive | Box–Cox-transformed grid | Public data; zero handling absent | unsupported | Internal sum 0.999999 and ratio 0.494138 = 0.260687/(1−0.472441) correct; not reproducible under standard zero treatments (A11-04). |
| A11-C39 | p. 61, Table 18 | Held-out R2: additive 0.199375, pairwise 0.614285, order≤3 0.883546, gain 0.269261 | 80/20 split | Public data; fitting incomplete | partial | Gain arithmetic exact; additive/pairwise near-reproduced; order≤3 not reproduced (A11-05). |
| A11-C40 | p. 61, Table 19 | Learning curve: n_train 1,493/2,987/7,468/14,936/37,340/74,680/119,489; 10% order≤3 R2 0.666193 exceeds pairwise 80% 0.607403 | Learning-curve experiment | Public data; model regularization absent | partial | Counts are floor except 0.80 reported 119,489 vs floor 119,488; order≤3 class has 29,679 params > 14,936 train at 10%; unregularized min-norm OLS test R2 = −1.105, not 0.666; ridge max tested ~0.521 (10%) / ~0.876 (80%) (A11-05). |
| A11-C41 | p. 62, Table 20 | Contact turnover 6/18/21/70/73%; abs(c0)² 1.000/1.000/1.000/0.501/1.000; regimes rigid/hinge/hinge/refold/refold; "two-basin signature fires only for KaiB" | PDB structures; Table 20 | Public PDBs for pairs; operator withheld | partial | 21/70/73% reproducible; 6/18% not defined for single-state ensembles; RfaH 2LCL one fold; lymphotactin 1J9O/2JP1 common 60/93 residues and abs(c0)²=1.000 despite two folds; KaiB 0.501 vs 0.5003/0.5022 (A11-12, A11-13). |
| A11-C42 | p. 62, Table 21 | Pathway spectra/effects: 0.000000, 0.006879, 0.794736, 0.819399; near-zero modes 2; means/sds; gap/midpoint; abs(c0)² values | Withheld operator | Operator only | unverified | Internally consistent arithmetic; not independently reproducible. |
| A11-C43 | p. 63, Table 22 | Table 22 six-structure AdK coordinates and LID–NMP distances; r = 0.984 | Six PDBs; chain A | Public coordinates | supported | Distances exact with NMP 30–67/LID 122–159; r = 0.98372; reaction coordinates are withheld operator outputs; high r is outlier-driven (A11-11). |
| A11-C44 | p. 44; p. 59 | "No experimental activity is assigned to an unmeasured sequence" | Wu dataset | Public dataset | supported | FWAA is measured; no synthetic activity reported; but its measured fitness is included in full-grid decomposition/training (A11-06). |
| A11-C45 | p. 57 | FWAA design "is a testable scientific consequence whose measurement becomes evidence for the next cycle" | Retrospective measured optimum | Public dataset | overclaim | FWAA already measured at 8.762×; no prospective unmeasured design or held-out design measurement; designing then measuring FWAA is not a new prospective test. |

---

## 3. Candidate validated findings

### A11-01 — Inverse design over the order-≤3 GB1 landscape does not return FWAA; FWAA is a 4-body outlier

- **Location:** p. 44 §13; p. 32 Table 8; p. 44 Fig. 34; p. 48 Table 13; p. 7 Table 2; p. 56 Fig. 41.
- **Exact claim:** "Solving the inverse problem over the committed order-≤ 3 GB1 landscape returns FWAA, whose measured binding fitness is 8.762× that of wild-type VDGV in the Wu et al. dataset." Table 8 defines the inverse solution as "extremum over the committed order-≤ 3 landscape."
- **Problem:** Under the paper's own exact ANOVA decomposition, FWAA is dominated by a fourth-order interaction; both the order-≤3 orthogonal projection of the mean-completed full grid and standard order-≤3 regression fits rank other variants higher. The inverse-design claim therefore contradicts the stated order-≤3 object. If the actual object included all orders (raw measured landscape), then selecting FWAA is tautological rather than an inverse-design demonstration.
- **Concrete evidence [DERIVED]:**
  - Verified raw decomposition on the completed 20⁴ grid: FWAA components (mean 0.08051) = order1 +0.561, order2 +1.966, order3 +3.103, **order4 +3.051**, total 8.762.
  - Order-≤3 projection of the completed grid: FWAA value **5.711**, **rank 8**; top predicted variants: **WWLG 6.419** (measured 6.878), LWCA 6.241, LWLG 6.034, WWCA 6.019, LNCA 6.003, WWFG 5.837, FWLG 5.727, FWAA 5.711.
  - Removing FWAA from the measured grid before mean completion drops FWAA's order-≤3 projection to **rank 172**.
  - OLS on an 80/20 split (default_rng(0), which reproduces reported additive and pairwise R² to ~1e−5): order-≤3 prediction for FWAA 6.165, **rank 4**; top WWLG 6.554. Full-data OLS: FWAA **rank 8**. Ridge λ = 0.001/0.01/0.1/1.0: FWAA ranks 4/8/101/684.
  - Pairwise comparator: FWAA **rank 110** (OLS) and **rank 143** (full-grid pairwise projection), confirming the paper's statement that the pairwise fit does not identify FWAA—but order-≤3 does not either.
- **Suggested severity:** **Major** (invalidates one of the six headline biological determinations and the claimed order-≤3 inverse design; does not by itself invalidate the ≥3-body variance result).
- **Confidence:** High for the contradiction under the stated order-≤3 definition/projection; moderate for inferred model implementations because the exact Seed IQ operator/fitting is withheld.
- **Counterargument/uncertainty:** If the authors' "committed order-≤3 landscape" is a different fitted quantum/regularized object not equal to the uniform-measure projection or OLS, its argmax could conceivably be FWAA. The paper discloses none of that object. Any such object still cannot contain FWAA's pure 4-way component exactly, and all public order-≤3 fits tested rank WWLG/LWCA/WWCA above FWAA. The authors should specify the exact committed object and show FWAA is its argmax.

### A11-02 — "Surpassing AlphaFold" / Table 1 attributes a fitted GB1 pairwise R² to AlphaFold 2/3; no empirical AlphaFold comparison was run

- **Location:** p. 1–2 title/abstract; p. 5 Table 1; p. 7 Table 2; p. 8; p. 12; p. 48 Table 13.
- **Exact claim:** Title/abstract "Surpassing AlphaFold, AlphaEvolve, and Dream-RSI"; Table 1 under "AlphaFold 2/3 … Its published best": "one predicted structure; pairwise class, held-out R2 ≈ 0.61"; Table 2 header "Molecular biology — against AlphaFold 2 and AlphaFold 3."
- **Problem:** No AlphaFold 2/3 prediction was run on KaiB, AdK, or GB1; the 0.61 is the authors' own fitted additive+pairwise statistical comparator on GB1. AlphaFold 2/3 is a structure predictor, not an additive-plus-pairwise fitness model; the paper itself states AlphaFold 3 is nonlinear and the GB1 score is "not an AlphaFold inference score" (p. 12) and "not an AlphaFold run" (Table 13, p. 48). The title/Table 1 therefore overclaim an empirical comparison and misattribute a published best that does not exist.
- **Concrete evidence [OBSERVED]:** p. 8: "AlphaFold 3 uses pair representations within a nonlinear architecture; that fact alone does not make its complete prediction function an additive-plus-pairwise model. Accordingly, the reported GB1 R2 values identify their comparator precisely." p. 12: "GB1 supplies a numerical comparison against the stated additive-plus-pairwise predictor; its score is not an AlphaFold inference score." Table 13: "not an AlphaFold run." No AlphaFold output/input records are present in the paper or scratch.
- **Suggested severity:** **Major** (headline/title overstatement and Table 1 misattribution; the paper's own qualifications partially mitigate). Potentially Critical if "Surpassing AlphaFold" is read as a literal empirical benchmark claim.
- **Confidence:** High.
- **Counterargument:** The paper elsewhere frames AlphaFold comparison as a capability/answer-type comparison, citing published fold-switch limitations [25], not a head-to-head benchmark. The claim is defensible only with that framing; title and Table 1 do not carry the qualification.

### A11-03 — Mean-filled cells do not carry zero interaction variance; the "floor" claim is false

- **Location:** p. 11–12; p. 59 FAQ; contrasted with p. 41 ("completion convention is part of the reported result").
- **Exact claim:** "a mean-filled entry carries zero deviation and so contributes no interaction variance at any order, so the higher-order share it yields is a lower bound on the true landscape's, not an inflation of it" (p. 12); "they can only lower the measured higher-order share, never inflate it; the reported share is a floor" (p. 59).
- **Problem:** Mean fill sets the total deviation at a missing cell to zero, but individual ANOVA components at that cell are not zero; positive squared components at missing cells contribute to the variance numerator. Mean completion is not a guaranteed lower bound on the higher-order share.
- **Concrete evidence [DERIVED]:**
  - Verified raw full-grid fractions exactly (0.185603, 0.429308, 0.308366, 0.076723; order≥3 = 0.385089).
  - Missing cells (10,639 filled with overall mean) contribute **0.010883 of total variance** to orders ≥3, i.e. **2.83% of the 0.385089 order≥3 share**. The sum of all order components at those cells is zero, but the sum of their squares is not.
  - Masking experiment on the same grid: hiding an additional random 6.65% of measured cells and mean-filling raises the order≥3 share from **0.3851 to 0.4263**; hiding 10% raises it to **0.4456**; hiding 20% raises it to **0.5084** (3 repeats).
- **Suggested severity:** **Medium** (contradicts the stated floor justification and FAQ; the raw completed-grid number 0.385 itself is correct).
- **Confidence:** High for the mathematical claim and masking test; unknown sign of the true missing values' effect (not claimed).
- **Counterargument:** The authors acknowledge at p. 41 that the completion convention is part of the reported result; they could drop the stronger "floor/never inflate" claim. The actual missing 10,639 values might happen to lower the share, but the stated mathematical reason is wrong.

### A11-04 — Box–Cox λ = −0.5 is undefined on 29,477 zero fitness values; Table 17 is not reproducible; "maximally additive" is unsupported

- **Location:** p. 42; p. 60–61 Appendix C/Table 17.
- **Exact claim:** "The maximally additive Box–Cox analysis in Appendix C … At λ* = −0.5, orders three and four carry 0.260687 of total variance, or 0.494138 of non-additive interaction variance"; Table 17 fractions 0.472441, 0.266872, 0.116495, 0.144191.
- **Problem:** The GB1 fitness column contains **29,477 exact zeros** (19.74% of 149,361 measured variants; 18.42% of the 160,000 grid). Box–Cox `y^(−0.5)` (and `(y^λ − 1)/λ`) is undefined at y = 0. No shift, floor, omission, or zero-handling rule is stated. Under standard conventions tested, Table 17 is not reproduced, and λ = −0.5 is not the additive-variance maximizer.
- **Concrete evidence [DERIVED]:**
  - Zero count: 29,477 of 149,361 measured; min 0.0; max 8.76196565571.
  - Full-grid fractions at λ = −0.5 under common treatments (order1–4):
    - positive-only (zeros + missing treated invalid, mean-fill transformed positives): `[0.378361, 0.220833, 0.128784, 0.272022]`
    - shifted `(y+1)^−0.5` (all measured): `[0.272602, 0.448588, 0.230717, 0.048094]`
    - zeros floored at 1e−3 then `y^−0.5`: `[0.400212, 0.135472, 0.120205, 0.344112]`
    - target Table 17: `[0.472441, 0.266872, 0.116495, 0.144191]`
    - no tested standard convention matches; closest arbitrary shift δ = 0.01 still gives `[0.4910, 0.2756, 0.1084, 0.1250]`.
  - Positive-only additive fraction peaks near λ ≈ −0.10 (**0.4434**), not −0.5 (0.3784); other shift/floor variants likewise do not maximize at −0.5.
  - Table 17 internal arithmetic: shares sum to 0.999999; 0.260687/(1−0.472441) = 0.494138 exactly.
- **Suggested severity:** **Medium** (secondary robustness analysis; missing zero-handling makes reported numbers unreproducible and the "maximally additive" label unsupported).
- **Confidence:** High for undefined transform/non-reproducibility; medium for inferring what concealment convention they used.
- **Counterargument:** An undisclosed shift/floor (or a Yeo–Johnson-like implementation) could produce other numbers; the paper must state it. The exact Table 17 values might be reproducible with a hidden transform, but as published they are not independently checkable.

### A11-05 — Order-≤3 held-out R² and learning-curve results are not reproducible from the stated model class; fitting/regularization is undisclosed

- **Location:** p. 41–42 Table 9; p. 61 Tables 18–19; p. 33 §5.4 ("held-out GB1 prediction stage remains a fitted-model evaluation, with its own training and scoring protocol").
- **Exact claim:** Order-≤3 model reaches held-out R² 0.8835 (Table 9/18); learning curve at 10% training (14,936 variants) reaches R² 0.666193, exceeding pairwise 80% (0.607403).
- **Problem:** The paper specifies the order-≤3 dimension (29,679) and 80/20/learning-curve train counts, but does not specify the estimator, regularization, feature selection, or split indices. Standard OLS of the stated class does not reproduce the scores, and at 10% the class is overparameterized (29,679 parameters > 14,936 rows).
- **Concrete evidence [DERIVED]:**
  - On default_rng(0) 80/20 split (near-matching reported additive 0.199377 vs 0.199375 and pairwise 0.614255 vs 0.614285): order≤3 OLS test R² = **0.865752** vs reported **0.883546** (gap 0.0178). Across default_rng seeds 1–7, OLS values were 0.8665–0.8777 (seed 1 = 0.8774, seed 7 = 0.8777); split variability is real but does not reach 0.8835 in tested seeds.
  - Full-data OLS order≤3 (all 149,361) training R² = 0.9290; full-grid order-≤3 projection evaluated on all measured variants gives R² = 0.9275 (in-sample).
  - At 10% (14,936 train), exact minimum-norm OLS order-≤3 test R² = **−1.1047**, not 0.666193; ridge scans at 10% reached at most ~0.521 (λ=1); at 80% ridge best tested ~0.876 (λ=0.01), still below 0.8835. These scans are not exhaustive, but demonstrate that undisclosed regularization/model structure is essential.
  - Table 19 n_train 0.80 reported 119,489 vs floor 119,488 (all other fractions are floor); 0.80 learning-curve order≤3 R² 0.877903 differs from headline 0.883546, acknowledged as a separate run.
  - No train/test index file, seed, estimator, or regularization parameter appears in the paper or repository scratch.
- **Suggested severity:** **Medium** (reproducibility gap for central held-out and learning-curve evidence; the representation-boundary theorem itself is separately verified on the completed grid).
- **Confidence:** High that the published protocol is incomplete and plain OLS does not reproduce; medium on whether a legitimate undisclosed regularized model could produce the exact numbers.
- **Counterargument:** The model may be a proprietary quantum/regularized fit; proprietary methods are withheld under Issue 001, so this is a reproducibility gap rather than proof of a false number. The paper should at least disclose the estimator class, split seed/indices, and regularization, because the additive/pairwise comparators are largely reproducible as OLS.

### A11-06 — FWAA inverse-design evaluation is not independent/held-out; FWAA is in the measured data and likely in training

- **Location:** p. 44 §13; p. 57; p. 59 FAQ; p. 49 §16.
- **Exact claim:** "The result is a retrospective design test over measured variants: the higher-order object locates the experimentally measured maximum, and the observed activity supplies its independent score"; p. 57 calls the design "a testable scientific consequence whose measurement becomes evidence for the next cycle."
- **Problem:** FWAA's own measured activity (8.76196565571) is part of the 149,361 measured variants used in the full-grid mean-completed decomposition and in the order-≤3 landscape; no split indices or held-out designation for FWAA is given. Under the default_rng(0) 80/20 split (the split that closely matches reported additive/pairwise R²), FWAA index 57022 is in the training set. Thus the observed activity is not an independent score of an inverse-design prediction; the design test is retrospective on data that include the answer. The p. 57 "next cycle" framing conflicts with the retrospective acknowledgement.
- **Concrete evidence [OBSERVED]/[DERIVED]:** FWAA row exists with fitness 8.76196565571; mean fill/decomposition includes all 149,361 measured; `default_rng(0)` train contains index 57022 (FWAA); no split artifact provided.
- **Suggested severity:** **Medium** (evaluation overstatement/leakage; combined with A11-01, the inverse design claim is not an independent design test).
- **Confidence:** High for data inclusion and non-independence from full-grid decomposition; conditional on split for training membership (standard seed places it in train).
- **Counterargument:** Authors explicitly call it "retrospective design test over measured variants" and state "No experimental activity is assigned to an unmeasured sequence" (verified true). If they intended a retrospective fit over all measured variants, "independent score" should be softened; if they intended FWAA held out, they must disclose the split and confirm FWAA was not used.

### A11-07 — KaiB "one sequence" claim vs engineered 5JYT mutant; 94.9% identity is produced by five mutations

- **Location:** p. 11; p. 37 §8; p. 38 Fig. 28; p. 60 Appendix B.
- **Exact claim:** "one sequence, 94.9% identical between the states, occupying two different folds"; "KaiB … two distinct folds with 94.9% sequence identity between the solved states."
- **Problem:** 2QKE is wild-type crystal KaiB; 5JYT is "foldswitch-stabilized" engineered mutant with five substitutions and a C-terminal FLAG tag. The 94.9% identity over residues 1–98 is exactly 93/98; the five differences are Y8A, N29A, G89A, D91R, Y94A. The 26-conformer benchmark therefore mixes two constructs/sequences and two experimental methods (X-ray chains vs NMR models), not one sequence. If residue identities/construct lengths are part of the supplied conformers, the fold label is also recoverable from sequence/construct alone (five mutations + tag; 106 vs 98–108 residues), compromising the "blind fold label" interpretation.
- **Concrete evidence [OBSERVED]/[DERIVED]:** 2QKE SEQRES/ATOM chain A 1–98 WT; 5JYT header `ENGINEERED: YES`, `MUTATION: YES`, title "foldswitch-stablized [sic] KaiB", five `SEQADV` engineered mutations at 8/29/89/91/94, expression tag 100–106; local alignment gives 93/98 = 94.898%; over 94 common residues (5–98) 89/94 = 94.68%; full 106-position comparison 96/106 = 90.57%.
- **Suggested severity:** **Medium** (overstates input premise and independence; does not refute the documented wild-type KaiB fold switch).
- **Confidence:** High.
- **Counterargument:** The paper openly reports 94.9% identity and cites Tseng et al. 2017; wild-type KaiB is known to switch between folds, and 5JYT's mutations stabilize the switched state. If the operator receives only Cα coordinates without residue identities, the sequence shortcut is unavailable. Still, Fig. 28's "one sequence" wording is inaccurate and the mixed WT/mutant ensemble should be disclosed.

### A11-08 — KaiB residue count/alignment inconsistency (94 vs 98) and non-reproducible 9.01 Å / 9.21 Å baseline comparison

- **Location:** p. 37–38 (Fig. 28); p. 60 Table 15 caption/Appendix A.
- **Exact claim:** Fig. 28: "PDB 2QKE and 5JYT · 98 aligned Cα residues"; "whole-chain RMSD … 9.21 Å"; "blind computation recovers as 9.01 Å"; Appendix A: "KaiB: 94 residues."
- **Problem:** The paper reports two different KaiB alignment lengths without reconciling them. 2QKE chains have heterogeneous observed ranges; 98 is the chain A (1–98) vs 5JYT (1–98) alignment, whereas 94 is the intersection across all 26 conformers (residues 5–98, because 2QKE C/E start at 5 and A ends at 98). The 9.21 Å reference corresponds to the 98-residue chain A/model-1 comparison; the 94-residue subset gives 8.72 Å for the same pair. Thus the 9.01 vs 9.21 comparison mixes alignment sets, and 9.01 cannot be reproduced by standard RMSD definitions on the deposited coordinates.
- **Concrete evidence [DERIVED]:**
  - 2QKE observed ranges: A 1–98, B 1–108, C 5–102, D 2–108, E 5–108, F 2–101; common all-26 intersection = residues 5–98 (94).
  - Kabsch Cα RMSD, 2QKE A vs 5JYT model 1: 98 residues (1–98) = **9.2105 Å**; 94 residues (5–98) = **8.7211 Å**.
  - 2QKE A vs 20 5JYT models over 98 residues: mean 9.1745 Å, range 8.9936–9.3233; all 6×20 chain-model pairs over common extents: mean 9.106 Å; cross-group pairwise mean 8.913 Å (range 8.647–9.256) on 94 common; basin-mean structures 8.849 Å.
  - 9.01 Å is not any standard pair/ensemble RMSD; no documented operator coordinates permit verification.
- **Suggested severity:** **Medium** (unreconciled alignment baseline; affects the only numerical validation of computed basin separation).
- **Confidence:** High for computed structural values; `[UNVERIFIED]` for the withheld operator's 9.01.
- **Counterargument:** 9.01 may be a coordinate-space separation from the normalized operator, not a Cα RMSD; the paper should state the metric and the corresponding alignment subset. 94 vs 98 may both be correct for different comparisons but must be explained.

### A11-09 — 2QKE "6 ground-state chains" are heterogeneous crystallographic copies, not six independent conformers

- **Location:** p. 11; p. 37; p. 60 Table 15; p. 62 Table 20.
- **Exact claim:** "6 ground-state chains"; "26 experimentally determined conformers"; ground-fold control n = 6.
- **Problem:** The six chains A–F are in one 2QKE crystal asymmetric unit, with different modeled terminal extents and conformations; they are not six independent experimental determinations. The all-26 alignment drops heterogeneous termini (94 common residues).
- **Concrete evidence [OBSERVED]/[DERIVED]:** Observed lengths 98/108/98/107/104/100; REMARK 465 missing terminal residues differ; pairwise Cα RMSD over 94 common residues 0.56–2.60 Å (over per-pair common extents up to 7.84 Å for B–E); identical sequence over overlaps. All six are labeled ground fold.
- **Suggested severity:** **Minor** (provenance/independence; the one-state control itself remains plausible).
- **Confidence:** High.
- **Counterargument:** They are still six experimentally determined chain conformers and are distinguished from the 20 NMR models; the paper does not call them independent experiments. The 94-residue alignment likely comes from this heterogeneity.

### A11-10 — AdK 12-conformer provenance is unstated; "12/12" counts two crystallographic copies per PDB

- **Location:** p. 39 §10; p. 47 Table 12; p. 49 §16; p. 60 Table 15; p. 62–63 Table 22.
- **Exact claim:** "12/12 blind open–closed recoveries"; "Adenylate kinase, 12 conformers"; §16 lists only six PDB IDs (4AKE, 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK).
- **Problem:** Each of the six PDB files contains two chains (A and B), giving 12 chains total; the protocol never states that the 12 conformers are these two chains per structure. Table 22 uses only chain A. Two chains of 4AKE are open (A/B distances 36.66/36.46 Å); all ten chains of the other five structures are closed (20.91–21.70 Å for tested pairs), so the 12 comprise 2 open + 10 closed chains. PDB chain A/B copies differ by only 0.053–0.607 Å RMSD; only six independent structures exist, and 1E4V/1E4Y are G-loop point mutants (G10V/P9L) not wild type.
- **Concrete evidence [OBSERVED]/[DERIVED]:** Chain counts and per-chain distances; chain A/B RMSDs; Table 22 chain A only; six PDB files all 214 residues; no chain IDs in §16.
- **Suggested severity:** **Medium** (provenance/reproducibility gap; "12/12" inflates independent n by counting duplicate chains).
- **Confidence:** High for PDB facts and missing protocol; `[UNVERIFIED]` for operator recovery.
- **Counterargument:** The paper says "given unlabeled chains," so using both chains is technically consistent; counting 12 chains is accurate, and A/B copies are distinct coordinate conformers. It still must disclose chain selection and that 4AKE–1AKE etc. are two copies each; "12/12" is not 12 independent structures.

### A11-11 — AdK r = 0.984 is outlier-driven; closed-only correlation is negative

- **Location:** p. 7 Table 2; p. 53; p. 63 Table 22.
- **Exact claim:** "coordinate tracks the independent physical LID–NMP domain-closure distance at Pearson r = 0.984."
- **Problem:** The six-point correlation is almost entirely driven by the single open structure 4AKE (36.66 Å) versus five tightly clustered closed structures (20.91–21.45 Å; total range 0.54 Å). Among the five closed structures, the reaction coordinate and distance are negatively correlated, contrary to "tracks."
- **Concrete evidence [DERIVED]:** Table 22 values compute r = 0.98372; excluding 4AKE gives r = **−0.552** (Spearman −0.70). Distance ordering among closed: 2ECK 20.915, 1AKE 21.038, 1E4Y 21.057, 1E4V 21.155, 1ANK 21.448; reaction coordinates have a different order, with opposite trend.
- **Suggested severity:** **Minor** (statistical/measurement-validity caveat; main open–closed separation is real).
- **Confidence:** High for calculation; interpretive.
- **Counterargument:** The scientific point is open→closed domain closure; the six-point r correctly quantifies that contrast, and Table 22 displays all points. It should not be presented as evidence of fine quantitative tracking among closed states without noting outlier leverage.

### A11-12 — Severity-ladder contact-turnover definition is missing; 6% (ubiquitin) and 18% (RfaH) are not reproducible as "between states"

- **Location:** p. 11; p. 39; p. 40 Fig. 31; p. 62 Table 20/D.
- **Exact claim:** "One protein-agnostic order parameter—contact turnover between states"; Ubiquitin (1D3Z) 6%, RfaH (2LCL) 18%, AdK 21%, KaiB 70%, Lymphotactin 73%.
- **Problem:** No contact definition, cutoff, sequence-separation rule, or state-pair selection is stated. For 1D3Z and 2LCL there is only one PDB entry (an NMR ensemble of one fold), so "contact turnover between states" has no defined pair; values can only come from selecting extremes/models or another unstated rule. Table 20 does not specify models.
- **Concrete evidence [DERIVED]:**
  - A standard Cα contact map (7.0–7.5 Å, abs(i−j) ≥ 3, Jaccard) reproduces the three two-state pairs: AdK 4AKE A–1AKE A ≈ **20.8%** (reported 21%); KaiB 2QKE A vs 5JYT models ≈ **70–71.5%** (all 6×20 mean 69.6–69.9%; reported 70%); lymphotactin 1J9O vs 2JP1 ≈ **72.9%** (reported 73%).
  - 1D3Z (10 models, 76 aa): mean pairwise Jaccard 3.3% (cutoff 7.0/sep3; 2.7% at 7.5), range 0.72–6.29%; PC1-extreme pair 4.96% (7.0/sep3) or 5.88% (7.0/sep4). Reported 6% matches only a selected-extreme convention near upper tail.
  - 2LCL (20 models, 66 observed residues including GAM tag): mean 11.9% (7.0/sep3; 10.7% at 7.5), range 4.5–19.69%; PC1-extreme 15.0%. Reported 18% is near upper tail, not the mean; no pair specified.
- **Suggested severity:** **Medium** (definition/provenance gap; two of five ranked values cannot be independently reproduced; the "order parameter" is not fully defined as published).
- **Confidence:** High for missing definition and ranges; medium for guessing their selection rule.
- **Counterargument:** The authors may use a specific model pair or extreme along the operator coordinate; that would be a legitimate choice if disclosed. The two-state values and broad ordering are reproducible with a standard map.

### A11-13 — Table 20 classification/generalization gaps: RfaH single fold labeled "hinge"; lymphotactin abs(c0)² = 1.000 despite two folds; KaiB rounding

- **Location:** p. 60 Table 15; p. 62 Table 20; p. 47 Table 12; p. 39.
- **Exact claim:** Table 20: RfaH (2LCL) 18%, abs(c0)² 1.000, regime "hinge"; lymphotactin (1J9O/2JP1) 73%, abs(c0)² 1.000, regime "refold"; KaiB 70%, abs(c0)² 0.501, "refold"; "the two-basin signature (abs(c0)² → 0.5) fires only for KaiB, the ensemble returning that signature in this record."
- **Problem / evidence:**
  - **RfaH:** The input list provides only 2LCL, a single-state NMR ensemble. PDB 2LCL has five `SHEET` records and no `HELIX` records; its JRNL title is "AN ALPHA HELIX TO BETA BARREL DOMAIN SWITCH TRANSFORMS THE TRANSCRIPTION FACTOR RFAH INTO A TRANSLATION FACTOR." The alternate fold state is not among the inputs. Thus labeling RfaH-CTD "hinge" is based on within-ensemble coordinate variation, not the documented fold switch; the five-protein "hinge" category conflates a single-state ensemble with the known metamorphic protein [INFERENCE from PDB record/citation].
  - **Lymphotactin:** 1J9O has 93 residues; 2JP1 models only residues 1–60 (REMARK 465 lists 61–93 missing). Contact turnover 72.9% is over the 60-residue common core, not the full 93-residue protein. Table 12 N=41 = 1 (1J9O) + 40 (2JP1 20 models × 2 chains); despite this two-fold ensemble, Table 20 gives abs(c0)² = 1.000 (single-basin signature), so the discrete two-basin fold-switch signature does not generalize to a second known fold switch. The paper acknowledges only KaiB fires, but this limits the claimed protein-agnostic severity/fold detection.
  - **KaiB rounding:** Table 20 says abs(c0)² = 0.501; Table 15 says 0.5003 (blind), Table 21 says 0.5022 (pathway); neither rounds to 0.501. No separate severity-panel operator record is given.
- **Suggested severity:** **Medium** (classification/generalization overstatement and provenance gap; does not refute two-state pairs' contact-turnover values).
- **Confidence:** High for inputs/PDB/REMARK facts; medium for biological interpretation of RfaH state.
- **Counterargument:** The paper explicitly defines the severity boundaries as this five-protein panel's ordering, not a universal law, and says the two-basin signature fires only for KaiB. The RfaH label could reflect the 2LCL β-barrel ensemble's internal soft mode rather than the full RfaH switch; still, the missing alternate state and mislabeling need disclosure.

### A11-14 — Seven-landscape panel lacks public data and citations for five of seven landscapes

- **Location:** p. 12; p. 42–43 Fig. 33.
- **Exact claim:** "Across a panel of complete empirical landscapes—microbial fitness, a transcription factor, and protein binding—the share of interaction variance carried by ≥3-body terms ranges from 34% to 86%, median 66% (mean 63%) (Fig. 33), including the β-lactamase landscape of Weinreich et al. (2006) [34] and the E. coli landscape of Khan et al. (2011) [28]."
- **Problem:** Figure values (72.0, 53.1, 65.8, 59.4, 85.9, 68.4, 33.9%) have arithmetic median 65.8 and mean 62.64 (consistent with rounded 66/63), but raw landscapes are not supplied in the paper/source scratch and only β-lactamase and E. coli are referenced; yeast growth/mating/sporulation and Krug landscapes 1/2 have no citations or data. Exact q-ary decomposition values cannot be verified.
- **Suggested severity:** **Minor** (secondary generalization panel; provenance gap).
- **Confidence:** High for absence in supplied materials; `[UNVERIFIED]` for values.
- **Counterargument:** Values may come from published datasets not fetched here; the paper should cite the yeast/Krug sources and provide data/definitions.

### A11-15 — Table 12 "KaiB + KaiC complexes" N = 29 has no stated provenance

- **Location:** p. 47 Table 12; p. 49 §16.
- **Exact claim:** Workload "KaiB + KaiC complexes" N=29, 5 qubits, 70 QWC lanes, 4,920 T injections, 227–280 QPU-s, $362.67–448.00; total six workloads 1,587–1,960 QPU-s.
- **Problem:** §16 lists KaiB inputs as 2QKE and 5JYT only (26 conformers) and severity panel adds 1D3Z, 2LCL, 1J9O, 2JP1; no PDB IDs or description are given for the 29 KaiB+KaiC conformers, and no spectrum/result table uses them. All Table 12 scaling arithmetic is internally consistent (490 lanes, 34,440 T, 1,587–1,960 QPU-s, $2,539–3,136; 29→5 qubits).
- **Suggested severity:** **Minor** (provenance gap; does not affect the six headline biological claims).
- **Confidence:** High for missing provenance; values unverified.
- **Counterargument:** Could be described in a companion/campaign record; it is not in this paper.

---

## 4. Validated non-errors and false positives rejected

The following were checked and are **not** audit errors (some carry definitional caveats noted above):

1. **KaiB crystallographic RMSD 9.21 Å** — exact (9.2105 Å) for 2QKE chain A vs 5JYT model 1 over 98 aligned Cα (residues 1–98). The issue is the baseline/94–98 mismatch, not arithmetic.
2. **KaiB 94.9% sequence identity** — arithmetically exact for the 98-residue 2QKE/5JYT comparison (93/98 = 94.898%). The issue is that 5JYT's five engineered mutations create this difference (A11-07), not miscomputation.
3. **KaiB 26 conformers = 6 + 20** — PDB 2QKE has chains A–F, 5JYT has 20 NMR models; Table 16's 26 rows assign all 6/20 consistently with clean v2 separation (+0.384…+0.405 vs −0.049…−0.056). Operator blindness remains `[UNVERIFIED]`.
4. **KaiB pathway arithmetic** — means −0.0579/+0.3943 differ by 0.4522 (matching centroid separation); a 0.4413 unoccupied gap centered at 0.1689 is mathematically consistent; "0 deposited structures in gap" is tautological by construction, not independent evidence.
5. **KaiB ground-state internal arithmetic** — E0 = −13.991065 + 10.850055 = −3.141010, consistent with Fig. 30's −3.141009 within 1e−6 display rounding; oracle error/abs(cref)² remain `[UNVERIFIED]`.
6. **AdK 214 residues, 7.13 Å apo–holo RMSD** — PDB chains are 214 residues; 4AKE–1AKE chain A Cα Kabsch RMSD = **7.131 Å**, exact.
7. **AdK Table 22 distances and r** — exact reproduction (to 0.01 Å) using chain A Cα centroids of NMP 30–67 and LID 122–159: 4AKE 36.659, 1E4Y 21.057, 2ECK 20.915, 1AKE 21.038, 1E4V 21.155, 1ANK 21.448 Å; Pearson r = 0.98372 → 0.984. The domain definitions are omitted but recoverable; the high r is outlier-driven (A11-11).
8. **AdK open/closed labels** — 4AKE A/B open (~36.5–36.7 Å), other five structures closed (~20.9–21.7 Å); 1E4V/1E4Y G-loop mutants confirmed.
9. **GB1 dataset counts** — 149,361 rows, 149,361 unique 4-letter variants, all 20 states at each of four positions, 160,000 possible, 10,639 missing (6.649%), 93.3506% coverage; no blank fitness values.
10. **GB1 raw variance decomposition** — exactly reproduces all four fractions (0.185603, 0.429308, 0.308366, 0.076723), order≥3 = 0.385089, ceiling 0.614911. Only the "floor" justification is wrong (A11-03).
11. **GB1 combinatorial dimensions** — 160,000; order≤2 2,243; order≥3 157,757; order counts 1, 76, 2,166, 27,436, 130,321 all exact.
12. **GB1 FWAA measured optimum and ratio** — FWAA = 8.76196565571, VDGV = 1.0, ratio 8.762×; top measured set: FYAA 8.045, ANCA 7.557, FWCA 7.555, FWLG 7.313, WWCA 7.282, LWCA 7.229. "Measured landscape optimum" is correct.
13. **Pairwise fit does not identify FWAA** — true in both standard implementations (OLS rank 110; full-grid pairwise projection rank 143); the error is that the order≤3 object also fails (A11-01).
14. **No experimental activity assigned to unmeasured sequence** — true; FWAA is measured.
15. **16-state/GB1 Table 18 arithmetic** — 0.8835−0.6143 = 0.2692; 0.883546−0.614285 = 0.269261; residual reduction (1−0.8835)/(1−0.6143) = 0.302 → ~70%; Table 17 sum/ratio internal arithmetic; Table 12 lane/T/QPU/cost scaling internal arithmetic.
16. **Contact-turnover two-state values** — AdK 21%, KaiB 70%, lymphotactin 73% are reproducible to displayed precision with a standard Cα 7–7.5 Å, abs(i−j)≥3 Jaccard map; the numeric order 6<18<21<70<73 and the stated regime cutoffs are internally consistent.
17. **AdK `12/12` / 26-conformer counts** — 12 chains exist across six PDBs; 26 conformers exist for KaiB; no evidence the counts are fabricated—only that provenance/independence is unstated.
18. **Table 15 abs(c0)² = 0.5003 and Table 21 0.5022** — internally consistent with text; Table 20 0.501 is the only rounding mismatch.

---

## 5. Uncertainties and access limits

- **Withheld Seed IQ operators/records (`[UNVERIFIED]`):** KaiB 26/26 blind partition, spectra λ values, near-zero multiplicity/controls, abs(c0)² values, E0 = −13.991065, single-fold reference gap +10.850055, 7.1×10−15 oracle error, abs(cref)² = 4.07×10−7, pathway coordinates/means/sds/gap, Table 21 spectra, Table 16 v2 signs (operator values), AdK reaction coordinates/12/12 recovery, contact-turnover operator details for single-state proteins, and GFTQC execution. No attempt was made to reconstruct proprietary methods.
- **GB1 fitting protocol:** split indices/seed, estimator, regularization, feature selection, and possible quantum-only fitting details are absent. Additive/pairwise OLS values close to the paper are suggestive, but order≤3/learning-curve/Box–Cox values cannot be verified exactly.
- **Seven-landscape panel:** raw data for yeast growth/mating/sporulation and Krug landscapes 1/2 are not present in source scratch; citations are absent from the reference list. The β-lactamase/E. coli values were not checked for lack of local data.
- **AlphaFold:** no AlphaFold predictions were supplied or run; comparison is capability/literature only.
- **PDB construct details:** 5JYT's fold-switch-stabilizing mutations and tags are documented in PDB; whether the authors' operator stripped residue identities before blind clustering is unknown. 2QKE chain heterogeneity/terminal disorder is documented in PDB; whether the authors supplied all six chains as 6 independent conformers or used a common-94 residue subset is inferred from Appendix A.
- **RfaH 2LCL:** PDB records show one β-sheet-containing fold (5 SHEET, no HELIX); the alternate α-helical state is not supplied. Interpretation of "hinge" vs known fold switch is [INFERENCE] from the PDB citation title/domain knowledge.
- **Local machine notes:** Scratch calculations and scripts are outside the repository under `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/scratch`; no repository files other than this report were modified.

---

## 6. Summary

Top candidate findings:

1. **A11-01 (Major):** FWAA is not the optimum of the order-≤3 GB1 landscape. Its measured fitness is dominated by a +3.05 four-way component; the order-≤3 projection gives FWAA 5.711 (rank 8, top WWLG 6.419), and standard OLS/ridge fits likewise rank FWAA 4th–684th across tested OLS/ridge settings, not first. The claimed inverse design over the order-≤3 landscape contradicts the paper's own decomposition.
2. **A11-02 (Major):** The "Surpassing AlphaFold" title and Table 1 attribute a fitted pairwise GB1 R² ≈ 0.61 to AlphaFold 2/3, but no AlphaFold prediction/benchmark was run; the paper itself states the score is not an AlphaFold inference score and AlphaFold 3 is nonlinear, not additive-plus-pairwise.
3. **A11-03 (Medium):** Mean-filled GB1 cells do contribute positive order≥3 component variance (2.8% of the ≥3 share); masking/mean-filling raises the higher-order share (0.385→0.426 at +6.65% cells), contradicting the "can only lower / floor" FAQ claim.
4. **A11-04 (Medium):** Box–Cox λ = −0.5 is undefined on 29,477 zero fitness values; no zero handling is stated; Table 17 is not reproduced under standard conventions and λ = −0.5 is not maximally additive under the natural positive-only treatment.
5. **A11-05 (Medium):** Reported order≤3 held-out R² 0.8835 and learning-curve 0.666 at 10% are not reproduced by the stated order≤3 model class; at 10% the class has 29,679 parameters vs 14,936 training rows, requiring undisclosed regularization.
6. **A11-06 (Medium):** FWAA's measured activity is in the data/full-grid decomposition and (under a near-matching 80/20 split) in training; its "independent score" is not independent/held-out.
7. **A11-07/A11-08 (Medium):** KaiB's "one sequence" premise is not true of the inputs (5JYT has five engineered mutations + tag; 93/98 = 94.9%), and the paper mixes 98-residue Fig. 28 alignment (9.21 Å) with Appendix's 94-residue common alignment (which gives 8.72 Å for the same pair); 9.01 Å is not reproduced by standard RMSD conventions.
8. **A11-10/A11-12/A11-13 (Medium):** AdK "12 conformers" provenance (six PDBs × two chains; 2 open/10 closed) is unstated; severity-ladder contact-turnover definitions are absent, leaving 6%/18% for single-state 1D3Z/2LCL unreproducible; RfaH 2LCL is a single-state ensemble (β-rich per PDB) labeled hinge while its α→β switch partner is absent, and lymphotactin's two-fold ensemble returns abs(c0)² = 1.000 with only 60/93 residues modeled.

Rejected false positives: 9.21 Å RMSD, 94.9% identity arithmetic, Table 22 distances/r, 7.13 Å RMSD, GB1 counts/raw variance fractions/FWAA ratio, pairwise-fails-FWAA claim, no-unmeasured-activity, Table 12 scaling, and internal spectra arithmetic are all consistent or exact (details in §4). The errors are chiefly in inverse-design order, mean-completion justification, Box–Cox zero handling, undisclosed GB1 model details, construct/alignment provenance, and comparison framing.
