# Detailed audit reports

All reports are dated 2026-12-27. Claim inventories use distinct local IDs; findings are normalized into Issues 002–035 and 037–084 (Issue 036 is merged into 012) in the [validated register](../VALIDATED_ISSUE_REGISTER.md).

| Report | Coverage | Claim rows | Findings |
|---|---|---:|---:|
| [01-claims-pages-01-09.md](01-claims-pages-01-09.md) | Abstract, §1, Tables 1–2, Figures 1–4, §2 opening | 67 | 16 |
| [02-claims-pages-10-17.md](02-claims-pages-10-17.md) | §2 benchmarks, §3 intelligence/AMAC, recursive updating, Table 3, Figures 5–9 | 90 | 16 |
| [03-claims-pages-18-24.md](03-claims-pages-18-24.md) | §3.4–3.10: Table 4, learning, ARC, NS, Yang–Mills, FeMoCo | 54 | 12 |
| [04-claims-pages-25-35.md](04-claims-pages-25-35.md) | §4 AlphaEvolve/LABS/Ruzsa/discrepancy/search, §5 GFTQC, §6 opening | 53 | 10 |
| [05-claims-pages-36-49.md](05-claims-pages-36-49.md) | §6.1, KaiB, AdK, severity, GB1, inverse design, resources, protocol | 53 | 10 |
| [06-claims-pages-50-65.md](06-claims-pages-50-65.md) | §17–21, Appendices A–F, references | 63 | 19 |
| [07-references-001-021.md](07-references-001-021.md) | Citation integrity for [1]–[21] and cited facts | 46 | 8 |
| [08-references-022-043.md](08-references-022-043.md) | Citation integrity for [22]–[43] and cited facts | 28 | 4 |
| [09-companion-dependencies.md](09-companion-dependencies.md) | Dependencies on [1],[2],[3],[4],[36],[38],[40] | 25 | 9 |
| [10-math-verification.md](10-math-verification.md) | Independent mathematical/statistical verification | 44 | 7 |
| [11-biology-verification.md](11-biology-verification.md) | Public PDB/GB1 reproduction and biological claims | 47 | 15 |
| [12-cogsec-architecture-provenance.md](12-cogsec-architecture-provenance.md) | CogSec architecture, security, provenance, embedded note | 47 | 16 |
| [13-wave2-validation-discovery.md](13-wave2-validation-discovery.md) | Independent validation of all 45 issues; full-paper discovery across pp.1–65; citations/companions; math/biology/public-data reanalysis | 45 verdicts / 30 candidates | 12 new issues (046–057) |
| [14-wave3-validation-discovery.md](14-wave3-validation-discovery.md) | Independent validation of all 57 prior issue files; full-paper/citation/companion/supplement reanalysis (QASM corpus, Lean package, math/biology/public data) | 57 verdicts / 30 candidates | 15 new issues (058–072) |
| [15-wave4-validation-discovery.md](15-wave4-validation-discovery.md) | Independent validation of all 72 prior issue files; companion/supplement/public-data/citation reanalysis and red-team passes | 72 verdicts / 32 candidates | 12 new issues (073–084) |

Initial claim rows total 617 entries across reports 01–12 (some rows are cross-referenced or repeated in slices; this is not a count of unique claims). Report 13 is a wave-2 validation/discovery pass covering all 45 prior issue files and 30 unique candidates: 12 promoted to Issues 046–057, 14 merged into existing issues, 3 dropped, 1 held `[UNVERIFIED]`; 11 existing issues were recalibrated (7 Major→Medium, 4 Medium→Minor) and Issue 036 was merged into 012. Report 14 is a wave-3 validation/discovery pass covering all 57 prior issue files and 30 unique candidates: 15 promoted to Issues 058–072, 15 merged into existing issues, 0 dropped, 0 held; no existing issue changed severity (scope-preserving addenda and wording/arithmetic corrections only). Report 15 is a wave-4 validation/discovery pass covering all 72 prior issue files and 32 wave-4 candidate headings: 12 promoted to Issues 073–084, 18 merged into existing issues, 0 dropped, 2 held, with one duplicate candidate (W4-VAL4-01) consolidated into 067 and a proposed Issue 049 OCR correction dropped after primary-table verification; no existing issue changed severity (scope-preserving addenda and corrections only). Final active register: 4 Critical, 11 Major, 35 Medium, 32 Minor, 1 boundary note (83 active files), plus 1 merged duplicate (84 total issue files). Full per-claim verdicts and exact quotations are in each report.
