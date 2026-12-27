# Verification

Run from the repository root.

## Core arithmetic (offline, standard library only)

```sh
python3 checks/verify_claims.py
```

This checks the discrepancy witness and small exhaustive search, GB1 basis/dimension/sum arithmetic, the general 2×2 counterexample to mean-fill monotonicity, the Bellec–Fritz bound comparison, Ruzsa/AlphaEvolve arithmetic, matrix-multiplication arithmetic, Figure 14's closed-form Yang–Mills sequence, Table 22 correlations, Table 12 scaling, AlphaFold resource arithmetic, and ARC summary arithmetic. It requires no network and no third-party PDF.

## Optional public-data checks

Public data are not redistributed in this repository. Obtain them from their public sources and pass local paths:

```sh
python3 checks/verify_claims.py \
  --gb1-csv /path/to/four_mutations_full_data.csv \
  --pdb-dir /path/to/pdb \
  --arc-json /path/to/arc-scorecard.json
```

- `--gb1-csv`: FLIP/Wu et al. (2016) `four_mutations_full_data.csv` (149,361 rows). Recomputes ANOVA fractions, missing count, zeros, Box–Cox shift, and the mean-fill non-monotonicity counterexample. Needs `numpy` only for this optional block.
- `--pdb-dir`: directory with `2QKE.pdb`, `5JYT.pdb`, `4AKE.pdb`, `1AKE.pdb`. Recomputes KaiB identity/RMSD, 5JYT engineered mutations, and AdK RMSD. Needs `numpy`.
- `--arc-json`: ARC Prize scorecard JSON for `29cc8510-ad14-4966-919d-44b8b76d4e11`. Recomputes totals, level-score distribution, final-five rows, and sub-100 levels.

## Unit tests

```sh
python3 -m unittest discover -s tests -v
```

Tests are offline and exercise the core arithmetic functions.

## What is not checked

The proprietary Seed IQ operators, internal machine records, withheld certificates, QPU job logs, and unpublished companion manuscripts are unavailable by the authors' choice or access limits. Claims depending on them are marked `[UNVERIFIED]` in the audit reports and are not represented as verified by these checks.
