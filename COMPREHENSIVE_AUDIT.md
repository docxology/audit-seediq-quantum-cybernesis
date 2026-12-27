# Comprehensive audit — Quantum Cybernesis (Zenodo 22901503)

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27` (two-wave)
**Artifact:** Holt and Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, DOI `10.5281/zenodo.22901503`, 65-page PDF.
**Overall assessment:** **No-go on treating the public deposit as established validation of its headline claims.** This is not a verdict on whether a proprietary Seed IQ technology exists; its methods are withheld and respected ([Issue 001](issues/001.md)). It is a verdict on what the public evidence establishes. Wave-2 independent validation and discovery ([report 13](audits/13-wave2-validation-discovery.md)) re-reviewed all 45 initial issues, promoted 12 new validated findings (Issues 046–057), merged duplicate 036 into 012, and recalibrated severities; the overall verdict is unchanged.

## 1. Bottom line

The deposit combines a legitimate conditional statistics theorem, several reproducible public-data checks, and a verified ARC scorecard/replay record with grand claims that the public record does not support:

- **No AlphaFold evaluation was run**; a fitted additive-plus-pairwise GB1 model's R²≈0.61 is repeatedly attributed to AlphaFold 2/3 and used to claim “Surpassing AlphaFold” ([Issue 002](issues/002.md)). The paper also overgeneralizes its linear order-≤2 ceiling theorem to “every pairwise method / an entire model class” ([Issue 046](issues/046.md)).
- **No demonstrated computation beyond classical reach**: the public mathematical/biological objects are small, classically tractable, or closed-form; Figure 14's Yang–Mills sequence is a one-line lattice formula ([Issues 003](issues/003.md), [013](issues/013.md), [019](issues/019.md)).
- **Fault tolerance, arbitrary depth and “no distillation factory” are contradicted by the cited companion [1]**, which reports a 10-operation chain, bounded Clifford+T word length, and compile-time 15-to-1 Litinski distillation ([Issue 004](issues/004.md)). The paper also attributes dissipative target stabilization to a companion that uses Lindblad/GKSL only as a substrate-noise model ([Issue 047](issues/047.md)).
- **Headline biology claims do not survive public-data checks**: GB1 mean-fill “floor” false ([006](issues/006.md)); FWAA inverse design not returned by the paper's own order-≤3 decomposition (rank 8; top WWLG) ([007](issues/007.md)); KaiB uses wild-type 2QKE plus a quintuple-mutant 5JYT construct with tag ([008](issues/008.md)); AdK 12/12 and r=0.984 rely on near-duplicate chains and one open-state outlier ([009](issues/009.md)); Table 17 also changes when completion is performed on the reported Box–Cox scale ([025](issues/025.md)); Figure 33's cited β-lactamase 68.4% is not reproducible from Weinreich Table 1 ([049](issues/049.md)).
- **The ARC, Yang–Mills, Navier–Stokes, FeMoCo and Table 4 cross-domain claims** either verify only aggregates/closed-form values or rest on unavailable/same-author preprints and unsupported validation framing ([Issues 010–014](issues/010.md), [027–028](issues/027.md)). ARC replays/recordings now verify aggregates, action traces, frames, and final-five order; the remaining defects are sub-100 levels and “official” wording ([027](issues/027.md)). The public Lean package for [3] lacks the claimed six closed finals and 27-theorem table ([050](issues/050.md)).
- **The rank-48 “surpasses AlphaEvolve / same benchmark objectives” comparison** retains the same 48 multiplications and substitutes a secondary addition-count comparison against direct evaluation of AlphaEvolve's released factors ([048](issues/048.md)).
- **Architecture/provenance claims** (“zero-communication,” FLP, unique convergence, zero-trust SeedLock, holographic memory, “independent references”) are unsupported or misapplied ([Issues 016](issues/016.md), [017](issues/017.md), [043](issues/043.md)).

## 2. What is actually verified

- **GB1 raw-grid statistics:** 149,361 measured variants + 10,639 mean-filled = 160,000; raw order-1–4 fractions 0.185603/0.429308/0.308366/0.076723; ≥3 share 0.385089; pairwise ceiling 0.614911; 2243/157757 and 29679 dimensions exact. The ANOVA/projection theorem is correct conditional on the completed grid and its stated class.
- **GB1 public facts:** FWAA is the unique measured maximum (8.76196565571; wild-type 1.0; 8.762×); the pairwise fit does not identify it; residual-error reduction ~70%; Table 19 training counts/8× ratio; FLIP `sampled` coverage 8,733 rows.
- **Structural biology:** 2QKE six chains; 5JYT 20 NMR models, 106-residue mutant construct; 94.9% core identity (88.9% full alignment); 9.21045 Å core-98 RMSD (9.01008 at 97; 8.57469/8.72111 at two 94-residue conventions); 4AKE–1AKE 7.1307 Å; Table 22 distances reproducible with LID 122–159/NMP 30–67, Pearson r=0.98374, closed-only r=−0.552; FeMoCo 3U7Q composition.
- **Mathematics/checks:** discrepancy C=1 witness valid, length 12 impossible, 33 prefix states; discrepancy 520→+36.8%; rank-48 exactness/4,096 coefficients/112 linear forms/1,264 direct additions from AlphaEvolve factors; Barker merit factors; LABS n=3–27 plotted values match published optima within plot resolution; 2^N/N² arithmetic; Ruzsa U1/U2 counts and bounds (U2 raw ratio 1.2016); Table 12 scaling arithmetic; Table 17 reproduction with raw mean fill + (F+0.01)^−1/2; AlphaEvolve 0.3889526 reproduced from public notebook.
- **ARC aggregates/replays:** public scorecard JSON: 100, 25/25 environments, 183/183 levels, 6,921 actions, 168/183 at 115, mean 112.3474, baseline 17,135, final-five 38 levels/2,008 actions, one run/environment; public recordings verify action/frame traces and final-five order DC22→SK48→S5I5→M0R0→LF52; 7/183 levels below 100.
- **External references:** 41 of 43 references verified with correct identifiers; [38]/[40] unlocatable; numeric details for AlphaFold training/inference, FastFold/OpenFold, DeepMind docs, OpenAI/Anthropic pages, companions [1]–[4],[36] (with noted contradictions), IBM $1.60/QPU-s rate, and IBM Heron package details verified.
- **Companion consistency:** [1] primitive numbers match main; contradictions are depth/distillation/requirements/mitigation; [3]'s public Lean package is missing claimed finals; [36] misrepresents forced vs unforced and Anthropic results.

## 3. Principal defect clusters

### 3.1 Benchmark framing and provenance
AlphaFold attribution ([002](issues/002.md)); pairwise-theorem scope overgeneralization ([046](issues/046.md)); beat-the-average lower bound mislabeled ceiling ([005](issues/005.md)); rank-48 metric substitution ([048](issues/048.md)); search-vs-proof overbreadth/evaluator attribution ([015](issues/015.md)); Dream-RSI qualification and benchmark wording ([033](issues/033.md)); known-results/hinted-baseline framing ([034](issues/034.md)); Ruzsa constant conflation/known bounds ([020](issues/020.md)); Figure 33 landscape non-reproduction ([049](issues/049.md)).

### 3.2 Quantum claims vs companion evidence
Arbitrary depth/no distillation/fault-tolerance contradiction ([004](issues/004.md)); dissipative-governance role inversion ([047](issues/047.md)); GB1 QPU evidence absent/Table 12 scaled with undefined KaiB+KaiC row ([010](issues/010.md)); ARC quantum contradiction ([011](issues/011.md)); Yang–Mills closed-form values/floor/conditional proof ([013](issues/013.md)); NS same-author/misvalidation framing ([014](issues/014.md)); hardware-agnostic overreach ([023](issues/023.md)); resource accounting overclaims and MSA reuse ([018](issues/018.md)); “beyond classical reach” unsupported ([003](issues/003.md)).

### 3.3 Molecular biology and inverse design
Mean-fill “floor” false ([006](issues/006.md)); FWAA inverse design contradicted/in-sample ([007](issues/007.md)); KaiB engineered mutant/tag/alignment inconsistencies ([008](issues/008.md)); AdK duplicates/outlier ([009](issues/009.md)); Table 4 invariant gap ([012](issues/012.md)); contact-turnover definition/panels ([026](issues/026.md)); five uncited landscapes ([031](issues/031.md)); GB1 split/model/solver sensitivity and Table 19 rounding ([024](issues/024.md), [057](issues/057.md)); Box–Cox zero/shift/completion-order ([025](issues/025.md)); proof/exactness terminology ([022](issues/022.md)); clustering contrast definitional ([032](issues/032.md)); figure-label/measure-mix defects ([051](issues/051.md), [052](issues/052.md)).

### 3.4 Architecture, security and provenance
Zero-communication/FLP/uniqueness ([016](issues/016.md)); SeedLock/epistemic resilience/holographic memory ([017](issues/017.md)); active-inference/no-pretraining definitions ([029](issues/029.md), [030](issues/030.md)); same-author “independent validation” framing ([043](issues/043.md)); public Lean package mismatch ([050](issues/050.md)); embedded LLM-directed note ([041](issues/041.md)); rights metadata/entity names ([042](issues/042.md)); reference/metadata slips and supplements ([038](issues/038.md)–[040](issues/040.md)); causal-reasoning overclaim ([053](issues/053.md)); control-bar tautology ([054](issues/054.md)); Turing example underdefined ([055](issues/055.md)); Sphere mislabel ([056](issues/056.md)).

## 4. Severity dashboard

| Severity / status | Count | Representative issues |
|---|---:|---|
| Critical | 3 | 002, 003, 004 |
| Major | 10 | 005, 006, 007, 008, 010, 011, 016, 017, 019, 020 |
| Medium | 22 | 009, 012–015, 018, 021–026, 028, 029, 031, 033, 043, 046–050 |
| Minor | 20 | 027, 030, 032, 034, 035, 037–042, 044, 045, 051–057 |
| Scope/boundary note | 1 | 001 |
| Merged duplicate | 1 | 036 → 012 |
| **Total issue files** | **57** | 56 active + 1 merged |

## 5. Section scorecard

| Pages / section | Verdict |
|---|---|
| 1–9 Abstract, §1, Tables 1–2, Figs. 1–4 | Headline comparisons and “quantum advantage” overstated; pairwise-theorem scope overgeneralized; some arithmetic verified |
| 10–17 §2–§3 benchmarks/intelligence/AMAC | AlphaFold/AF output misdescribed; zero-communication/FLP overclaims; Active Inference underdefined |
| 18–24 Table 4, ARC, NS, YM, FeMoCo | Table 4 unsourced; ARC aggregates/replays verified but quantum contradiction; YM closed-form; NS same-author; FeMoCo unlocatable; public Lean lacks finals |
| 25–35 §4 AlphaEvolve + §5 GFTQC | Ceiling error; Ruzsa/known-context errors; rain-48 metric substitution; GFTQC/depth/distillation/dissipative attribution contradicted |
| 36–49 KaiB/AdK/GB1/inverse/resources/protocol | Public structural/statistical checks partial; engineered mutant/outliers; mean-fill/completion-scale/inverse design contradicted; QPU account extrapolated; Fig. 33 cited values fail reproduction |
| 50–65 Discussion/FAQ/appendices/references | Architecture/security unverified; minor arithmetic/attribution/rounding slips; reference locators incomplete; Turing/Sphere/control minor defects |

## 6. Priority corrections for authors

1. Remove AlphaFold attribution and qualify the pairwise theorem to the linear additive-plus-pairwise class ([002](issues/002.md), [046](issues/046.md)).
2. Correct quantum claims: arbitrary depth, no distillation, dissipative governance attribution, hardware agnosticism, beyond-classical reach, and GB1/ARC QPU evidence ([003](issues/003.md), [004](issues/004.md), [010](issues/010.md), [011](issues/011.md), [023](issues/023.md), [047](issues/047.md)).
3. Correct the beat-the-average ceiling, Ruzsa constants/known bounds, and rank-48 “surpasses” framing ([005](issues/005.md), [020](issues/020.md), [048](issues/048.md)).
4. Fix GB1 framing: mean completion conditional; Box–Cox completion order/shift; disclose split/model/regularizer; remove or redo FWAA inverse-design claim ([006](issues/006.md), [007](issues/007.md), [024](issues/024.md), [025](issues/025.md)).
5. Disclose 5JYT mutations/tag/alignments; fix AdK duplicate/outlier framing; define contact turnover and LNS datasets; fix Figure 33 denominator/transforms and cite all landscapes ([008](issues/008.md), [009](issues/009.md), [026](issues/026.md), [031](issues/031.md), [049](issues/049.md)).
6. Release the claimed Lean finals/certificates or correct [3]/[36]; separate forced vs unforced NS; supply identifiers for [38]/[40] ([012](issues/012.md)–[014](issues/014.md), [028](issues/028.md), [050](issues/050.md)).
7. Formalize or remove zero-communication/FLP/convergence/security/holographic-memory claims; reconcile mitigation/post-selection statements ([016](issues/016.md), [017](issues/017.md)).
8. Release public witnesses/certificates and exact inputs/code where doing so does not expose proprietary methods ([021](issues/021.md)); fix figure labels/control bars/photo credit/rounding ([027](issues/027.md), [040](issues/040.md)–[045](issues/045.md), [051](issues/051.md)–[057](issues/057.md)).

## 7. Limits

Methods, internal governance, operators, certificates, splits, and QPU records are withheld (Issue 001); `[UNVERIFIED]` labels reflect access limits, not proof of falsity. Public supplements exist for [1] and [3] but are unlinked; [3]'s public Lean package lacks the claimed finals; [38]/[40] remain unlocatable. Public web snapshots/API state/replays are dated 2026-12-27. No confidential material, personal inference, or reconstructed proprietary method is included.
