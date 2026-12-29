# Changelog

All notable changes to `audit-seediq-quantum-cybernesis` are documented here.

## [Unreleased]

## [2026.12.29] (planned)

### Added

- Document the audit method, evidence labels and correction trail in a reproducible methods note.

### Changed

- Use calendar versions in the form `YYYY.MM.DD`, with an optional same-day revision. Earlier release identifiers remain unchanged.

## [0.11.0] - 2026-12-28

### Added

- Wave-11 independent validation and discovery report (`audits/22-wave11-validation-discovery.md`); 4 new issue files (146–149): 1 Medium (146) and 3 Minor (147–149) — companion [1] incompatible CCSD(T) “gold band” thresholds (146), Ross–Selinger/Selinger 2015 T-count attribution and oracle condition (147), companion [36] Figure 4 caption/panel mismatch (148), and companion [3] grep-verifiable negative-space/`PROOF_CERTIFICATE` claim false as stated (149, calibrated Minor).
- Wave-11 addenda/corrections to Issues 005, 021, 068, 074, 089, 101, 109, 143, 144; Issue 008 confirmed already covered.

### Changed

- All 145 prior issues revalidated; no retractions, upgrades, downgrades, or new merges. Wave-9/10 corrections and Issues 141–145 confirmed. Final register: 149 total files (148 active incl. 001), 147 severity-counted active issues (4 Critical, 13 Major, 58 Medium, 72 Minor), 1 merged duplicate, 22 detailed reports.
- Discovery candidates triaged: 4 promoted (146–149), remainder merged as addenda/context/non-promoted; false positives rejected (notebook-output absence, binomial glyph, Barker-11, Fig. 4 [36] quadrant, duplicate/context leads).
- Version 0.11.0.

## [0.10.0] - 2026-12-27

### Added

- Wave-10 independent validation and discovery report (`audits/21-wave10-validation-discovery.md`); 2 new Minor issue files (144–145): companion [2] QPE reach-map contradiction and companion [3] Appendix C QASM shared-register correction coupling.
- Wave-10 addenda to Issues 066, 082, 106, 135, 143; independent verification of wave-9 corrections.

### Changed

- All 143 prior issues revalidated; no retractions, upgrades, downgrades, or new merges. Final register: 145 total files (144 active incl. 001), 143 severity-counted active issues (4 Critical, 13 Major, 57 Medium, 69 Minor), 1 merged duplicate, 21 detailed reports.
- Corrected wave-9 artifacts: report-20 Issue 137 two-qubit sign statement, Issue 066 bracket/Appendix ambiguity, Issue 142 wording, Issue 101 severity header, Issue 008 5JYT tag wording, check-script smooth-count labels. Rejected a false notebook-output-absence scout claim after direct JSON inspection (37 executed cells with outputs).
- Version 0.10.0.

## [0.9.0] - 2026-12-27

### Added

- Wave-9 independent validation and discovery report (`audits/20-wave9-validation-discovery.md`) and public-release provenance/licensing documentation (`PROVENANCE.md`, `THIRD_PARTY_NOTICES.md`); 3 new issue files (141–143, all Minor): H₂ shot-budget unit conflict, non-register selected coupling edges, and Lean/companion kernel-check overstatement.
- Public-release sections and metadata: README, METHODOLOGY, LICENSE (CC BY 4.0 docs + full MIT code text), CITATION.cff, codemeta.json, pyproject.toml, sources/public-data.md, docs index/verification; version 0.9.0.
- Public-release readiness audit (W9-PUBREL-01–09) and `.gitignore` hardening; machine-local path/username redactions.

### Changed

- All 140 prior issues revalidated; no retractions, upgrades, or new merges; **Issue 005 downgraded Major→Medium** after the post-publication Zaytsev–Bellec proof (arXiv:2611.29223). Final register: 143 total files (142 active incl. 001), 141 severity-counted active issues (4 Critical, 13 Major, 57 Medium, 67 Minor), 1 merged duplicate, 20 detailed reports.
- Corrections/addenda: H₂O geometry corrected to 0.9572 Å/104.50° (CAS match 0.180 µHa; full FCI −75.012413103; CCSD−FCI 0.116298 mHa; 3-det gap 38.610 µHa); exact `N(10^6)=1,747,146`; Issue 137 two-qubit sign check; Issue 121/134 locators; Issue 049 10-face/drop-one-locus reproduced; Notebook/Table/Lean/citation corrections across Issues 013, 017, 021, 022, 037, 038, 042, 049, 050, 058–064, 066, 073, 076, 078, 079, 081, 085–088, 092, 106, 107, 109–111, 113, 114, 119, 121, 131, 134, 137.
- Repository visibility changed to public; no PDFs/extractions or secrets included.

