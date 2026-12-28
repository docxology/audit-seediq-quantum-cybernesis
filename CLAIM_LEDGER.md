# Claim ledger — how every claim was analyzed

This is the coverage/index ledger for the complete claim inventory. The full row-level tables (claim ID, page/section, quotation/paraphrase, evidence offered, evidence type, sufficiency verdict, notes) live in the 12 initial reports under [`audits/`](audits/); the wave-2 validation/discovery pass is report 13, the wave-3 validation/discovery pass is report 14, the wave-4 validation/discovery pass is report 15, the wave-5 validation/discovery pass is report 16, and the wave-6 validation/discovery pass is report 17. This ledger maps page ranges, row counts, and the issues they feed.

**Totals:** 65 printed pages covered; 617 claim-row entries across the 12 initial reports (some rows are cross-referenced or repeated across slices, references, companion, math, biology, and CogSec reports; this is not a unique-claim count). Wave-2 [report 13](audits/13-wave2-validation-discovery.md) adds 45 issue-validation verdicts and 30 candidate triages, promoting Issues 046–057. Wave-3 [report 14](audits/14-wave3-validation-discovery.md) re-validates all 57 prior issue files and triages 30 unique candidates (15 promoted as Issues 058–072, 15 merged into existing issues, no severity changes). Wave-4 [report 15](audits/15-wave4-validation-discovery.md) re-validates all 72 prior issue files and triages 32 wave-4 candidate headings (12 promoted as Issues 073–084, 18 merged into existing issues, 0 dropped, 2 held), with one duplicate candidate (W4-VAL4-01) consolidated into 067 and a proposed Issue 049 OCR correction dropped after primary-table verification; no existing severity changes. Wave-5 [report 16](audits/16-wave5-validation-discovery.md) re-validates all 84 prior issue files and triages 54 wave-5 candidate headings (18 promoted as Issues 085–102, 23 merged into existing issues, 10 dropped, 3 held), resolving Issue 024's exact reference-coded min-norm values (0.87392568 baseline A(0), 0.88088781 baseline Y(19); wave-4's 0.87463548 withdrawn); no existing severity changes. Final active register: 4 Critical, 13 Major, 45 Medium, 38 Minor (100 severity-counted active issues), plus 1 boundary note (101 active files) and 1 merged duplicate (102 total issue files). Wave-6 [report 17](audits/17-wave6-validation-discovery.md) re-validates all 102 prior issue files and triages 43 wave-6 candidate headings (14 promoted as Issues 103–116, 27 merged as addenda/corrections, 2 dropped: W6-COMP23-07, W6-CIT-04; 0 held), with no existing issue severity changes; it also supersedes specific wave-5 statements on the H₂O active space (3-orbital CAS(4e,3o) {3,4,5}/frozen {0,1,2}, 9 Sz=0 determinants) and Issues 026, 049, 038, 083, 086–088. Final active register (six-wave): 4 Critical, 13 Major, 49 Medium, 48 Minor (114 severity-counted active issues), plus 1 boundary note (115 active files including 001) and 1 merged duplicate (116 total issue files). No page is unassigned.

## 1. Report-level coverage

