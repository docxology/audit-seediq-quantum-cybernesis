# Verification

Run from the repository root.

## Core arithmetic (offline, standard library only)

```sh
python3 checks/verify_claims.py
```

This checks the discrepancy witness and small exhaustive search, GB1 basis/dimension/sum arithmetic, the general 2×2 counterexample to mean-fill monotonicity, the Bellec–Fritz bound comparison (including 0.40070 five-decimal rounding), Ruzsa/AlphaEvolve arithmetic (including U2's raw ratio 1.2015936 and the 1,264 direct-addition decomposition), Table 19's inconsistent rounding, Figure 14's closed-form Yang–Mills endpoints/refinement sequence, Table 22 correlations, Table 12 scaling and removal of the undefined KaiB+KaiC row, AlphaFold resource arithmetic, ARC summary arithmetic, and the wave-3, wave-4, wave-5, wave-6, wave-7, and wave-8 offline arithmetic checks below. It requires no network and no third-party PDF.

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

## Wave-4 (2026-12-27)

The wave-4 validation and discovery round is documented in [audits/15-wave4-validation-discovery.md](../audits/15-wave4-validation-discovery.md). It re-reviewed all 72 prior issue files (no retractions or existing severity changes), promoted 12 new validated findings (Issues 073–084: 7 Medium, 5 Minor), merged 18 candidates as addenda into existing issues, held 2 candidates, and dropped a proposed Issue 049 PublicData “OCR misread” correction after primary-table verification; final active register: 4 Critical, 11 Major, 35 Medium, 32 Minor, 1 boundary note (83 active files), plus 1 merged duplicate (84 total issue files).

`checks/verify_claims.py` now runs an additional offline `wave4_arithmetic_checks()` block covering the companion [2] H30 dimension `C(30,15)^2 = 24,061,445,010,950,400` (log10 16.3813); the Litinski 15-to-1 arithmetic (`35×0.75³ = 14.765625`, `0.25^15 = 9.313×10⁻¹⁰`, `p_in = 0.072793` for 0.0135 and `0.069599` for 0.0118); the companion [1] Table 9 H₂O-Fez `F_register` values (13-lane sum 8.4202, mean 0.64770769 vs printed 0.6643; term-weighted 0.620685 and accept-weighted 0.638347); companion [1] Table 13/Eq. (6) (`A=−1.041093`, `B=−0.795872`, `C=0.361862`, `E(−π/2)=−1.402955 Ha`, `R=0.8742748 Ha`); surface-code qubit counts (unrotated `d²+(d−1)²` = 13/41, rotated `2d²−1` = 17/49); companion [3] Table 2 vs Appendix A timing/cost (`18 min = 1,080 s` vs 31 s, 34.84×; `31 s × $1.60 = $49.60`; `$1,728/$49.60 = 34.84×`); and companion [2] Tables 8/9 H10 MRCI+Q zero-padded values (`−5.6148600000` vs `−5.61485896`, −1.04 µHa; `−5.6533000000` vs `−5.65330271`, +2.71 µHa). This block needs only the standard library.

## Wave-5 (2026-12-27)

The wave-5 validation and discovery round is documented in [audits/16-wave5-validation-discovery.md](../audits/16-wave5-validation-discovery.md). It re-reviewed all 84 prior issue files (no retractions or existing severity changes; Issue 024's exact reference-coded min-norm values resolved to 0.87392568 baseline A(0) and 0.88088781 baseline Y(19), with wave-4's 0.87463548 withdrawn), promoted 18 new validated findings (Issues 085–102: 2 Major, 10 Medium, 6 Minor), merged 23 candidates as addenda into existing issues (including four promoted-minor candidates redirected to existing issues), dropped 10, and held 3; final active register: 4 Critical, 13 Major, 45 Medium, 38 Minor, 1 boundary note (101 active files), plus 1 merged duplicate (102 total issue files).

`checks/verify_claims.py` now runs an additional offline `wave5_arithmetic_checks()` block covering the companion [1] H₂ spectra (five-term parity-tapered electronic FCI `−1.857275030 Ha` vs paper six-term 2×2-block `−1.915367755 Ha`, 58.0927 mHa gap; correlation 20.307 vs 78.403 mHa; `E_nuc = 0.719968994 Ha` and total `−1.137306036 Ha`); companion [4] Table 2 vs Table 5 path-count ratio (`2²¹` vs `(14.49/10⁻⁶)² ≈ 1.0×10⁸`); Table 8 CVA errors (26×/358×/26×/1× 10⁻⁶ bp); N(0,1) VaR 99% `2.32634787` and ES 99.9% `3.36709008`; the `150×2=300 > 156` register count; Table 20 BeH₂ 33 vs 34 Pauli terms; Table 16 0.84–1.42% vs Fig. 45 1.25–1.85% readout calibration; the LiH 94.6 tightening control (`5.287/94.6 ≈ 0.0559 mHa`, rounding to the printed +0.056, so the tightening claim is withdrawn); and H₂O/BeH₂ active-space determinant dimensions (16/9) and full-basis CCSD residuals (<0.4 mHa) vs CAS reference errors (~45/32 mHa). This block needs only the standard library.

## Wave-6 (2026-12-27)

The wave-6 validation and discovery round is documented in [audits/17-wave6-validation-discovery.md](../audits/17-wave6-validation-discovery.md). It re-reviewed all 102 prior issue files (no retractions or existing severity changes), promoted 14 new validated findings (Issues 103–116: 4 Medium 103–106, 10 Minor 107–116), merged 27 candidates as addenda/corrections into existing issues (including 3 calibration consolidations into 089/089/094 and the exact duplicate W6-COMP1QEC-06 folded into W6-CHEM-01/107), dropped 2 (W6-COMP23-07, W6-CIT-04), and held 0; final active register: 4 Critical, 13 Major, 49 Medium, 48 Minor (114 severity-counted active issues), 1 boundary note (115 active files including 001), plus 1 merged duplicate (116 total issue files). Wave-6 independent recomputation supersedes the wave-5 H₂O 4-orbital CAS(6e,4o)/16-determinant match with a **3-orbital CAS(4e,3o)** active {3,4,5}/frozen {0,1,2} (9 Sz=0 determinants, 62 total/61 measured terms, 22 all-Z/21 non-id, 13 QWC groups), and corrects Issue 026 (lymphotactin 72.9064%, AdK 21.2422%, closed–closed 9.8472%), Issue 049 (68.437% only under replicate-mean + average-rank; Table 1 median + average-rank 70.7242%; rank-min 0.61008, ordinal 68.800%), Issue 083 (t₄ factor 4.74×10⁷; full Table 5 5.0–8.1 orders, Table 6 frontier 7.7–8.6), Issue 090 (expected breach 5.0 under the 2.5% target), and Issue 013 (L=1024 endpoint 2.32×10⁻¹⁰).

`checks/verify_claims.py` now runs an additional offline `wave6_arithmetic_checks()` block covering the H₂O 3-orbital CAS(4e,3o) energy/term/QWC counts, the H₂O Fez d=131 vs d=133 depth printed values, Issue 026 contact-turnover ratios, Issue 049 rank/ANOVA values, the Issue 083 t₄ factor and Table 5 residual range, Issue 090 expected breaches, the H₂ settings/correlation ratios (20.307 vs 78.403 mHa), the Quantinuum 18/0.0157 ratio, and the companion [4] 4×5,000/error-ratio validation counts. This block needs only the standard library.

## Wave-7 (2026-12-27)

The wave-7 validation and discovery round is documented in [audits/18-wave7-validation-discovery.md](../audits/18-wave7-validation-discovery.md). It re-reviewed all 116 prior issue files (no retractions or existing severity changes; scope-preserving addenda, corrections, and locator/numeric fixes only) and calibrated 48 wave-7 candidate headings via 4 validation slices, 4 discovery slices, 7 specialist/deep reports, 7 adversarial red-team passes, and severity calibration: 15 candidates were promoted as new validated findings (Issues 117–131: 1 Major 117, 6 Medium 118–123, 8 Minor 124–131), 32 were merged as addenda/corrections into existing issues (including duplicate pairs into 062/063 and W7-DISC2-02 into new Issue 124), 1 was dropped (W7-PRIOR-02), and 0 were held; final active register: 4 Critical, 14 Major, 55 Medium, 56 Minor (129 severity-counted active issues), 1 boundary note (130 active files including 001), plus 1 merged duplicate (131 total issue files). Wave-7 independently confirms the companion [2] H14 STO-6G “exact” table value is 77.577 µHa below exact FCI (−7.584390822328 Ha; Issue 117), the BeH₂ TS rank-5 spin-sector mismatch (118), chip-level vs lane-edge Table 16 calibration values (119), the IBM 2029 qLDPC Starling roadmap (120), false Lemma 9.3 depletion/interpolation estimates (121), the Theorem 2.2 oracle/certificate gap (122), undefined W/Fchannel/Fprocess values vs QPU Bell readouts (123), the undefined four-correlator witness and 2/3 threshold reuse (124), the 9.036 grid-ceiling contradiction (125), the phase-blind overgeneralization (126), the Levinson 1974/1975 attribution split (127), Montgomery pair-correlation scope (128), the C(20,10)/3.5×10⁻¹⁸ scaling claim (129), uncited NISQ baseline/cost values (130), and the empty §19 manifest/literal-table provenance (131).

`checks/verify_claims.py` now runs an additional offline `wave7_arithmetic_checks()` block covering the H14 STO-6G determinant dimension `C(14,7)² = 11,778,624` and its 77.577 µHa below-FCI gap; the BeH₂ TS bit-string spin sectors (`54 = 110110` with Nα=Nβ=2 vs `57 = 111001` with Nα=3/Nβ=1) and `IIYXXX` sector-crossing map; the Table 16 selected-edge calibration means/ratios and chip-level medians; the IBM 2029 roadmap arithmetic (`288/12 = 24`, `100,000,000/200 = 500,000` gates/logical qubit); the Lemma 9.3 affine divergence/scaling counterexample exponents; the Theorem 2.2 `ε/√3` residual; the `W=½−F` Bell-witness arithmetic for the direct QPU readouts and §19.5 certificate mismatch; the witness threshold comparison (2/3 vs 1/2 separable bounds); the 9.036 vs 11.54–12.35 grid-ceiling inequality; the Levinson 0.3420/0.3474 and Conrey/Pratt rounding constants; the C(20,10) = 184,756 cardinality and 63.4× double-epsilon ratio; the CIT-01 baseline arithmetic; and the SUP-02 export/literal-CSV counts. This block needs only the standard library.

Wave-7 access limits: H14 STO-6G below-FCI is verified while H16–H100 remain `[UNVERIFIED]`; the full 300-ordinate list ([3] prints 24 + 3 frontier), full QASM/PUB corpus, IBM calibration history/job records, BeH₂ TS exact geometry, Lean kernel build, and proprietary Seed IQ internals remain `[UNVERIFIED]`; [38]/[40] remain unlocatable.

## Wave-8 (2026-12-27)

The wave-8 validation and discovery round is documented in [audits/19-wave8-validation-discovery.md](../audits/19-wave8-validation-discovery.md). It re-reviewed all 131 prior issue files (no retractions or existing severity changes; scope-preserving addenda, corrections, and locator/numeric fixes only, including the Issue 034 discrepancy counts, Issue 087 H₂O/LiH active-space corrections, Issue 026 7 Å values, Issue 038 29-URI inventory, Issue 046 attribution, Issue 064 H10 formula, Issue 065 printed decade labels, Issue 089 convention/Fig. 5, Issue 106 §14 locator, and Issue 114 13-instrument composition) and calibrated 55 wave-8 candidate headings via validation/discovery slices, specialist reports, red-team passes, and severity calibration: 9 candidates were promoted as new validated findings (Issues 132–140: 1 Medium 132, 8 Minor 133–140), 32 were merged as addenda/corrections into existing issues, 14 were dropped, and 0 were held; final active register: 4 Critical, 14 Major, 56 Medium, 64 Minor (138 severity-counted active issues), 1 boundary note (139 active files including 001), plus 1 merged duplicate (140 total issue files); 19 detailed reports.

`checks/verify_claims.py` now runs an additional offline `wave8_arithmetic_checks()` block covering the corrected Issue 034 discrepancy-1 enumeration (per-length counts `[2,2,4,2,4,2,4,2,4,2,4,0]`, 4 signed length-11 sequences / 2 up to global sign, 32 non-empty valid prefix states / 33 including root, 12/24 unique prefixes; witness `+--+-++--++`); Issue 026 7 Å constants (75.838926% / 72.459361%); Issue 038's 29 URI annotations (13 reference-section + 5 Table 5 + 11 p.63; one CC BY-SA 4.0 link); Issue 012 Table 4 deviations (+2.06%, +0.02%, −3.83×10⁻¹⁰, −0.019%, +2.835%/+2.852%); Issue 013 Casimir mean 5.7639 vs the unsupported 0.27 GeV; Issue 014 energy ratios (5.37–5.48×10⁵ on the 102 MWh branch vs 2.526–2.537×10⁶ on the 480 MWh branch); Issue 087 H₂O 5-orbital 8 qubits/444 total/443 measured/103 QWC groups and LiH 100/99/25 terms; Issue 064 `C(140,5)² = 173,860,251,540,318,784` (log₁₀ 17.2402) vs `C(1400,50)²` (log₁₀ 184.8775) and `log₁₀ 2¹⁵⁶ = 46.9607`; Issue 065 H14–H30 decade labels and exact binomial counts; Issue 088 3-determinant refinement (`−74.9672721209 Ha`, 38.59 µHa above CAS); Issue 089/Fig. 5 convention and 112.97 kWh / 1.13×10¹⁸ kWh arithmetic; Issue 090 backtest denominator no-integer-count check; Issue 114 `5+7+1=13`; Issue 100/134 20-character IDs and chip-set union (4 chips, 1 new); Issue 136 Lindblad T₁/T₂ constants (`T₂,eff ≈ 75.59 µs`, `Tφ ≈ 161.61 µs`); Issue 135 error-budget arithmetic (`L·61·6·2×10⁻³ = 0.732` per layer, crossing ≈1.37, Fig. 6 contour ≈0.63); and Issue 137 `H⊗H`/`S†H` stabilizer conjugation identities. This block needs only the standard library. If `--pdb-dir` supplies `1J9O.pdb` and `2JP1.pdb`, the optional PDB block also recomputes the 7 Å/8 Å contact-turnover maxima/means (75.8389%/72.4594% and 72.9064%/70.943357%).

Wave-8 access limits: H16–H100 energies remain `[UNVERIFIED]`; exact BeH₂ TS geometry/active orbitals, compile-cache contents, exact LiH active orbital identities, full QASM/PUB corpus, IBM calibration history/job records, Lean kernel build/toolchain, full 300-ordinate list, companion [4] QPU/portfolio/STAC attachments, and [38]/[40] locators remain `[UNVERIFIED]`; companion [4] Game Over context is partial only.

## Wave-9 (2026-12-27)

The wave-9 validation, discovery, and public-release round is documented in [audits/20-wave9-validation-discovery.md](../audits/20-wave9-validation-discovery.md). It re-reviewed all 140 prior issue files (no retractions, upgrades, or new merges; Issue 005 downgraded Major→Medium after the post-publication arXiv:2611.29223 proof), promoted 3 new Minor issues (141–143), triaged 46 candidate headings, and applied corrections/addenda including H₂O geometry 0.9572 Å/104.50°, exact `N(10^6)=1,747,146`, Issue 137 two-qubit sign check, and Issue 121/134 locators.

`checks/verify_claims.py` now includes offline `wave9_arithmetic_checks()` covering the H₂O geometry/commit/3-det gaps, the H₂ shot-noise unit arithmetic, selected-edge membership, and kernel-check arithmetic. Optional public-data checks remain as above and were run against local GB1/PDB/ARC copies during the final verification pass.

Wave-9 access limits: Seed IQ internals, private QPU records, full 214-line QEC QASM, full 300/10⁸-prior Riemann data, Lean toolchain build, exact BeH₂ TS geometry, five Figure 33 landscapes, and [38]/[40] locators remain unavailable (`[UNVERIFIED]`). Four red-team API dispatches failed on provider credit/key limits; remaining adjudication was done directly by the orchestrator.

### Public-release checks (2026-12-27)

- `rg -n -i '\bprivate\b'` on public-facing README/metadata/docs leaves no self-visibility claim (technical “private methods/oracle” wording in audit text is intentional).
- An absolute-path scan over the published tree leaves no machine-local root path or named third-party username (approved redacted placeholders only).
- Secret scan (`api[_-]?key|secret|password|token|ghp_|github_pat_|AKIA|-----BEGIN`) finds no credentials; no PDF/extraction/notebook/Lean zip/raw data files are tracked.
- LICENSE, CITATION.cff, codemeta.json, pyproject.toml, README, PROVENANCE.md, THIRD_PARTY_NOTICES.md agree on CC BY 4.0 docs/analysis + MIT code and the current version (0.11.0).
- All relative Markdown links resolve; public repository URL returns HTTP 200 after visibility switch; Zenodo/DOI/GB1/ARC/RCSB links are live as of 2026-12-27.

## Wave-10 (2026-12-27)

The wave-10 validation and discovery round is documented in [audits/21-wave10-validation-discovery.md](../audits/21-wave10-validation-discovery.md). It re-reviewed all 143 prior issue files (no retractions/upgrades/downgrades/new merges), promoted 2 new Minor issues (144–145), and applied corrections/addenda including Issue 008 tag wording, Issue 066 bracket/Appendix wording, Issue 101 severity normalization, Issue 142 nine-lane/four-qubit wording, report-20 Issue 137 sign statement, and check-script smooth-count labels. Wave-9 corrections (H₂O 0.9572 Å/104.50°, exact `N(10^6)=1,747,146`, Issues 141–143) were independently verified; a scout claim that notebook outputs were absent was rejected after direct JSON inspection (37 executed cells with outputs). Version is 0.10.0; final register 145 total files / 143 severity-counted active issues / 21 reports.

## Wave-11 (2026-12-28)

The wave-11 validation and discovery round is documented in [audits/22-wave11-validation-discovery.md](../audits/22-wave11-validation-discovery.md). It revalidated all 145 prior issue files (no retractions, downgrades, upgrades, or new merges) and promoted 4 new validated findings (Issues 146–149: 1 Medium, 3 Minor). Wave-9/10 corrections and Issues 141–145 were confirmed; 12 discovery candidate headings were triaged into 4 promotions, 8 addenda/corrections to Issues 005 (×2), 021, 068, 074, 089, 101, 109, and false positives rejected; Issue 008 was an already-covered duplicate. `checks/verify_claims.py` adds `wave11_arithmetic_checks()` for Issues 005, 074, 089, 146, and 147. Final active register: 4 Critical, 13 Major, 58 Medium, 72 Minor (147 severity-counted active issues), 1 boundary note (148 active files including 001), plus 1 merged duplicate (149 total issue files); 22 detailed reports; version 0.11.0.

Wave-11 access limits: Seed IQ internals, private QPU records, withheld certificates, full QASM/PUB corpus, full Riemann/300-ordinate data, Lean kernel build, exact BeH₂ TS geometry, and [38]/[40] locators remain unavailable (`[UNVERIFIED]`).

## What is not checked

The proprietary Seed IQ operators, internal machine records, withheld certificates, QPU job logs, and unpublished companion manuscripts are unavailable by the authors' choice or access limits. Claims depending on them are marked `[UNVERIFIED]` in the audit reports and are not represented as verified by these checks.