## [0.8.0] - 2026-12-27

### Added

- Wave-8 independent validation and discovery report (`audits/19-wave8-validation-discovery.md`) and wave-8 severity calibration; 9 new issue files (132–140): 1 Medium (132), 8 Minor (133–140); wave-8 findings: companion [1] compile-cache vs “no cached Clifford+T word” contradiction (132, Medium); §13.2 H₂ spin-parity sign (133); §16.2 LiH added one new chip not three (134); §13.12 error-budget crossing L≈1.37 not L∼50 (135); §13.7 Lindblad T₂ double-count (136); §13.9/Table 19 stabilizer/heralding algebra and Y gate order (137); contradictory admissibility-gate evaluation timing (138); H₂-specific universal gate spec/undefined observables (139); companion [4] unsupported “industry-standard 10⁻¹²” booking precision (140).

### Changed

- All 131 prior issues revalidated, no retractions/downgrades/upgrades or new merges; 55 candidate headings triaged (9 promoted 132–140, 32 merged, 14 dropped, 0 held); wave-8 addenda/corrections applied to existing issues (003, 004, 008, 009, 010, 012, 013, 014, 017, 018, 021, 022, 024, 026, 029, 034, 035, 037, 038, 040, 046, 049, 050, 058, 060, 062, 063, 064, 065, 067, 068, 075, 076, 081, 085, 086, 087, 088, 089, 090, 093, 100, 106, 107, 113, 114, 121, 123, 131); active register now 138 severity-counted (4 Critical, 14 Major, 56 Medium, 64 Minor) + boundary 001 (139 active files) + merged 036 (140 total); 19 detailed reports; corrected wave-7 report 18/top-doc statements and errata to reports 17/18 (Issue 034 4/2/32/33 counts, 026 7 Å not printed, 038 29 URI annotations, 046 attribution, 064 H10 formula, 065 printed decade labels, 087 H₂O 5-orbital/LiH π and withdrawal of the 252-term claim, 089 convention/Fig. 5, 114 13 composition, 106 §14 Conclusion).

## [0.7.0] - 2026-12-27

### Added

- Wave-7 independent validation and discovery report (`audits/18-wave7-validation-discovery.md`) and wave-7 calibration; 15 new issue files (117–131): 1 Major (117), 6 Medium (118–123), 8 Minor (124–131); wave-7 findings: H14 STO-6G below exact FCI 77.577 µHa (117, Major); BeH₂ TS rank-5 spin-sector incompatibility (118); Table 16 lane-edge calibration vs chip medians/run values (119); IBM 2029 roadmap d=25 mischaracterization vs qLDPC Starling (120); Lemma 9.3 false depletion/interpolation (121); Theorem 2.2 oracle interface ε→0/certificate mismatch (122); governed W/F vs QPU Bell readouts (123); four-correlator witness/2/3 threshold (124); grid ceiling 9.036 vs 11.54–12.35 (125); phase-blind overgeneralization (126); Levinson attribution (127); Montgomery theorem scope (128); Table 9 cardinality/gap scaling (129); uncited/inconsistent NISQ baselines (130); empty §19 manifest/literal-table provenance (131).

### Changed