| Report | Pages / slice | Claim-row entries | Key issue links |
|---|---:|---:|---|
| [01-claims-pages-01-09.md](audits/01-claims-pages-01-09.md) | 1–9 | 67 | 002, 005, 006, 007, 008, 010 |
| [02-claims-pages-10-17.md](audits/02-claims-pages-10-17.md) | 10–17 | 90 | 002, 006, 009, 015, 016, 029, 033, 035 |
| [03-claims-pages-18-24.md](audits/03-claims-pages-18-24.md) | 18–24 | 54 | 006, 009, 011, 012, 013, 027, 028 |
| [04-claims-pages-25-35.md](audits/04-claims-pages-25-35.md) | 25–35 | 53 | 003, 005, 013, 015, 020, 021, 023 |
| [05-claims-pages-36-49.md](audits/05-claims-pages-36-49.md) | 36–49 | 53 | 003, 006, 007, 008, 009, 010, 018, 019, 021, 022, 024 |
| [06-claims-pages-50-65.md](audits/06-claims-pages-50-65.md) | 50–65 | 63 | 004, 006, 012, 014, 018, 019, 020, 021, 022, 026, 035–040, 044, 045 |
| [07-references-001-021.md](audits/07-references-001-021.md) | References [1]–[21] + uses | 46 | 005, 014, 015, 016, 038, 039, 043 |
| [08-references-022-043.md](audits/08-references-022-043.md) | References [22]–[43] + uses | 28 | 002, 010, 016, 018, 027, 028, 038, 043 |
| [09-companion-dependencies.md](audits/09-companion-dependencies.md) | [1],[2],[3],[4],[36],[38],[40] | 25 | 004, 010, 012, 013, 014, 018, 023, 028 |
| [10-math-verification.md](audits/10-math-verification.md) | Independent formulas/statistics | 44 | 005, 006, 007, 015, 019, 020, 024, 025, 034, 037 |
| [11-biology-verification.md](audits/11-biology-verification.md) | PDB/GB1/biology | 47 | 007, 008, 009, 024, 025, 026, 032 |
| [12-cogsec-architecture-provenance.md](audits/12-cogsec-architecture-provenance.md) | Architecture/security/provenance | 47 | 004, 016, 017, 021, 023, 027, 029, 030, 041, 042, 043 |
| [13-wave2-validation-discovery.md](audits/13-wave2-validation-discovery.md) | All 65 pages + citations/companions/public data | 45 verdicts / 30 candidates | 009–018 recalibration, 027–036 recalibration/merge, 046–057 new |
| [14-wave3-validation-discovery.md](audits/14-wave3-validation-discovery.md) | All 57 prior issue files + citations/companions/supplements/public data | 57 verdicts / 30 candidates | Addenda to 003, 004, 007, 010, 013, 014, 017, 021, 022, 024, 026, 027, 037, 038, 042, 043, 045, 046, 047, 050; 058–072 new |
| [15-wave4-validation-discovery.md](audits/15-wave4-validation-discovery.md) | All 72 prior issue files + companions/supplements/public data/citations/red-team reanalysis | 72 verdicts / 32 candidates | Addenda to 002, 004, 008, 009, 012, 014, 015, 017, 018, 021, 022, 024, 026, 027, 031, 037, 038, 042, 043, 045, 046, 048, 049, 050, 051, 059, 062, 063, 064, 065, 066, 067, 068, 069; 073–084 new |
| [16-wave5-validation-discovery.md](audits/16-wave5-validation-discovery.md) | All 84 prior issue files + companions/supplements/public data/citations/red-team reanalysis | 84 verdicts / 54 candidates | Addenda to 004, 014, 015, 017, 021, 022, 037, 038, 042, 049, 063, 068, 073, 075, 076; 085–102 new |
| [17-wave6-validation-discovery.md](audits/17-wave6-validation-discovery.md) | All 102 prior issue files + companions/supplements/public data/citations/red-team/calibration passes | 102 verdicts / 43 candidates | Addenda/corrections to 004, 006, 008, 013, 014, 017, 020, 021, 022, 023, 026, 028, 033, 034, 038, 042, 044, 049, 050, 058, 059, 062, 063, 066, 067, 068, 070, 075, 076, 083, 086–090, 091, 092, 094, 096, 097, 099, 100, 102; 103–116 new |

## 2. Page-by-page map

