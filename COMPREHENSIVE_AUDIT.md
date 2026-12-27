# Comprehensive audit — Quantum Cybernesis (Zenodo 22901503)

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27`
**Artifact:** Holt and Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, DOI `10.5281/zenodo.22901503`, 65-page PDF.
**Overall assessment:** **No-go on treating the public deposit as established validation of its headline claims.** This is not a verdict on whether a proprietary Seed IQ technology exists; its methods are withheld and respected ([Issue 001](issues/001.md)). It is a verdict on what the public evidence establishes.

## 1. Bottom line

The deposit combines a legitimate conditional statistics theorem, several reproducible public-data checks, and a verified ARC scorecard aggregate with grand claims that the public record does not support:

- **No AlphaFold evaluation was run**; a fitted additive-plus-pairwise GB1 model's R²≈0.61 is repeatedly attributed to AlphaFold 2/3 and used to claim “Surpassing AlphaFold” ([Issue 002](issues/002.md)).
- **No demonstrated computation beyond classical reach**: the public mathematical/biological objects are small, classically tractable, or closed-form; Figure 14's Yang–Mills sequence is a one-line lattice formula ([Issues 003](issues/003.md), [013](issues/013.md), [019](issues/019.md)).
- **Fault tolerance, arbitrary depth and “no distillation factory” are contradicted by the cited companion [1]**, which reports a 10-operation chain, says depth is bounded by word length, and describes 15-to-1 Litinski magic-state distillation ([Issue 004](issues/004.md)).
- **Headline biology claims do not survive public-data checks**: GB1 mean-fill “floor” false; FWAA inverse design is not returned by the paper's own order-≤3 decomposition (rank 8; top WWLG); KaiB uses wild-type 2QKE plus a quintuple-mutant 5JYT with tag; AdK 12/12 and r=0.984 rely on near-duplicate chains and one open-state outlier ([Issues 006](issues/006.md)–[009](issues/009.md)).
- **The ARC, Yang–Mills, Navier–Stokes, FeMoCo and Table 4 cross-domain claims** either verify only aggregates/closed-form values or rest on unavailable/same-author preprints and unsupported validation framing ([Issues 010](issues/010.md)–[014](issues/014.md), [027](issues/027.md)–[028](issues/028.md)).
- **Architecture/provenance claims** (“zero-communication,” FLP, unique convergence, zero-trust SeedLock, holographic memory, “independent references”) are unsupported or misapplied ([Issues 016](issues/016.md), [017](issues/017.md), [043](issues/043.md)).

## 2. What is actually verified

The audit did not find the paper to be uniformly wrong. Validated non-errors (details in the [register](VALIDATED_ISSUE_REGISTER.md) and [checks](checks/verify_claims.py)):

- **GB1 raw-grid statistics:** 149,361 measured variants + 10,639 mean-filled = 160,000; raw order-1–4 fractions 0.185603/0.429308/0.308366/0.076723; ≥3 share 0.385089; pairwise ceiling 0.614911; 2243/157757 and 29679 dimensions exact. The ANOVA/projection theorem is correct.
- **GB1 public facts:** FWAA is the unique measured maximum (8.76196565571; wild-type 1.0; 8.762×); the pairwise fit does not identify FWAA; residual-error reduction ~70%; Table 19 training counts; 8× sample ratio.
- **Structural biology:** 2QKE six chains; 5JYT 20 NMR models; 94.9% core identity; 9.21045 Å core-98 RMSD; 4AKE–1AKE 7.1307 Å; Table 22 Pearson r=0.98374 (with the outlier caveat).
- **Mathematics/checks:** discrepancy C=1 witness valid, length 12 impossible, 33 prefix states; discrepancy 520→+36.8%; rank-48 exactness/4,096 coefficients/112 linear forms and 1,264 direct additions from AlphaEvolve's factors; Barker merit factors; 2^N/N² arithmetic; Ruzsa base counts and raw ratio; Table 12 scaling arithmetic; Table 17 fractions with the +0.01 Box–Cox shift.
- **ARC aggregates:** public scorecard JSON: 100, 25/25 environments, 183/183 levels, 6,921 actions, 168/183 at 115, mean 112.3474, baseline 17,135, final-five 38 levels/2,008 actions, one run/environment.
- **External references:** most references exist and many numeric details verify (AlphaFold training/inference figures, FastFold/OpenFold numbers, DeepMind docs, OpenAI page, [1] primitive numbers, [5] AF3 SI training schedule, [6]–[10] key sources).
- **Companion consistency:** [1]'s 0.9921/0.0118/22,500/W=−0.500/+0.250 and 156=150+6 qubit counts match main text; Table 12 scaling is arithmetically consistent given its anchor.

## 3. Principal defect clusters

### 3.1 Benchmark framing and provenance
AlphaFold attribution ([002](issues/002.md)); beat-the-average lower bound mislabeled ceiling ([005](issues/005.md)); search-vs-proof overbreadth; AlphaEvolve problem-number/LABS/Dream-RSI provenance ([015](issues/015.md), [033](issues/033.md)); known results omitted ([034](issues/034.md)); Ruzsa constant conflation/known 1.2715/ignored 54,265 set/misread cap ([020](issues/020.md)).

### 3.2 Quantum claims vs companion evidence
Arbitrary depth/no distillation/fault-tolerance contradiction ([004](issues/004.md)); GB1 QPU evidence missing/Table 12 extrapolated ([010](issues/010.md)); ARC quantum involvement contradiction ([011](issues/011.md)); Yang–Mills closed-form values and invalid/conditional companion proof ([013](issues/013.md)); NS same-author validation framing ([014](issues/014.md)); hardware-agnostic overreach ([023](issues/023.md)); resource accounting overclaims ([018](issues/018.md)); “beyond classical reach” unsupported ([003](issues/003.md)).

### 3.3 Molecular biology and inverse design
Mean-fill “floor” false ([006](issues/006.md)); FWAA inverse design contradicted/in-sample ([007](issues/007.md)); KaiB engineered mutant/alignment inconsistencies ([008](issues/008.md)); AdK duplicates/outlier ([009](issues/009.md)); Table 4 invariant gap ([012](issues/012.md)); severity ladder/contact turnover and panels ([026](issues/026.md), [031](issues/031.md)); GB1 split/model/Box–Cox/Table 19 reproducibility ([024](issues/024.md), [025](issues/025.md)); proof/exactness terminology ([022](issues/022.md)); spectral-clustering novelty ([032](issues/032.md)).

### 3.4 Architecture, security and provenance
Zero-communication/FLP/uniqueness ([016](issues/016.md)); SeedLock/epistemic resilience/holographic memory/mitigation conflict ([017](issues/017.md)); active-inference/no-pretraining definitions ([029](issues/029.md), [030](issues/030.md)); same-author “independent validation” framing ([043](issues/043.md)); embedded LLM-directed note ([041](issues/041.md)); rights metadata ([042](issues/042.md)); citation/metadata slips ([038](issues/038.md)–[040](issues/040.md)).

## 4. Severity dashboard

| Severity | Count | Representative issues |
|---|---:|---|
| Critical | 3 | 002, 003, 004 |
| Major | 17 | 005–021 |
| Medium | 14 | 022–034, 043 |
| Minor | 10 | 035–042, 044–045 |
| Scope/boundary note | 1 | 001 |
| **Total** | **45** | |

## 5. Section scorecard

| Pages / section | Verdict |
|---|---|
| 1–9 Abstract, §1, Tables 1–2, Figs. 1–4 | Headline comparisons and “quantum advantage” overstated; some arithmetic verified |
| 10–17 §2–§3 benchmarks/intelligence/AMAC | AlphaFold/AF output misdescribed; zero-communication/FLP overclaims; Active Inference underdefined |
| 18–24 Table 4, ARC, NS, YM, FeMoCo | Table 4 unsourced; ARC aggregates verified but quantum contradiction; YM closed-form; NS same-author; FeMoCo unlocatable |
| 25–35 §4 AlphaEvolve + §5 GFTQC | Ceiling error; Ruzsa/known-context errors; search-proof overbreadth; GFTQC/depth/distillation contradicted |
| 36–49 KaiB/AdK/GB1/inverse/resources/protocol | Public structural/statistical checks partial; engineered mutant/outliers; mean-fill/inverse design contradicted; QPU account extrapolated |
| 50–65 Discussion/FAQ/appendices/references | Architecture/security unverified; minor arithmetic/attribution slips; reference locators incomplete |

## 6. Priority corrections for authors

1. Remove AlphaFold attribution from GB1 and state no AlphaFold run; describe the comparator as additive-plus-pairwise ([002](issues/002.md)).
2. Correct quantum claims: arbitrary depth, no distillation, hardware agnosticism, beyond-classical reach, and GB1/ARC QPU evidence ([003](issues/003.md), [004](issues/004.md), [010](issues/010.md), [011](issues/011.md), [023](issues/023.md)).
3. Correct the beat-the-average ceiling and Ruzsa constants/known bounds ([005](issues/005.md), [020](issues/020.md)).
4. Fix GB1 framing: mean completion conditional; disclose Box–Cox shift; publish split/model/regularizer; remove or redo FWAA inverse-design claim ([006](issues/006.md), [007](issues/007.md), [024](issues/024.md), [025](issues/025.md)).
5. Disclose 5JYT mutations/tag and alignments; fix AdK duplicate/outlier framing; define contact turnover and LNS datasets ([008](issues/008.md), [009](issues/009.md), [026](issues/026.md)).
6. Correct Table 4/Figure 14/companion [3],[36] claims; separate forced vs unforced NS; supply identifiers for [38]/[40] ([012](issues/012.md)–[014](issues/014.md), [028](issues/028.md)).
7. Formalize or remove zero-communication/FLP/convergence/security/holographic-memory claims; reconcile mitigation/post-selection statements ([016](issues/016.md), [017](issues/017.md)).
8. Release public witnesses/certificates and exact inputs/code where doing so does not expose proprietary methods ([021](issues/021.md)).

## 7. Limits

Methods, internal governance, operators, certificates and QPU records are withheld (Issue 001); `[UNVERIFIED]` labels reflect access limits, not proof of falsity. Public web snapshots/API state are dated 2026-12-27. No confidential material, personal inference, or reconstructed proprietary method is included.
