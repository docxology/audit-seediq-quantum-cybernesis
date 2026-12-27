# Changelog

All notable changes to `audit-seediq-quantum-cybernesis` are documented here.

## [Unreleased]

## [0.3.0] - 2026-12-27

### Added

- Wave-3 independent validation and discovery report (`audits/14-wave3-validation-discovery.md`).
- 15 validated new issue files (058–072): 1 Critical (064), 1 Major (062), 6 Medium (058, 059, 060, 065, 066, 067), and 7 Minor (061, 063, 068–072).
- Wave-3 findings covering the deposited `lab_runs` exhibit, notebook admissibility contradiction, classical `bit[156]` register error, OpenQASM version label and native `rz` gates in the H₂O QASM, notebook numerical errata, companion [2] H100 state-space impossibility and priority overclaim, companion [3] Table 7 N(T)/t_n inversion, companion [1] twelve-decimal identity impossibility, register-partition arithmetic, and paper-level minor contradictions.

### Changed

- Independent re-validation of all 57 prior issue files: no retractions and no severity changes; addenda/corrections applied to existing issues (including 003, 004, 007, 010, 013, 014, 017, 021, 022, 024, 026, 027, 037, 038, 042, 043, 045, 046, 047, 050).
- Issue 024 GB1 order-≤3 evidence corrected for rank deficiency and solver/basis conventions; Issue 046 comparator label corrected to the reported additive-plus-pairwise ANOVA fit; Issue 050 Lean-package wording refined (21/27 Table 4 names, vacuous `Tower` results, `Prop` definitions).
- Active register now 70 severity-counted active issues (4 Critical, 11 Major, 28 Medium, 27 Minor) plus 1 boundary note (71 active files) and 1 merged duplicate (72 files total).
- README and comprehensive audit updated for the three-wave audit, 72 issue files, 14 detailed reports, and wave-3 top findings.

## [0.2.0] - 2026-12-27

### Added

- Wave-2 independent validation and discovery report (`audits/13-wave2-validation-discovery.md`).
- 12 validated new issue files (046–057): 5 Medium and 7 Minor.
- Wave-2 additions to `checks/verify_claims.py`: U2 raw ratio, 1,264 addition decomposition, Table 19 rounding, KaiB+KaiC removal arithmetic, Figure 14 printed endpoints/formula, Box–Cox raw-vs-transformed completion-scale check.

### Changed

- Independent review of all 45 prior issue files: no retractions; 7 Major→Medium (009, 012, 013, 014, 015, 018, 021), 4 Medium→Minor (027, 030, 032, 034), 17 confirmed with corrections/details.
- Issue 036 merged into Issue 012 as a duplicate.
- Existing issues corrected on ARC replays/order, KaiB construct/alignment/contact details, Table 22 LID/NMP boundaries, Table 17 completion scale, Yang–Mills printed endpoints, Issue 024 solver/basis dependence, and several citation/metadata details.
- Active register now 56 active issues (3 Critical, 10 Major, 22 Medium, 20 Minor, 1 boundary) plus 1 merged duplicate (57 files total).

## [0.1.0] - 2026-12-27

### Added

- Private working audit of *Quantum Cybernesis* (Zenodo 22901503): 65-page claim inventory, companion/citation checks, math and biology checks, CogSec/architecture review, itemized issues, validated register, and offline verification script.
