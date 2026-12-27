# Verification

Run from the repository root.

## Core arithmetic (offline, standard library only)

```sh
python3 checks/verify_claims.py
```

This checks the discrepancy witness and small exhaustive search, GB1 basis/dimension/sum arithmetic, the general 2×2 counterexample to mean-fill monotonicity, the Bellec–Fritz bound comparison (including 0.40070 five-decimal rounding), Ruzsa/AlphaEvolve arithmetic (including U2's raw ratio 1.2015936 and the 1,264 direct-addition decomposition), Table 19's inconsistent rounding, Figure 14's closed-form Yang–Mills endpoints/refinement sequence, Table 22 correlations, Table 12 scaling and removal of the undefined KaiB+KaiC row, AlphaFold resource arithmetic, and ARC summary arithmetic. It requires no network and no third-party PDF.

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

## What is not checked

The proprietary Seed IQ operators, internal machine records, withheld certificates, QPU job logs, and unpublished companion manuscripts are unavailable by the authors' choice or access limits. Claims depending on them are marked `[UNVERIFIED]` in the audit reports and are not represented as verified by these checks.
