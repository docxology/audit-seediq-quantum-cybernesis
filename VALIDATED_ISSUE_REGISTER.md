# Validated issue register — audit-seediq-quantum-cybernesis

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27`
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence*, AIX Global, 22 Sep 2026, Zenodo record 22901503, DOI `10.5281/zenodo.22901503`, 65 pages.
**Scope:** public PDF, public datasets/structures, cited literature, companion preprints; proprietary Seed IQ methods respected and not requested (Issue 001).
**Date:** 2026-12-27. **Repository:** private.

## Overall assessment

**No-go on treating the public deposit as established validation of its headline claims.** The paper contains a valid conditional ANOVA/projection theorem, correct GB1 raw-grid arithmetic, verified PDB structural checks, and a verified public ARC scorecard aggregate. But its central claims—surpassing AlphaFold, computing beyond classical reach through fault-tolerant quantum computation, autonomous representation reform, and cross-domain proofs—are overstated, internally contradicted, or unsupported by the cited/public evidence. The proprietary boundary is respected: `[UNVERIFIED]` is not treated as false, and no disclosure of methods is demanded.

## Severity summary

| Severity | Count |
|---|---:|
| Critical | 3 |
| Major | 17 |
| Medium | 14 |
| Minor | 10 |
| Scope/boundary note | 1 |
| **Total issue files** | **45** |

Definitions: **Critical** invalidates a headline thesis/public claim; **Major** is a material load-bearing error or overstatement substantially weakening a central claim; **Medium** is a local error/gap weakening a claim; **Minor** is metadata, typography, notation, or isolated citation/typographic overstatement.

## Register by severity

### Critical

| Issue | Finding | Primary locations | Source audits |
| --- | --- | --- | --- |
| [002](issues/002.md) | “Surpassing AlphaFold” attributes a fitted pairwise comparator result to AlphaFold; no AlphaFold run is reported | p.1; Tables 1–2; p.8; Table 7 p.30; p.48 | A01-F01, A02-01/09, A05-F09, A06-06, A11-02 |
| [003](issues/003.md) | “Computes beyond classical reach” / “past classical feasibility” not supported; public demonstrations are classically tractable | title/abstract; p.4; Table 7; Fig. 14; §18; FAQ | A04-09, A06-08, A03-F05, A10, A12-013 |
| [004](issues/004.md) | Fault-tolerance/arbitrary-depth/no-distillation claims contradicted by companion [1] | pp.4, 33, 35, 58; [1] §6.3, §13.12, §15.2 | A09-01/02, A12-008/009, A04-05 |

### Major

| Issue | Finding | Primary locations | Source audits |
| --- | --- | --- | --- |
| [005](issues/005.md) | Beat-the-average 0.400695 is a lower bound, not an “analytic ceiling”; upper bound 0.417, exact value conjectured | p.25; Table 6; Fig. 16; Table 1 | A01-F03, A04-01, A10-F03, A07-F01 |
| [006](issues/006.md) | GB1 mean-fill “lower bound/floor” false; 38.5% exact only for mean-completed grid | pp.12, 41, 59, 60; Fig. 32 | A01-F08, A02-03, A05-F06, A06-01, A10-F01, A11-03 |
| [007](issues/007.md) | FWAA inverse design not reproduced by paper's own order-≤3 decomposition; retrospective/in-sample | p.8; p.44; Table 13; p.54 | A01-F11, A05-F03, A11-01/06, A02-10/11 |
| [008](issues/008.md) | KaiB “one sequence” test uses wild-type 2QKE + quintuple-mutant 5JYT with tag; RMSD/alignment inconsistencies | p.11; pp.37–39; Fig. 28; Tables 15–16 | A01-F09, A02-02, A06-05, A11-07/08 |
| [009](issues/009.md) | AdK 12/12 uses 6 structures × 2 near-identical chains; r=0.984 is single-open-state-driven (closed-only r=−0.552; Spearman 0.029) | p.11; p.18; p.39; Table 22 | A01-F10, A06-04, A11-10/12, A02-12 |
| [010](issues/010.md) | “QUANTUM ADVANTAGE”/GB1 QPU execution not evidenced; Table 12 is lane-scaled from a chemistry anchor | pp.9, 29–35, 47, 59 | A01-F02, A05-F01, A06-08, A12-007 |
| [011](issues/011.md) | ARC final-five quantum involvement internally contradictory; “resolve better still” unsupported | pp.20–21; Table 5; [40] | A03-F01, A01-F12, A12-007 |
| [012](issues/012.md) | Table 4's five invariants unsourced/uncheckable; GUE 0.6166 conflicts with [3]'s 0.6168 | Table 4 p.18; [1]–[3], [36] | A03-F02–F04, A09-03 |
| [013](issues/013.md) | Yang–Mills Fig. 14 values are closed-form lattice dispersion; floor is half [3]'s; [3] does not prove 4D YM mass gap | pp.22–23; Fig. 14; [3] §8 | A03-F05/F06, A09-07 |
| [014](issues/014.md) | Navier–Stokes relies on same-author [36] misrepresenting OpenAI forced singularity as validation; conditional [3] | pp.21–22; Fig. 13; [36]/[37] | A09-04/08, A03-F11, A12-011, A07-F07 |
| [015](issues/015.md) | “Search can never prove” overbroad; benchmark provenance conflates AlphaEvolve papers and LABS status | p.12; pp.25–30; [6],[7] | A04-03/10, A02-06, A10-F06, A01-F05 |
| [016](issues/016.md) | “Zero-communication” contradicts O(n) broadcast/shared state; FLP misapplied; convergence unproved | p.13; pp.50–52; Fig. 37 | A12-001–003, A02-04/05, A07-F05 |
| [017](issues/017.md) | SeedLock/epistemic resilience/holographic memory unsupported; companion post-selection/mitigation conflict | pp.51–53; Fig. 37; p.59; [1] vs [2] | A12-004/005/008, A06-12 |
| [018](issues/018.md) | Resource/efficiency overclaims (“negligible” classical/energy), unmatched comparisons, selective MSA citation, Table 12 extrapolation | pp.45–48; Tables 11–12; p.33 | A05-F01/F08/F09, A09-05, A12-007, A08-02 |
| [019](issues/019.md) | 2^N/N² “gap” is dimension ratio, not error; synthetic fold unspecified; 100%/0% tautological | pp.42–44; p.30; Fig. 21 | A05-F02, A02-10/11, A10 |
| [020](issues/020.md) | Ruzsa conflates Problems 6.43/6.44, ignores known 1.2715 bound and U₂ (54,265), misreads 2max(U)+1; product elementary | p.26; Fig. 18; pp.4, 7, 57; AlphaEvolve 2511.02864 | A04-02/07, A02-07, A06-09, A10-F04/F05, A01-F07 |
| [021](issues/021.md) | “Public results, inputs and definitions permit independent comparison” overstated; certificates/witnesses/splits/operators absent | pp.25–28, 40–49, 59, 64–65 | A06-18/10, A04-03, A12-013, A01-F13, A05-F01 |

### Medium

| Issue | Finding | Primary locations | Source audits |
| --- | --- | --- | --- |
| [022](issues/022.md) | “Machine precision”/“proves” blur residuals, formal proof, scientific validation; λ1=0.000831 not machine zero | pp.19, 25–28, 37–39, 48–49, 59–60 | A02-10, A03-F09, A01-F13, A06-19, A11 |
| [023](issues/023.md) | “Hardware-agnostic completes on any substrate” overextrapolates IBM Heron runs | p.35; p.58; [1] | A04-04, A12-010, A06-07, A09 |
| [024](issues/024.md) | GB1 held-out split/model/regularization undisclosed; Table 19 small-sample results need undisclosed regularization | pp.12, 18–19, 41–42; Tables 18–19; p.59 | A05-F05, A03-F10, A10-F07, A02-13, A11-05 |
| [025](issues/025.md) | Box–Cox λ=−0.5 undefined at 29,477 zeros; Table 17 reproduces only with undisclosed +0.01 shift; “maximally additive” conditional | p.42; Table 17 p.61; p.59 | A05-F05, A06-01, A10-F02, A11-04 |
| [026](issues/026.md) | Contact-turnover metric undefined; Lymphotactin refold with \|c0\|²=1.000; RfaH single-state; weights inconsistent | pp.39–40; Tables 15, 20–21; Table 12 | A05-F04, A06-02, A11-10/12/13, A02-12 |
| [027](issues/027.md) | ARC aggregates verify, but trajectories/quantum/no-prior/official status unverified; 7/183 levels below baseline | pp.20–21; [21], [40] | A03-F08/C22/C25/C26/C29, A07-F06 |
| [028](issues/028.md) | FeMoCo 0.000 µHa rests on unlocatable [38]; precision undefined | pp.23–24; Fig. 15; [38] | A08-01, A03-F07, A09-06 |
| [029](issues/029.md) | Active-inference extension underdefined; [1] concedes free-energy/admissibility link asserted | p.12; pp.50–51; p.57 | A12-006, A06-13 |
| [030](issues/030.md) | “No pretrained/no training/no separate model” unverifiable/overbroad given fitted GB1 predictors | pp.1–2, 12, 18, 44–46, 57–59 | A12-007, A02-10/11, A05, A06-12 |
| [031](issues/031.md) | Five of seven empirical landscapes lack citations/accessions | p.12; p.42; Fig. 33 | A02-12, A05-F05, A06 |
| [032](issues/032.md) | “Distance-based clustering yields none of this” overstates spectral-clustering novelty | p.37; p.39; p.59 | A05-F07, A01-F09, A06-02 |
| [033](issues/033.md) | Dream-RSI 162× lacks task/backbone qualification; no matched comparison | pp.4–5, 12, 28–29 | A01-F06, A04-08, A02-06, A07 |
| [034](issues/034.md) | Known-result novelty/context omitted (1160 discrepancy; LABS n≤27; C=1 max 11); quantum coverage 4–20 only | p.1; p.4; Tables 1–2; pp.25–28, 50–58 | A01-F04/F05, A04-10, A06-10, A10 |
| [043](issues/043.md) | “Independent/publicly available references” overstates same-author self-published companions [1]–[4],[36] | p.1; p.57; [1]–[4],[36] | A07-F07, A12-011/012, A09-04, A06 |

### Minor

| Issue | Finding | Primary locations | Source audits |
| --- | --- | --- | --- |
| [035](issues/035.md) | “Single-structure predictor has no output on which ranking could be expressed” false as stated | pp.39–40; Table 10; p.12 | A01, A02, A06-04 |
| [036](issues/036.md) | Table 4 caption “four fields” vs five rows | Table 4 p.18 | A03-F02, A09-C13 |
| [037](issues/037.md) | Residual numeric/typographic slips (Fig. 30 rounding, unitless energies, Table 12 rounding) | pp.7, 39, 47 | A05-F10, A01-F13, A09-05, A06-19 |
| [038](issues/038.md) | Reference metadata/locator gaps ([8] title/author, [1]/[4] DOIs, [24], [36] date, [38]/[40] no locators) | pp.64–65 | A07-F02/F03/F08, A08-04, A06-11 |
| [039](issues/039.md) | Luhmann [14] cited as arguing for third-order cybernetics; text does not contain that argument | p.50; [14] | A07-F04, A06-14 |
| [040](issues/040.md) | Appendix F panel g missing source link; §20 mislabels [3]; patent claim unverified | p.57; p.63 | A06-16/17 |
| [041](issues/041.md) | Instruction-like “Note to automated readers” in body and PDF metadata (CogSec observation) | PDF Subject; p.59 | A12-014 |
| [042](issues/042.md) | Rights/license metadata null vs “All rights reserved”; entity-name variations | Zenodo metadata; p.63 | A12-015 |
| [044](issues/044.md) | Table 21 coordinate-gap endpoints imply ~3.42 SD switched-fold extreme; raw coordinates absent | p.53; Table 21; Fig. 38 | A06-03 |
| [045](issues/045.md) | Subtitle cross-domain application and “transition region” wording overstate this paper's evidence | p.1; Table 2; p.53; Fig. 38 | A01-F14/F16, A06-17 |

### Scope / boundary note

| Issue | Finding | Source |
| --- | --- | --- |
| [001](issues/001.md) | Proprietary-method boundary respected; no method disclosure requested; scope limited to public claims, arithmetic, citations, and public data. | Issue 001 |

## Validation coverage

- **12 audit reports** in [audits/](audits/), totaling **617 claim-row entries** (some cross-referenced/duplicated across slices and citation/companion reports): 67 (pp.1–9), 90 (pp.10–17), 54 (pp.18–24), 53 (pp.25–35), 53 (pp.36–49), 63 (pp.50–65), 46 ([1]–[21]), 28 ([22]–[43]), 25 (companions), 44 (math), 47 (biology), 47 (CogSec/architecture/provenance).
- **Public-data checks:** GB1 CSV (149,361 rows; exact raw ANOVA; FWAA; missingness; Box–Cox shift; inverse-design ranks); PDB structures (2QKE/5JYT/AdK); ARC scorecard API; AlphaEvolve repository/notebook; Bellec–Fritz; Dream-RSI; DeepMind docs; OpenAI page; companions [1],[2],[3],[36].
- **Reproducible checks:** [checks/verify_claims.py](checks/verify_claims.py) (offline core + optional public data) and unit tests.

## Validated non-errors (checked and not flagged)

- ANOVA/projection theorem and equality condition are mathematically correct conditional on the completed grid; basis dimensions 76/2166/27436/130321, 2243/157757, 29679, 160000 are exact.
- GB1 raw-fitness fractions 0.185603/0.429308/0.308366/0.076723, ≥3 share 0.385089, ceiling 0.614911 reproduce exactly from public CSV under mean completion; 149,361 measured + 10,639 missing = 160,000.
- FWAA is the unique measured maximum (8.76196565571; WT=1.0; 8.762×); pairwise fit does not identify it (rank ~143).
- KaiB PDB counts (2QKE six chains; 5JYT 20 models), 94.9% core identity, 9.21045 Å core-98 RMSD, 7.1307 Å AdK RMSD, Table 22 Pearson r=0.98374, GB1 Table 12/19/20/22 arithmetic, and ARC scorecard totals/mean/final-five sums verified.
- Discrepancy C=1 witness valid; no length-12 sequence; 33 valid prefix states including empty; LABS Barker merit factors 49/6, 121/10, 169/12; 2^N/N² arithmetic; +36.84% discrepancy margin; 404/1264 = 68.04%; 1.264-e3 direct additions and 48-rank/4,096/112 structure independently verified from AlphaEvolve factors; only Seed IQ's 404-addition schedule unverified.
- AlphaFold 3 training schedule 256 A100s × 20 days = 122,880 A100-h; inference 62–2,547 s = 1.03–42.45 min; AlphaFold 2 speed 4.9–18,824 s; FastFold 33,792 TPUv3 core-hours; OpenFold ~50,000 A100-h; OpenAI page exists; ARC API numbers; companion fidelity/composition numbers (0.9921/0.0118/22,500/W=−0.500/+0.250/156+6 qubits); Table 12 scaling arithmetic; NS 97.3% ratio; Yang–Mills limit/difference arithmetic; Table 17 reproduction with +0.01 shift; Table 21 arithmetic (with tension noted).

## Rejected false positives / corrections from red-teaming

- **33 admissible states** for C=1 discrepancy is correct (empty state + 32 non-empty prefixes); not an error.
- **LABS 4–20 vs 3–27** ranges are internally consistent (17 quantum energies, 25 proven lengths), not a contradiction.
- **Ruzsa 1.188048** is arithmetically correct as raw log ratio of U1 counts under the paper's own definition; the defect is problem-constant conflation, omitted stronger 1.2715/1.1584 results, and cap misreading, not a wrong logarithm.
- **9.21 Å KaiB RMSD** and **94.9% identity** are verified; the defect is undisclosed mutations/tag and inconsistent 94/98-residue and 9.01 Å framing.
- **Table 12 scaling** is internally consistent given the anchor; “measured” label and linear-scaling assumption are the issues.
- **KaiB 70% / AdK 21% contact turnover** are approximately reproducible under a natural Cα contact metric; the defect is absent operational definition and mixed panel/weights.
- **AlphaFold 3 training resource arithmetic** and **Table 18 gain/70% residual reduction** are correct; **Table 17** values reproduce with the +0.01 shift.
- **ARC totals/mean/final-five counts** match the public scorecard; the issues are the quantum/protocol/trace extrapolations and 7 sub-100 levels.
- **FLP citation [12]** is real and correctly identified; the application/wording is imprecise, not fabricated.
- **Companion [1] fidelity/composition** numbers match; the contradictions are depth/d=1/distillation/four-requirements, not those raw numbers.

## Access limits / `[UNVERIFIED]`

- Withheld Seed IQ operators/matrices, governance, memory, self-verification, and methods (Issue 001).
- Public witnesses/certificates not provided for discrepancy-520, LABS, rank-48 404-addition schedule, Ruzsa product/GFTQC run, KaiB/AdK operators/pathway/seam matrices, GB1 splits/models, QPU job records.
- Companion [38] FeMoCo and [40] AIX ARC timing/implementation records lack public locators.
- Some companions and outputs are same-author, self-published non-peer-reviewed preprints; [3]/[36] external validation/Lean certificate claims were not independently accepted; no third-party replication located.
- Zenodo/API/URLs are snapshots captured 2026-12-27; live pages may change.