- All 116 prior issues revalidated, no retractions/severity changes; 48 candidate headings triaged (15 promoted, 32 merged incl. duplicate pairs, 1 dropped W7-PRIOR-02); wave-7 corrections/addenda applied to existing issues (003, 004, 007, 008, 011, 013, 014, 015, 016, 017, 018, 019, 021, 022, 024, 026, 027, 028, 029, 031, 033, 034, 038, 042, 043, 044, 049, 050, 052, 058, 059, 062, 063, 064, 065, 066, 067, 068, 070, 073, 074, 075, 076, 082, 083, 085–089, 091–097, 099, 100, 103–106, 107, 109–111, 113–115); active register now 129 severity-counted (4 Critical, 14 Major, 55 Medium, 56 Minor) + boundary 001 (130 active files) + merged 036 (131 total); 18 detailed reports; corrected wave-6 report 17/top-doc statements (E. coli median+log, 026 mean/metric, 034 prefix count, 044 v₂ wording, 049, 050, 091, 097, 107, 113); wave-7 checks added to `checks/verify_claims.py`.

## [0.6.0] - 2026-12-27

### Added

- Wave-6 independent validation and discovery report (`audits/17-wave6-validation-discovery.md`) and six-wave severity-calibration disposition.
- 14 validated new issue files (103–116): 4 Medium (103–106) and 10 Minor (107–116).
- Wave-6 findings: companion [1] FAQ BeH₂-TS byte-identity/veto contradiction (103), LiH correlation 5× inversion (108), §16 comparison citations/H₂ scope (109), Quantinuum H₂-2 uncertainty/version (110), §18 hardware description/Table 28 (111), H₂O depth 131 vs 133 (107); companion [3] false normalized-Ricci-flow bound (104), scaling-impossible NS depletion constants (105), 3-XOR NP-family (106); companion [36] Theorem 11.1 ladder (112); companion [4] FRTB-IMA ES matrix (113), validation counts (114); main-paper teleportation notation (115) and §17 wording (116).
- Wave-6 corrections/addenda to existing issues: H₂O is 3-orbital CAS(4e,3o) in 086–088; Issue 026/049 exact analyses; 022 variance ~17 orders; 013 endpoint 2.32×10⁻¹⁰; 020 locators; 028 0.5 nHa; 038 hyperlinks/[42]/[2]/[3]; 050 counts/axiom footprint; 067/083/085–088; 090 expected breach 5.0; 094 locator; 099 three-chip; 021 40×20-char IDs; 044 raw PDB conformers; 075 STAC/Game Over; 102 bookmark titles; plus 004/006/008/014/017/022/023/033/034/042/058/059/062/063/066/068/070/076/089/091/092/096/097/100 etc.

### Changed

- Independent re-validation of all 102 prior issue files: no retractions and no severity changes; 43 candidates triaged (14 promoted, 27 merged/redirected, 2 dropped, 0 held).
- Active register now 114 severity-counted active issues (4 Critical, 13 Major, 49 Medium, 48 Minor) plus 1 boundary note (115 active files) and 1 merged duplicate (116 total files); 17 detailed reports.
- Corrected outdated wave-5 report/register/top-doc statements (H₂O active-space, Issue 026, 049, 083/090/102 and counts).

## [0.5.0] - 2026-12-27

### Added

- Wave-5 independent validation and discovery report (`audits/16-wave5-validation-discovery.md`).
- 18 validated new issue files (085–102): 2 Major (085–086), 10 Medium (087–096), and 6 Minor (097–102).
- Wave-5 findings covering companion [1]’s H₂ Hamiltonian/full-weight YY term and electronic-only energy convention, truncated active-space “exact FCI” references and reversed CCSD comparison, active-space description contradictions, classically seeded state-prep/trial-manifold overclaim, “Nothing was simulated” contradiction, Table 20 Pauli-term counts, ~100× memory-lifetime claim, readout-calibration conflicts, and audit-ledger/metadata slips; companion [4]’s path-count contradiction, unreconciled backtest counts/caption, unlabeled N(0,1) VaR/ES constants, undefined 7-T magic-state budget, and FRTB PLA misstatement; companion [36]’s 10⁸-zero/5.3×10⁻²⁴ certification conflict with [3]’s public record and companion [3]’s GFTQC-oracle Hodge/BSD arguments; and the main PDF outline omission/mis-nesting.

### Changed