| Pages | Content | Detailed claim inventory | Disposition / key issues |
|---|---|---|---|
| 1 | Title, abstract, subtitle | [01](audits/01-claims-pages-01-09.md) | Headline claims overstated: 002, 003, 034, 043, 045 |
| 2–5 | Introduction, architecture summary, Table 1 | [01](audits/01-claims-pages-01-09.md) | 002–005, 015, 033, 034 |
| 6–9 | Fig. 1, Table 2, Fig. 2, GB1/KaiB summary | [01](audits/01-claims-pages-01-09.md) | 002, 006, 007, 008, 010, 022 |
| 10–12 | Benchmarks, scoring, KaiB/AdK/GB1 protocol, math suite | [02](audits/02-claims-pages-10-17.md) | 002, 006, 009, 015, 029, 033, 035 |
| 12–17 | Seed IQ/AMAC, zero-comm, recursive updating, Table 3, Figs. 5–9 | [02](audits/02-claims-pages-10-17.md) | 006, 015, 016, 029, 032, 043 |
| 18 | Fig. 10, Table 4, learning setup | [03](audits/03-claims-pages-18-24.md) | 006, 009, 012, 035, 036 (merged into 012) |
| 19 | Fig. 11, SK48 timing/stall claims | [03](audits/03-claims-pages-18-24.md) | 006, 010, 022, 027 |
| 20–21 | ARC-AGI-3, Fig. 12, Table 5 | [03](audits/03-claims-pages-18-24.md) | 011, 027, 034 |
| 21–22 | §3.7–3.8, Navier–Stokes, Fig. 13 | [03](audits/03-claims-pages-18-24.md) | 014 |
| 22–23 | §3.9 Yang–Mills, Fig. 14 | [03](audits/03-claims-pages-18-24.md) | 013 |
| 23–24 | §3.10 FeMoCo, Fig. 15, §4 opening | [03](audits/03-claims-pages-18-24.md) | 028, 015 |
| 25–28 | AlphaEvolve benchmarks, LABS, Ruzsa, discrepancy, search/proof | [04](audits/04-claims-pages-25-35.md) | 005, 015, 020, 034 |
| 29–35 | §5 GFTQC, Figs. 20–26, Tables 7–8 | [04](audits/04-claims-pages-25-35.md) | 003, 004, 010, 018, 023, 115 |
| 36–39 | §6.1, KaiB blind/ground-state | [05](audits/05-claims-pages-36-49.md) | 008, 022, 032, 051, 054 |
| 39–42 | AdK, severity ladder, GB1 ceiling/prediction | [05](audits/05-claims-pages-36-49.md) | 006, 009, 022, 026 |
| 42–44 | Synthetic fold, inverse design | [05](audits/05-claims-pages-36-49.md) | 007, 019, 049 |
| 45–49 | Resources, Tables 10–12, detailed results, protocol | [05](audits/05-claims-pages-36-49.md) | 010, 018, 021, 024, 055, 057 |
| 50–55 | Cybernetics, SeedLock, Turing example, §18 | [06](audits/06-claims-pages-50-65.md) | 016, 017, 035, 045, 053, 055, 116 |
| 56–59 | Conclusion, scope, FAQ | [06](audits/06-claims-pages-50-65.md) | 002–006, 017, 018, 021–024, 030 |
| 59–63 | Appendices A–F, Tables 15–22 | [06](audits/06-claims-pages-50-65.md) | 008, 009, 022, 026, 037, 040, 044, 056, 057 |
| 64–65 | References | [06](audits/06-claims-pages-50-65.md), [07](audits/07-references-001-021.md), [08](audits/08-references-022-043.md) | 038–040, 043 |

Every substantive claim in each range is tabulated in the linked report; claim-ID schemes are local to each report.

## 3. How to read a claim row

Each report's claim table uses the same evidence model:

- `[OBSERVED]` — directly in the audited PDF or a retrieved primary record/dataset.
- `[DERIVED]` — independent calculation or logical consequence.
- `[INFERENCE]` — calibrated judgment.
- `[UNVERIFIED]` — depends on unavailable material/withheld mechanism; not treated as false.

Sufficiency verdicts: `supported`, `partial`, `overclaim`, `underclaim`, `unsupported`, `contradicted`, `unverified`. Severity in the itemized issues follows [METHODOLOGY.md](METHODOLOGY.md).

## 4. Wave-2 validation and discovery

