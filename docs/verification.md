# Verification

Run from the repository root.

## Core arithmetic (offline, standard library only)

```sh
python3 checks/verify_claims.py
```

This checks the discrepancy witness and small exhaustive search, GB1 basis/dimension/sum arithmetic, the general 2×2 counterexample to mean-fill monotonicity, the Bellec–Fritz bound comparison (including 0.40070 five-decimal rounding), Ruzsa/AlphaEvolve arithmetic (including U2's raw ratio 1.2015936 and the 1,264 direct-addition decomposition), Table 19's inconsistent rounding, Figure 14's closed-form Yang–Mills endpoints/refinement sequence, Table 22 correlations, Table 12 scaling and removal of the undefined KaiB+KaiC row, AlphaFold resource arithmetic, ARC summary arithmetic, and the wave-3 offline arithmetic checks below. It requires no network and no third-party PDF.

## Optional public-data checks

Public data are not redistributed in this repository. Obtain them from their public sources and pass local paths:

```sh
python3 checks/verify_claims.py \
  --gb1-csv /path/to/four_mutations_full_data.csv \
  --pdb-dir /path/to/pdb \
  --arc-json /path/to/arc-scorecard.json
```

- `--gb1-csv`: FLIP/Wu et al. (2016) `four_mutations_full_data.csv` (149,361 rows). Recomputes ANOVA fractions, missing count, zeros, Box–Cox shift, the raw-vs-transformed completion-scale discrepancy (0.233380 vs 0.260687), and the mean-fill non-monotonicity counterexample. Needs `numpy` only for this optional block.
- `--pdb-dir`: directory with `2QKE.pdb`, `5JYT.pdb`, `4AKE.pdb`, `1AKE.pdb`. Recomputes KaiB identity/RMSD, 5JYT engineered mutations, and AdK RMSD. Needs `numpy`.
- `--arc-json`: ARC Prize scorecard JSON for `29cc8510-ad14-4966-919d-44b8b76d4e11`. Recomputes totals, level-score distribution, final-five rows, and sub-100 levels.

## Unit tests

```sh
python3 -m unittest discover -s tests -v
```

Tests are offline and exercise the core arithmetic functions.

## Wave-2 (2026-12-27)

The wave-2 validation and discovery round is documented in [audits/13-wave2-validation-discovery.md](../audits/13-wave2-validation-discovery.md). It re-reviewed all 45 existing issue files, promoted 12 new validated findings (Issues 046–057), merged Issue 036 into Issue 012, and recalibrated 7 Major→Medium and 4 Medium→Minor. The optional `--gb1-csv` block now also verifies the Table 17 completion-scale defect.

## Wave-3 (2026-12-27)

The wave-3 validation and discovery round is documented in [audits/14-wave3-validation-discovery.md](../audits/14-wave3-validation-discovery.md). It re-reviewed all 57 prior issue files (no retractions or severity changes), promoted 15 new validated findings (Issues 058–072), and merged 15 candidates as addenda into existing issues; final active register: 4 Critical, 11 Major, 28 Medium, 27 Minor, 1 boundary note (71 active files), plus 1 merged duplicate (72 total issue files).

`checks/verify_claims.py` now runs an additional offline `wave3_arithmetic_checks()` block covering the companion [2] H100/STO-6G and H100/cc-pVTZ fixed-`S_z` FCI dimensions against the disclosed 156-qubit state space (`log10 C(100,50)^2 = 58.0077`, `log10 C(1400,50)^2 = 184.8775`); the companion [1] register partition `150+6+6=162>156` and `12×13=156>150`; the H₂O Table 9 T-total/per-rotation and H₂ T-count contradictions; companion [2] Table 2's displayed 1.788/3.667/0.436 nHa differences; companion [3] Table 7's `N(T)`-for-`t_n` inversion factors; the public H₂O `rz` distances from `−π` (0.09388/0.06007 rad); Table 18's `0.615000` vs `0.614911` ceiling; and the order-≤3 parameter/training ratio `29,679/14,936 = 1.987`. This block needs only the standard library.

## What is not checked

The proprietary Seed IQ operators, internal machine records, withheld certificates, QPU job logs, and unpublished companion manuscripts are unavailable by the authors' choice or access limits. Claims depending on them are marked `[UNVERIFIED]` in the audit reports and are not represented as verified by these checks.