- Independent re-validation of all 84 prior issue files: no retractions and no severity changes; 54 candidates triaged (18 promoted to 085–102, 23 merged as addenda/corrections including 4 promoted minors redirected to 063/014/073/021, 10 dropped, 3 held).
- Corrected Issue 024 GB1 values: converged reference-coded min-norm 0.87392568 (A(0))/0.88088781 (Y(19)), baseline span 0.87392568–0.88095323 across 20 references; nullity 488 = 491 training-missing triple indicators − 3 linear relations from the missing pair categories (A,D),(D,D),(T,D). Withdrew wave-4’s 0.87463548 and wave-5 PublicData’s 0.87398288/0.88088681.
- Wave-5 addenda/corrections applied to existing issues including 002, 003, 004, 005, 006, 008, 010, 013, 014, 015, 017, 018, 019, 020, 021, 022, 024, 026, 027, 031, 037, 038, 042, 043, 045, 046, 047, 049, 050, 059, 060, 061, 062, 063, 067, 068, 073, 075, 076, 077, 079, 082, 083, and 084.
- Corrected historical wave-4 report statements on Issue 024 and wave-5 coverage per the wave-5 severity calibration; no existing severity changed.
- Active register now 100 severity-counted active issues (4 Critical, 13 Major, 45 Medium, 38 Minor) plus 1 boundary note (101 active files) and 1 merged duplicate (102 files total); 16 detailed reports.
- README and comprehensive audit updated for the five-wave audit, 102 issue files, 16 detailed reports, and wave-5 chemistry/companion findings.

## [0.4.0] - 2026-12-27

### Added

- Wave-4 independent validation and discovery report (`audits/15-wave4-validation-discovery.md`).
- 12 validated new issue files (073–084): 7 Medium (073–079) and 5 Minor (080–084).
- Wave-4 findings covering companion [1]’s inverted Google Willow suppression direction, vetoed-term exclusion vs byte-identical energies, QEC d=5 3-trial headline and d=1 row mixing, Table 9 `F_register` mean misprint, per-fold shot budgets; companion [4] 19,412 opt/s throughput/energy/audit conflict; the public d=3 QASM’s 4 syndrome bits and 9+4 structure; companion [3]’s Hilbert–Pólya arithmetic ladder, invalid P≠NP proof-complexity bridge, Table 2 vs Appendix A QPU-time/cost/scaling contradictions, and non-reproducible Hardy-Z residuals; and companion [36]’s phenomenological She–Leveque fit treated as certified regularity evidence.

### Changed

- Independent re-validation of all 72 prior issue files: no retractions and no severity changes; 18 candidates merged as addenda/corrections, 2 held, and duplicate W4-VAL4-01 folded into the 067 cluster.
- Wave-4 addenda/corrections applied to existing issues including 002, 004 (Litinski 15-to-1 arithmetic; §13.12 and third four-requirement contradiction), 009, 012, 014, 015, 017, 018 (wall times, cost caps, heaviest-by-T), 021, 022 (zero-padded H10 MRCI+Q), 024 (exact reference-coded min-norm), 026, 027 (SK48 381 non-reset action records), 031, 037, 038, 042, 043, 045, 046, 048, 049 (interaction-variance denominator and Szendro et al. 2013 attribution), 050, 051, 059 (varying thresholds), 062 (RY sign), 063, 064, 065, 066, 067 (Table 17 −1.402955 Ha; “different days” correction), and 068.
- Dropped the wave-4 PublicData “OCR misread” correction to Issue 049: primary scan of Science 312 p.112 Table 1 confirms TEM-20 32/rank 6 and tenth-row “None” 23/rank 7, and the original 0.12451/0.25729 values reproduce; retracted the false “§22 does not exist” allegation in 063; held W4-COMP1-10 (cache wording), W4-CIT-02 (vendor-site drift), and W4-VAL-03 (Table 4 Ising observation).
- Active register now 82 severity-counted active issues (4 Critical, 11 Major, 35 Medium, 32 Minor) plus 1 boundary note (83 active files) and 1 merged duplicate (84 files total); 15 detailed reports.
- README and comprehensive audit updated for the four-wave audit, 84 issue files, 15 detailed reports, and wave-4 top findings.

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

- Initial audit of *Quantum Cybernesis* (Zenodo 22901503): 65-page claim inventory, companion/citation checks, math and biology checks, CogSec/architecture review, itemized issues, validated register, and offline verification checks.