Report 13 re-read all 45 existing issues against primary sources and public data and added 12 new issue files (046–057), merged Issue 036 into Issue 012, and recalibrated seven Major→Medium and four Medium→Minor. Key wave-2 discoveries include the Table 17 raw-vs-transformed completion-scale defect (025), pairwise-theorem scope overgeneralization (046), dissipative-governance role inversion (047), rank-48 metric substitution (048), Figure 33 cited-landscape non-reproduction (049), the public Lean package mismatch (050), and seven minor figure/example/rounding defects (051–057). See [audits/13-wave2-validation-discovery.md](audits/13-wave2-validation-discovery.md).

## 5. Wave-3 validation and discovery

Report 14 re-read all 57 prior issue files (001–057; 036 is the merged duplicate of 012) against primary page text, companion PDFs, deposited supplements (Zenodo 20680917 notebook and 22226553 Lean package), public data, and external records. No existing issue was retracted or changed severity; several received scope-preserving addenda and wording/arithmetic corrections (notably Issue 024's GB1 solver/rank-deficiency numbers, Issue 021's supplement gaps, Issue 050's vacuous Lean results, and cross-references for new issues). Of 30 unique wave-3 candidates, 15 were promoted as Issues 058–072 and 15 were merged as addenda into existing issues (004, 021, 022, 026, 037, 038, 045, 046, 050; 0 dropped, 0 held), with cross-references added to 003, 007, 010, 013, 014, 017, 027, 042, 043, and 047. New issue severities: 1 Critical (064), 1 Major (062), 6 Medium (058, 059, 060, 065, 066, 067), 7 Minor (061, 063, 068, 069, 070, 071, 072). Final active register: 4 Critical, 11 Major, 28 Medium, 27 Minor, 1 boundary note (71 active files), plus 1 merged duplicate (72 total issue files). See [audits/14-wave3-validation-discovery.md](audits/14-wave3-validation-discovery.md).

## 6. Wave-4 validation and discovery

Report 15 re-read all 72 prior issue files (001–072; 036 is the merged duplicate of 012) against primary page text, companion PDFs, deposited supplements, public data, citation/provenance records, and independent red-team passes. No existing issue was retracted or changed severity; Issues 002, 004, 008, 009, 012, 014, 015, 017, 018, 021, 022, 024, 026, 027, 031, 037, 038, 042, 043, 045, 046, 048, 049, 050, 051, 059, 062, 063, 064, 065, 066, 067, 068, and 069 received scope-preserving addenda and corrections. Of 32 wave-4 candidate headings, 12 were promoted as Issues 073–084 (7 Medium: 073–079; 5 Minor: 080–084), 18 were merged as addenda into existing issues (004, 014, 017, 018, 022, 026, 038, 042, 050, 059, 062, 063, 067, 068; 0 dropped, 2 held: W4-COMP1-10, W4-CIT-02), and one duplicate candidate (W4-VAL4-01) was consolidated into 067. The wave-4 proposed Issue 049 PublicData “OCR misread” correction was checked against the primary table and dropped (original 32/23 values stand; denominator and Szendro-et-al. attribution corrections adopted). Final active register: 4 Critical, 11 Major, 35 Medium, 32 Minor, 1 boundary note (83 active files), plus 1 merged duplicate (84 total issue files). See [audits/15-wave4-validation-discovery.md](audits/15-wave4-validation-discovery.md).

## 7. Wave-5 validation and discovery

Report 16 re-read all 84 prior issue files (001–084; 036 is the merged duplicate of 012) against primary page text, companion PDFs, deposited supplements, public data, citation/provenance records, and independent red-team passes, and calibrated every candidate against the validated register. No existing issue was retracted, downgraded, upgraded, or newly merged; remaining severities are unchanged. Issues 004, 014, 015, 017, 021, 022, 037, 038, 042, 049, 063, 068, 073, 075, and 076 received scope-preserving addenda, and existing locators/values were corrected (including Issue 024's exact reference-coded min-norm values: 0.87392568 baseline A(0) and 0.88088781 baseline Y(19), span 0.87392568–0.88095323 across all 20 references, nullity 488 = 491 missing triple indicators − 3 pair relations). Of 54 wave-5 candidate headings, 18 were promoted as Issues 085–102 (2 Major: 085–086; 10 Medium: 087–096; 6 Minor: 097–102), 23 were merged as addenda into existing issues (including four promoted-minor candidates redirected to existing issues: W5-COMP1-05 → 063, W5-COMP23-04 → 014, W5-SUP-02 → 073, W5-C4-08 → 021), 10 were dropped (W5-D1-01..06, W5-PUB-O1..O4), and 3 were held (W5-CIT-01, W5-CIT-03, W5-D3-LEAD-01). Key wave-5 discoveries include the companion [1] H₂ Hamiltonian/full-weight YY and nuclear-repulsion error (085), truncated active-space references presented as “exact FCI” with reversed CCSD comparison (086), active-space description mismatches (087), classically seeded state-prep angles and a non-spanning trial manifold (088), companion [4] path-count and backtest-count contradictions (089, 090), the companion [36]/[3] zeta-zero certification conflict (091), GFTQC-oracle dependence in the Hodge and BSD “proofs” (092, 093), the “nothing was simulated” contradiction (094), unlabeled standard-normal VaR/ES constants (095), the undefined 7-T magic-state budget (096), and six minor table/calibration/outline defects (097–102). Final active register: 4 Critical, 13 Major, 45 Medium, 38 Minor, 1 boundary note (101 active files), plus 1 merged duplicate (102 total issue files). See [audits/16-wave5-validation-discovery.md](audits/16-wave5-validation-discovery.md).

## 8. Wave-6 validation and discovery

Report 17 re-read all 102 prior issue files (001–102; 036 is the merged duplicate of 012) against primary page text, companion PDFs, deposited supplements, public data, citation/provenance records, and independent red-team passes, and calibrated every candidate against the validated register. No existing issue was retracted, downgraded, upgraded, or newly merged. Issues received scope-preserving addenda and numeric/locator corrections (including H₂O as 3-orbital CAS(4e,3o) {3,4,5}/frozen {0,1,2} with 9 Sz=0 determinants in 086–088, lymphotactin 72.9064% and AdK 21.2422% in 026, and the 68.437% replicate-mean + average-rank reproduction in 049). Of 43 wave-6 candidate headings, 14 were promoted as Issues 103–116 (4 Medium: 103–106; 10 Minor: 107–116), 27 were merged as addenda/corrections into existing issues (including 24 red-team merges, the exact duplicate W6-COMP1QEC-06 folded into W6-CHEM-01/107, and 3 promoted-minor consolidations: W6-COMP4-05 → 089, W6-COMP4-08 → 089, W6-COMP1QEC-08 → 094), 2 were dropped (W6-COMP23-07, W6-CIT-04), and 0 were held. Key wave-6 discoveries include the companion [1] FAQ BeH₂-TS byte-identity/veto contradiction (103), the companion [3] false normalized-Ricci-flow bound (104), scaling-impossible class-wide Navier–Stokes depletion constants and undefined `Sσ` (105), the 3-XOR “NP-complete” family that is in P (106), and ten minor companion/hardware/citation/notation defects (107–116). Final active register: 4 Critical, 13 Major, 49 Medium, 48 Minor (114 severity-counted active issues), 1 boundary note (115 active files including 001), plus 1 merged duplicate (116 total issue files). See [audits/17-wave6-validation-discovery.md](audits/17-wave6-validation-discovery.md).

## 9. Issue ownership and deduplication

Each issue file carries its source audit IDs. Several audit findings map to one issue or vice versa (e.g., beat-the-average appears in A01, A04, A07, A10; mean-fill in A01, A02, A05, A06, A10, A11; KaiB in A01, A02, A06, A11). The [VALIDATED_ISSUE_REGISTER.md](VALIDATED_ISSUE_REGISTER.md) is the normalized, deduplicated severity table; the per-report tables retain raw cross-references.
