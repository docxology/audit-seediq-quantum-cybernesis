# Audit 03 — Claims audit, main paper pages 18–24

**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503.
**Slice:** printed pages 18–24 = §3.4 end (Figure 10, Table 4), §3.5, §3.6, §3.7, §3.8, §3.9, §3.10 (Figure 15), and the opening of §4 through page 24 (Figure 15, Table 5, Figures 10–15).
**Audit ID / prefix:** `audit-seediq-quantum-cybernesis-2026-12-27` / `A03-`.
**Date:** 2026-12-27.

---

## 1. Scope and methods

### 1.1 Scope and source materials

This report covers every substantive claim on pages 18–24:

- **p. 18** — Figure 10 (adenylate kinase six-structure coordinate), Table 4 (five invariant-recovery rows and caption), opening of §3.5 (GB1 learning experiment).
- **p. 19** — Figure 11 (GB1 learning curves; SK48 implementation profile), §3.5 KaiB stability/admission claim, stall-recovery claims.
- **pp. 20–21** — §3.6 ARC-AGI-3 claims, Figures/Table 5 (final five games), evaluation protocol, quantum-involvement claims.
- **pp. 21–22** — §3.7 cross-domain architecture summary, §3.8 Navier–Stokes claims and Figure 13.
- **pp. 22–23** — §3.9 Yang–Mills claims and Figure 14.
- **pp. 23–24** — §3.10 FeMoCo claims and Figure 15; opening paragraphs of §4 on AlphaEvolve through the bottom of page 24.

Source files used (machine-local, read-only):

- Main paper: `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/source-layout.txt` and per-page files `pages/page-18.txt` … `page-24.txt`, plus pages 16–17 and 53–54 and Appendix C for internal context.
- Companions: `companions/zenodo-20585365.layout.txt` ([1]), `zenodo-22134167.layout.txt` ([2]), `zenodo-22179463.layout.txt` ([3]), `zenodo-22776953.layout.txt` ([36]) and their `.info.txt` metadata.
- ARC scorecard snapshot: `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/arc-scorecard.json` (and saved scorecard HTML/JS chunks for replay-link structure).
- GB1 dataset: `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/data/gb1/four_mutations_full_data.csv` and `FLIP-README.md`.
- PDB files: `/Volumes/GitVault/Local/tmp/audit-seediq-qc-20261227/pdb/{3U7Q,4AKE,1AKE,1ANK,1E4V,1E4Y,2ECK}.pdb`.
- AlphaEvolve white paper: `arxiv/alphaevolve.txt` ([6]).

**Proprietary boundary.** The authors withhold Seed IQ methods; this audit does not request or reconstruct them. Claims whose truth depends on those undisclosed methods are marked `[UNVERIFIED]`, not false.

### 1.2 CogSecSkills methods applied

- `critical_review.claim_evidence_audit` — claim inventory and claim-to-evidence binding for every substantive assertion in the slice.
- `critical_review.citation_integrity_review` — content match against companions [3], [36], [39], [21] scorecard, and [6]; identifier checks for [21], [38], [40].
- `critical_review.logical_coherence_review` — internal consistency of ARC quantum-involvement statements, Table 4 counting, YM floor vs. companion theorem, Table 4 vs. companion numeric discrepancy.
- `critical_review.reproducibility_assessment` — Table 4 data/method omissions; GB1 split and model reproducibility; YM eight-value reconstruction from closed form; FeMoCo [38] unavailability.
- `critical_review.statistical_validity_review` — ARC mean/level-score distribution and human-baseline comparisons; GB1 counts, R² values, and 8× comparison; NS ratio arithmetic.
- `critical_review.measurement_validity_review` — whether "computed gap", "quantum computation supplies the refinement sequence", "eigenvalue variance", and "0.000 µHa agreement" measure/establish what is claimed.
- `critical_review.red_team_review` — adversarial checking of each candidate finding, rejection of rounding-only discrepancies, and separation of `[UNVERIFIED]` proprietary dependence from error.
- `research_methods.evidence_grading` — `[OBSERVED]`, `[DERIVED]`, `[INFERENCE]`, `[UNVERIFIED]`.
- `cognitive_security.source_credibility_evaluation` and `osint_integrity.claim_provenance_verification` — provenance of the ARC scorecard, AIX local records, companion depositions, and reference identifiers.

### 1.3 Independent checks performed

- Parsed and summed `arc-scorecard.json` (`jq` + Python): environment/level/action totals, all 183 level scores against the documented `min(115, 100·(baseline/actions)^2)` formula, mean per-level score, count of levels at the 115 cap, count of levels below 100, one-run-per-environment check, and the five Table 5 rows and sums.
- Recomputed Pearson correlation from the six rows of Table 22; recomputed `(2π/3)^2`, the eight YM finite-lattice values, the limit-minus-final difference, the floor/limit ratio, NS attribution ratio, GB1 row count and split counts.
- Checked PDB headers/JRNL records for 3U7Q and the six adenylate kinase structures; checked the 3U7Q ICS (FeMo-co) atom composition.
- Searched all supplied companion texts and the full main-paper text for each claimed numeric value, citation, and supporting table.

---

## 2. Claim inventory

Legend: `[O]` = `[OBSERVED]`, `[D]` = `[DERIVED]`, `[I]` = `[INFERENCE]`, `[U]` = `[UNVERIFIED]`. Sufficiency verdicts are the audit's judgment after red-teaming.

### 2.1 Page 18 — Figure 10, Table 4, §3.5 opening

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C01 | p.18 Fig. 10; pp.62–63 Table 22 | AdK six-structure coordinate correlates with independent LID–NMP separation at **r = 0.9837** (Fig. 10 annotation: 0.984); distance span **36.7 → 20.9 Å**; saved records plotted. | Fig. 10; Table 22; PDB structures [30,31]; `[D]/[O]` | partial | Table 22 values (coords `[0.923,-0.027,-0.138,-0.171,-0.218,-0.229]`, distances `[36.66,21.06,20.91,21.04,21.15,21.45]`) give Pearson **r = 0.98373955** — exact match to 0.9837; max/min 36.66/20.91 match 36.7/20.9. PDB files exist with matching titles/JRNL. Did not independently recompute the six LID–NMP distances from coordinates; method for coordinate withheld. |
| A03-C02 | p.18 Fig. 10; §10 | Blind conformational test recovers open–closed axis in **12/12** cases; caption calls it "twelve-chain blind assignment". | Fig. 10; Table 13; Fig. 36; Table 22 caption; `[U]` (method) | unverified | Internally repeated in Tables 13/22 and Fig. 36; 12 chains = 2 chains × 6 PDBs, so count is structurally plausible. Labels/procedure are not public; cannot independently verify the 12/12 assignments. |
| A03-C03 | p.18 Fig. 10 caption | "Six-structure coordinate test and twelve-chain blind assignment are separate measurements." | Fig. 10 caption; Table 22 caption; §10; `[O]` | supported | Explicitly kept separate; no conflation found in text. |
| A03-C04 | p.18 Fig. 10; Table 22 | Six deposited AdK structures: **4AKE open; 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK closed**; five closed structures. | PDB files [30,31]; Table 22; `[O]` | supported | PDB headers verified for all six; each has chains A/B (12 chains). 1E4V/1E4Y are gly-loop mutants; 2ECK is ADP/AMP complex; open/closed assignments are from Table 22, not independently re-derived here. |
| A03-C05 | p.18 Table 4 row 1 | "Quantum chemistry — exact energies of small hydrogen rings — recovered **c = 1.0002** — central charge c = 1, free-Dirac CFT." | Table 4 only; `[U]/[D]` | partial | Target c=1 is standard; recovered 1.0002 differs by 0.0002 (0.02%). No ring sizes, basis, boundary conditions, data, derivation, or citation; not in companions [1]–[3] (companion [2] is linear H2–H100 chains, no rings/CFT). Cannot check derivation. |
| A03-C06 | p.18 Table 4 row 2 | "Critical spin systems — transverse-field Ising chain — **c = 0.5103** — central charge c = 1/2, Ising CFT." | Table 4 only; `[U]/[D]` | partial | Target c=1/2 standard; recovered 0.5103 is 2.1% above 0.5. No chain length, critical coupling, tuning/finite-size method, data, or citation. Not in companions. |
| A03-C07 | p.18 Table 4 row 3 | "Nonlinear dynamics — where a one-dimensional map settles — **δ = 4.66920160872** — Feigenbaum constant." | Table 4 only; `[U]/[D]` | partial | True Feigenbaum δ = 4.669201609102990…; printed value differs by 3.83×10⁻¹⁰ (consistent with a high-precision estimate). No map (logistic/sine?), control parameter, period-doubling extraction, data, or citation; "where a one-dimensional map settles" does not identify a system. |
| A03-C08 | p.18 Table 4 row 4 | "Spectral statistics — exact levels of a spin chain — **<r> = 0.5306** — GOE level-spacing ratio (0.5307)." | Table 4 only; `[U]/[D]` | partial | Measured 0.5306 matches the 0.5307 benchmark to 1×10⁻⁴. 0.5307 is the fitted large-N GOE value in Atas et al. (2013); the analytic Wigner-surmise value is 4−2√3 ≈ 0.53590. No chain, size, unfolding, or citation; reference convention unstated. |
| A03-C09 | p.18 Table 4 row 5 | "Pure mathematics — the Riemann ζ zeros — **<r̃> = 0.6166** — GUE class, Montgomery–Odlyzko." | Table 4 only; [3] Appendix A; `[U]/[D]` | partial | Qualitative GUE class is supported by [3]'s 300-zero spacing histogram (L1=0.0489 vs β=2; first 100: 0.0676 vs 0.1297 from GOE), but [3] Appendix A gives **hr̃i = 0.6168**, against GUE value **0.5995** — main's 0.6166 disagrees with companion; no sample size, definition of r̃, or numeric GUE reference in main; Montgomery–Odlyzko not in main bibliography. |
| A03-C10 | p.18 Table 4 caption | "One system, **four fields** sharing no physics"; "each invariant derived from exact data with the governing law withheld"; "Values are as committed; the established reference is named alongside, so each row is independently checkable." | Table 4; `[O]/[I]` | overclaim | Table has **five** domain rows (the four physics rows plus Pure mathematics); "four fields" is a count mismatch/ambiguity. "Exact data" and "independently checkable" are not established: no data/system/method supplied for any row, no citation any row, and no public derivation for rows 1–4 (see A03-F02–F04). |
| A03-C11 | p.18 §3.5 opening | Seed IQ learns within the investigation; agents update scientific world models from observations, action consequences, committed computations; retained result changes next determination "without rebuilding a pretrained neural network"; learning quality visible in information/evidence/time/stability. | Conceptual description; `[U]/[I]` | unverified | Architectural/process claim depending on withheld Seed IQ implementation; not independently testable. No contradiction found with other statements. |
| A03-C12 | p.18 §3.5 | With **14,936** measured variants (10%), higher-order predictor R² = **0.666193**; pairwise comparator reaches **0.607403** with **119,489** variants (80%); better held-out prediction with **eight times fewer** measurements; higher-order R² rises to **0.877903** at 80%; pairwise curve levels off near 0.61; results in Table 19; headline split in Table 18; predictor fitting distinct from pretraining. | Table 18, Table 19, public GB1 CSV; `[O]/[D]` | supported | CSV has 149,361 data rows; `round(149,361·f)` gives exactly 1,493/2,987/7,468/14,936/37,340/74,680/119,489 for Table 19's seven fractions. 119,489/14,936 = **8.00007**. Table 19 values match all quoted R². Table 18 vs 19 80% difference (0.883546 vs 0.877903) is explicitly explained in Table 19 caption as separate experiments. Exact split/model not published (see A03-F10). |

### 2.2 Page 19 — Figure 11 and §3.5 (continued)

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C13 | p.19 Fig. 11 caption | GB1 curves compare held-out prediction at **seven** training fractions; higher-order representation exceeds pairwise 80% result with 10% of measurements. | Table 19; Fig. 11; `[O]/[D]` | supported | Table 19 has seven fractions `0.01, 0.02, 0.05, 0.10, 0.25, 0.50, 0.80`; 0.666193 > 0.607403. |
| A03-C14 | p.19 Fig. 11; caption | SK48 implementation profile: **≈70 ms/action**; level-0 profile **1–3 s**; campaign completes all eight levels in **377 actions** [21,40]; "not AlphaFold inference." | [40] local technical record; [21] scorecard; `[U]/[O]` | partial | 8/8 levels and 377 actions verified in JSON (SK48: 377 actions, 8 levels, 0 resets). Timing (70 ms/action; 1–3 s) depends on unavailable [40]; no public execution record. |
| A03-C15 | p.19 §3.5; Fig. 11 | When progress stalls, SK48 detects lack of progress, retains constraints already satisfied, evaluates alternative admissible continuations instead of repeating locally attractive action, incorporates sequence state into representation [40]. | [40]; `[U]` | unverified | No public record or replay analysis supplied; [40] lacks identifier (see A03-F12). Cannot check. |
| A03-C16 | p.19 §3.5 | Stability is an admission condition; residual/constraint/consistency checks precede incorporation; KaiB admitted two-fold state has **eigenvalue variance 9.22×10⁻²⁵**; absolute energy error **7.1×10⁻¹⁵** vs independent reference; single-fold description remains **10.850055** above it. | Main tables 13, 21, Appendix B; `[O]/[U]` | partial | 7.1×10⁻¹⁵ and +10.850055 are independently repeated in main Tables 13/Appendix B; **9.22×10⁻²⁵ appears only here** in the full source, with no definition, table, or companion record. |
| A03-C17 | p.19 §3.5 | "an inadequate representation is changed rather than optimized indefinitely"; stalled optimizer vs. reformation diagnosis; constraints retained while alternative representations considered; quantum compute adds computation beyond exact classical reach; gain is more efficient learning and wider space. | Conceptual argument; `[I]/[U]` | partial | Framing; first clause matches GB1 example; "quantum adds computation" depends on withheld mechanisms. No empirical claim beyond examples elsewhere. |

### 2.3 Pages 20–21 — §3.6 ARC-AGI-3, Figure 12, Table 5

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C18 | p.20 §3.6 | Same AMAC organization for interactive machine reasoning: world model must contain task state, action effects, admissible-transition conditions; shared dynamics keep local determinations coherent; settling question changes to configuration/transition structure. | Conceptual; `[U]/[I]` | unverified | Process architecture; withheld implementation. |
| A03-C19 | p.20 §3.6 | Published AIX scorecard records **100.00%**, all **25 environments**, all **183 levels**, **6,921 actions** [21]. | ARC Prize scorecard JSON; `[O]` | supported | JSON: `total_environments=25`, `total_environments_completed=25`, `total_levels=183`, `total_levels_completed=183`, `total_actions=6921`, `score=100`; sums of environment/level actions equal 6,921. |
| A03-C20 | p.20 §3.6 | Scorecard scores each level against human action baseline, awarding **up to 115** where baseline is 100; max 115 on **168 of 183** levels; mean per-level score **112.35**; **17,135** human-baseline actions; **2.5× fewer** actions. | Scorecard JSON; `[O]/[D]` | supported | All 183 level scores reproduce `min(115, 100·(baseline/actions)^2)` to <1e-9. Count 168 equals 115; mean = **112.34742094** → 112.35; sum baseline = 17,135; 17,135/6,921 = **2.4758×** ≈ 2.5×. |
| A03-C21 | p.20 §3.6 | "Seed IQ exceeded the human baseline" (sentence includes max 115 on 168/183 and mean 112.35). | Scorecard JSON; `[O]` | partial | Aggregate/distributional statement true, but **7 of 183** levels are below the human baseline (score <100): bp35 L1 52.44, bp35 L2 92.16, ka59 L4 40.64, sc25 L6 79.72, sk48 L8 47.85, sp80 L3 20.66, su15 L7 64.00. Unqualified "exceeded the human baseline" omits these; 176/183 are ≥100. |
| A03-C22 | p.20 §3.6 | "The final five games in that campaign were DC22, SK48, S5I5, M0R0 and LF52." | [21]; `[U]` (ordering) | partial | All five exist with matching counts, but the saved scorecard JSON is ordered alphabetically by environment id and contains no run timestamps/order; "final five" cannot be verified from the JSON. (Open tab of AIX campaign summary not in local mirror.) |
| A03-C23 | p.20 §3.6; Table 5 caption | "Quantum computation was involved in the problem-solving process for all five"; Table 5 caption: "Seed IQ's quantum computation participated in solving each game; the recorded action trajectories then completed every level." | [40] local record; `[U]` | unverified | [40] is an unavailable local technical record; no public trace/circuit/record. Conflicts in emphasis with p.21 claim that levels "did not require it" and "Seed IQ had already completed them on its own" (see A03-F01). |
| A03-C24 | p.20 §3.6; Table 5 | Final five account for **38 completed levels** and **2,008 actions** with **zero resets**. | Scorecard JSON; Table 5; `[O]/[D]` | supported | DC22 6/422, SK48 8/377, S5I5 8/270, M0R0 6/223, LF52 10/716; sums 38 levels, 2,008 actions, 0 resets. All 25 environments have 0 resets, so zero resets is not unique to the final five. |
| A03-C25 | p.20 Fig. 12; p.21 Table 5 | S5I5 Level 8 · frame 265 · 8/8 levels · 270 actions; M0R0 Level 6 · frame 205 · 6/6 · 223; LF52 Level 10 · frame 3500 · 10/10 · 716; "actual frames from three of their public replays"; "Authentic replay frames from ARC Prize". | Fig. 12; scorecard JSON (counts only); scorecard UI JS (replay link pattern); `[U]/[O]` | partial | Level/action/level-count annotations match JSON exactly; frame indices and screenshot authenticity are not in JSON; replay URLs are client-side `/replay/{guid}` (and recording API `/api/recordings/{envId}/{guid}`), so public replays are structurally indicated but frames were not retrieved/verified. |
| A03-C26 | p.20 Fig. 12 caption; p.21 §3.6 | "The public scorecard records the submitted trajectories and outcomes"; "The published scorecard and linked replays establish the completion counts and trajectories"; "solutions were submitted ... as deterministic action traces; the trace is the record of a completed solve, ... reproducible and independently checkable." | Scorecard JSON/HTML/JS; replays not fetched; `[O]/[U]` | partial | JSON records outcomes, level/action counts, level scores; it contains **no action sequences** or frame data. Public replay routes exist per run (guid) in page code; replay contents not in local snapshot, so trajectory-level verification remains unverified here. |
| A03-C27 | p.20 Fig. 12 caption; p.21 §3.6 | "The final-five Quantum involvement is documented by the authors' implementation records"; "local execution records establish how the governed quantum computation entered the solution process." | [40]; `[U]` | unverified | Authors explicitly rely on local records; no public execution records supplied; proprietary boundary respected, but claim cannot be independently checked. |
| A03-C28 | p.20 §3.6 | Evaluation protocol: "This is the authors' published scorecard for the public environments, dated **25 July 2026**." | Scorecard JSON; `[O]` | supported | `published_at = 2026-07-25T07:33:49.441647Z`, `open_at = 2026-07-25T07:19:10.773916Z`. |
| A03-C29 | p.20 §3.6 | "Every environment was entered with no prior knowledge of its rules: Seed IQ inferred the mechanics of each world from interaction alone, with no training on these environments, no pretrained model and no reward shaping. The games were solved live." | Assertion; scorecard has `ai_agent=true`, tags only; `[U]` | unverified | No protocol documentation, agent code, training history, or per-run logs in public scorecard; scorecard fields do not establish no pretraining/no reward shaping/live solving. Not contradicted, just unverified. |
| A03-C30 | p.20–21 §3.6 | Each action determined at the moment from current state; candidate actions evaluated against governing field; admitted one executed; environment read again; later levels determined as joint relation, not independent pieces; every determination checked against environment behaviour. | Assertion; `[U]` | unverified | Withheld implementation; no traces/record to test. |
| A03-C31 | p.21 §3.6 | Committed transitions reused under recorded pre/post-conditions instead of re-derived; "What is retained is verified mechanics, never a stored answer"; actions determined at run time. | Assertion; `[U]` | unverified | Internal to architecture; no logs provided. "No prior knowledge" + within-campaign reuse is not necessarily contradictory, but unverified. |
| A03-C32 | p.21 §3.6 | "In the final five games the determination is carried by Quantum Cybernesis in full — the intelligence determining what settles each level and governed quantum computation forming it"; "These levels did not require it. Seed IQ had already completed them on its own, and the quantum route was run because the comparison was worth making: carried by Quantum Cybernesis the same levels resolve better still." | Assertion; [40] local; `[U]` | contradicted | Directly conflicts with p.20/Table 5 picture of a single campaign in which quantum computation "was involved in the problem-solving process for all five" and "participated in solving each game": either the submitted scorecard run was quantum-carried or it was a separate prior completion. Scorecard JSON has exactly **one run per environment**, with final-five totals identical to Table 5 (38 levels/2,008 actions); no second run/metric exists. "Resolve better still" unsupported: 37 of the 38 final-five levels are already at the 115 cap (only SK48 L8 = 47.85 is below cap), and no improved trace is reported. |
| A03-C33 | p.21 §3.6 | "That is the point of the coupling — not a dependency the intelligence falls back on when it cannot proceed, but added reach that improves a result the intelligence can already obtain." | Assertion; `[U]` | unsupported | Follows from prior sentence; no comparison data or second outcome given. |
| A03-C34 | p.21 Table 5 rows | DC22 6/6, 422 actions, 0 resets; SK48 8/8, 377, 0; S5I5 8/8, 270, 0; M0R0 6/6, 223, 0; LF52 10/10, 716, 0; Final five 38/38, 2,008, 0; "Open replay" links. | Scorecard JSON; `[O]` | supported | Every row matches JSON exactly (ids, level counts, actions, resets); replay link pattern exists in UI code from run guid. |

### 2.4 Pages 21–22 — §3.7 and §3.8 (Navier–Stokes, Figure 13)

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C35 | p.21 §3.7 | Across biology, ARC machine reasoning, quantum chemistry, mathematics and finance, Seed IQ determines the required object, governs its computation, and incorporates the result into scientific world models; same AMAC directs next investigation from committed quantum result. | Assertion; `[U]/[I]` | unverified | Cross-domain architecture claim; evidence examples elsewhere, implementation withheld. |
| A03-C36 | p.21 §3.7 | "The companion programs address hydrogen-chain ground states [2], spectral and geometric invariants [3], and exact valuation and risk [4]." | References [2],[3],[4]; `[O]` | supported | [2] and [3] exist with matching DOIs/titles (title of [3] is "Six Remaining Clay Millennium Problems"; "spectral and geometric invariants" is a compressed description). [4] not in local companion mirror; reference entry exists without identifier. |
| A03-C37 | p.21–22 §3.8 | NS investigation selects geometry of vorticity-direction field ξ = ω/\|ω\| and time-integrated bound on its spatial variation in intense-vorticity core; companion math paper develops regularity argument; frontier-confirmation paper applies deciding quantities to externally produced forced-flow construction [3,36,37]. | [3] §9; [36] §5–§9; [37] external; `[O]` | partial | [3] §9 indeed defines ξ and the depletion integral ∫₀ᵀ‖∇ξ‖²_{L∞({|ω|≥ρ})}dt (Lemma 9.3); [36] describes experiments on OpenAI's forced construction; [37] is an external OpenAI URL not in local mirror. Note [3]'s Theorem 9.4 is conditional on the depletion condition, whose universality is supplied by its GFTQC certificate; main paper only attributes the argument to [3]. |
| A03-C38 | p.22 Fig. 13; §3.8 | Recorded attribution: external injection **0.5026**, intrinsic stretching **0.0142**, **97.3%** supplied by external forcing; direction curvature tracks imposed scale **r = 0.8065**; decay: \|∇ξ\| **11.543 → 11.230**, max vorticity **12.348 → 9.930**. | [36] §7.1–7.3, Fig. 3; `[O]/[D]` | supported | [36] gives 0.5026/0.0142 and 97.3%; corr(sup\|∇ξ\|,1/ℓ)=0.8065; sup\|∇ξ\| 11.5427→11.2302; sup\|ω\| 12.348→9.930. Main text rounding is correct. 0.5026/(0.5026+0.0142)=97.25%→97.3%. |
| A03-C39 | p.22 §3.8 | "The recorded attribution assigns **0.5025635** ... to external injection and **0.0141839** to intrinsic stretching"; "When the external feed decays, direction curvature falls from **11.543** to **11.230** ...". | [36]; `[U]/[D]` | partial | 7-digit values do not appear in [36] (only 4-digit 0.5026/0.0142); ratio using precise values 0.5025635/0.5167474 = 97.255% → 97.3%; extra precision likely from internal records, unsourced here. Decay values match rounded [36]. |
| A03-C40 | p.22 §3.8; Fig. 13 | Source: Holt–Ovseyenko frontier-confirmation study [36]; "Left: trajectories of the companion construction"; geometry rendering and recorded attribution measurements from [36]; observations distinguish forcing mechanism; contribution of intelligence vs governed quantum computation; frontier paper interprets OpenAI construction as external test; numerical attribution is authors' experiment on that construction [36]. | [36] §7, §9, Fig. 3; `[O]/[U]` | partial | Attribution/source supported; "companion construction" is awkward wording — [36] §7 says the construction was produced by classical AI (OpenAI), not by the companion; context makes clear it is the construction examined in [36]. "Quantum computation" performed the six experiments is a [36] assertion; no circuit/execution records in local companion. |
| A03-C41 | p.22 §3.8 | "The contributions ... The contribution of quantum computation is the governed formation of the required objects. Their results change the next question." | Assertion; `[U]/[I]` | unverified | Depends on withheld GFTQC/Seed IQ execution; not independently checkable. |

### 2.5 Pages 22–23 — §3.9 Yang–Mills, Figure 14

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C42 | p.22–23 §3.9 | YM question: which spectral quantity distinguishes a positive gap persisting as resolution increases from one created by a finite cutoff? Companion program selects lowest eigenvalue in center-flux operator sector and lower bound independent of lattice spacing [3]. | [3] §8, Lemma 8.1; `[O]` | supported | [3] Lemma 8.1 proves λ_n ≥ (2π/(3ℓ))² for the Z₃-twisted continuum Laplacian; independent of lattice spacing a. |
| A03-C43 | p.23 §3.9 | A single favorable eigenvalue is insufficient; required object is relation among gap, refinement sequence, and positive floor. | Methodological framing; [3]; `[I]` | partial | Consistent with [3]'s refinement/continuum claim; conceptual. |
| A03-C44 | p.23 Fig. 14; caption; text | Limit **4.386490845**; uniform floor **2.193245**; final difference **1.529×10⁻⁶**; L = 8,16,32,64,128,256,512,1024 with a = ℓ/L; fixed ℓ=1; boundary ψ(x+ℓ)=e^{2πi/3}ψ(x); computed gap **4.361494235 → 4.386489316**; eight values all above the same floor; positive at every recorded cutoff. | Fig. 14; [3] §8 Lemma 8.1/8.2; `[D]/[O]/[U]` | partial | Boundary condition and limit match [3] ((2π/3)² = 4.38649084493); difference 4.386490845−4.386489316 = 1.529×10⁻⁶. **Uniform floor 2.193245 is exactly half the limit** (4.386490845/2 = 2.1932454225); [3]'s proved uniform floor is 4.386490845, not 2.193245. First/last gap values match closed-form lattice dispersion exactly (see A03-F05). Eight-value record not in [3]. |
| A03-C45 | p.23 Fig. 14 caption | "The intelligence specifies the spectral question; quantum computation supplies its refinement sequence"; "The plotted object is the recorded center-flux operator sector; its identification with the continuum theory is developed in the companion mathematical argument [3]." | [3] §8; `[D]/[U]` | partial | Continuum identification is stated in [3] (§8, "m = c", Theorem 8.7), but its derivation is via a supplied "GFTQC continuum certificate." Eight plotted values are exactly 2L²(1−cos(2π/(3L))) from [3] Lemma 8.2; no quantum execution record distinguishes them from direct formula evaluation. |
| A03-C46 | p.23 §3.9 | "This example extends the paper's scientific-discovery account beyond the Navier–Stokes and Riemann comparisons discussed in the frontier-confirmation study." Seeds IQ determines operator sector, governs computation, carries bound into further reasoning; "same transition ... seen in KaiB and GB1." | [36]; `[O]/[I]` | supported/partial | [36] discusses NS and Riemann comparisons, not YM; the "same transition" is framing; quantum governance is [UNVERIFIED]. |

### 2.6 Pages 23–24 — §3.10 FeMoCo, Figure 15, §4 opening

| Row | Page / section | Claim (quote or tight paraphrase) | Evidence offered / type | Sufficiency | Notes |
|---|---|---|---|---|---|
| A03-C47 | p.23 §3.10; Fig. 15 | FeMoCo (iron–molybdenum cofactor of nitrogenase) is a demanding electronic-structure target; **MoFe7S9C**. | PDB 3U7Q; `[O]` | supported | PDB 3U7Q ICS A6496 contains 7 Fe, 1 Mo, 9 S, 1 C; nitrogenase MoFe protein. |
| A03-C48 | p.23 §3.10 | Seed IQ determines the chemical object required, governs its quantum computation, and incorporates the result into scientific world models from which it evaluates the next question [38]. | [38]; `[U]` | unverified | [38] unavailable/no identifier; implementation withheld. |
| A03-C49 | p.23–24 §3.10 | Significance: continuation from electronic structure to scientific judgment; computed object determines candidate/physical condition, which assumption must change, additional quantity needed; result changes next operation, not isolated energy estimate. | [38]; `[U]/[I]` | unverified | Depends on [38]/withheld mechanism; conceptual. |
| A03-C50 | p.24 Fig. 15; caption | PDB 3U7Q provides public crystallographic FeMoCo context [39] (Spatzal et al., 2011); companion chemistry manuscript [38] reports agreement with DMRG at displayed **0.000 µHa** precision on its dinitrogen and Mo–Fe–S reactive-cluster checks; figure does not disclose catalytic pathway, intermediate energies, or proprietary methods. | [39], PDB 3U7Q; [38]; `[O]/[U]` | partial | PDB 3U7Q/JRNL/DOI match [39] exactly (Spatzal et al., Science 334, 940, 2011, DOI 10.1126/science.1214025). DMRG claim and 0.000 µHa figure depend entirely on unlocatable [38]; "0.000 µHa" precision undefined and would imply <5×10⁻¹⁰ Ha if 3-decimal µHa rounding; see A03-F07. |
| A03-C51 | p.24 Fig. 15 | "Seed IQ governs GFTQC"; "Adaptive intelligence and quantum execution inside one continuing discovery process"; "A result becomes a new scientific question"; "Committed results update scientific world models." | [38]; `[U]` | unverified | Depends on [38]/withheld GFTQC; non-quantitative framing. |
| A03-C52 | p.24 §3.10 | Chemistry example complements hydrogen-chain and molecular-biology results; intelligence selects object and governance stabilizes quantum computation, committed results support further discovery; full catalytic mechanism, pathways, intermediate-state data, proprietary execution details remain undisclosed. | Assertion; `[U]` | unverified | Authors appropriately disclose withholding; no further public evidence. |
| A03-C53 | p.24 §4 opening | AlphaEvolve (Novikov et al., 2025) [6] mutates code that constructs a candidate object and retains versions a fast evaluator scores higher; on that principle it has produced genuine advances on open mathematical and algorithmic problems; AlphaFold tests representation boundary vs AlphaEvolve tests what automated search can/cannot establish. | [6] AlphaEvolve white paper; `[O]/[I]` | supported | [6] arXiv:2506.13131v1 (16 Jun 2025) matches authors/year/mechanism; abstract/report documents improved algorithmic/mathematical results (e.g., rank-48 matmul, scheduling, etc.). Framing of "representation boundary" is interpretive. |
| A03-C54 | p.24 §4 | A score-driven search "raises the floor, finding better lower bounds than were previously known"; "A score-driven search of this kind returns a construction, not a proof..." (continues p.25). | [6]; `[I]` | supported | Fits evaluator-guided construction search; logical point consistent with [6] and standard lower-bound logic. Sentence continues outside slice; no claim faulted here. |

---

## 3. Candidate validated findings

### A03-F01 — **Major** — ARC final-five quantum involvement is internally contradictory and "resolve better still" is unsupported

- **Location:** pp. 20–21, §3.6; Figure 12 caption; Table 5 caption.
- **Exact claims:**
  - p. 20: "The final five games in that campaign were DC22, SK48, S5I5, M0R0 and LF52. Quantum computation was involved in the problem-solving process for all five, through Seed IQ's governed quantum execution capability."
  - Table 5 caption: "Seed IQ's quantum computation participated in solving each game; the recorded action trajectories then completed every level."
  - p. 21: "In the final five games the determination is carried by Quantum Cybernesis in full — the intelligence determining what settles each level and governed quantum computation forming it, which is where governed quantum computation enters the solution process. These levels did not require it. Seed IQ had already completed them on its own, and the quantum route was run because the comparison was worth making: carried by Quantum Cybernesis the same levels resolve better still."
- **Problem:**
  1. The paper gives two incompatible accounts of the role of quantum computation in the final five: (a) quantum computation "was involved in the problem-solving process for all five" and "participated in solving each game" (p.20, Table 5), versus (b) "These levels did not require it. Seed IQ had already completed them on its own, and the quantum route was run because the comparison was worth making" (p.21), with the determination "carried by Quantum Cybernesis in full" in the same paragraph. If the published scorecard traces are the completed campaign, (a) and (b) cannot both describe that record; if two runs existed, the paper does not identify which run is the published scorecard and supplies no trace for the other.
  2. "Carried by Quantum Cybernesis the same levels resolve better still" is not supported by any metric, trace, or comparison; the scorecard has exactly one run per environment and final-five totals identical to Table 5.
- **Concrete evidence:**
  - `arc-scorecard.json`: every environment has `runs` length 1 (`runs per env values {1}`); final-five rows equal Table 5:
    DC22 6/6, 422 actions, 0 resets; SK48 8/8, 377, 0; S5I5 8/8, 270, 0; M0R0 6/6, 223, 0; LF52 10/10, 716, 0. Sums = 38 levels, 2,008 actions, 0 resets.
  - Of the 38 final-five per-level scores, **37 are already at the 115 cap**; the only below-cap level is SK48 level 8 (level score 47.8489; 133 actions vs 92 baseline). No improved trace or second scorecard run is present. [OBSERVED] from JSON.
  - p. 21 itself says the "local execution records establish how the governed quantum computation entered the solution process"; those local records ([40]) are not in the public record or supplied local mirror. [UNVERIFIED] on the private claim, but the public scorecard cannot adjudicate it.
- **Suggested severity:** Major. The ARC-AGI-3 result is a central "same engine / Intelligence + Quantum" demonstration in this slice; the contradiction materially weakens the claim that the published scorecard run involved/required governed quantum computation.
- **Confidence:** High on the textual inconsistency and one-run JSON fact; moderate on whether a second, private quantum comparison run existed (the text's "quantum route was run because the comparison was worth making" hints at one, but it is unrecorded/unattributed).
- **Counterargument / uncertainty:** If Seed IQ privately completed the levels without quantum first and then re-ran them with Quantum Cybernesis for comparison, the two statements could be reconciled as descriptions of two separate runs. But the submitted scorecard and Table 5 counts match a single run, the paper calls the final five "in that campaign" right after the scorecard sentence, and the locution "carried by Quantum Cybernesis the same levels resolve better still" supplies no outcome values. Under the paper's own public-evidence standard, the attribution is unresolved.

---

### A03-F02 — **Minor** — Table 4 caption counts "four fields" while the table lists five domain rows

- **Location:** p. 18, Table 4 caption.
- **Exact claim:** "One system, four fields sharing no physics, each invariant derived from exact data with the governing law withheld."
- **Problem:** Table 4 contains **five** domain rows: Quantum chemistry, Critical spin systems, Nonlinear dynamics, Spectral statistics, **and Pure mathematics**. The caption says four fields. The row set is also used as the evidence for "the platform's recovery of invariants in several domains" (p.16).
- **Concrete evidence:** Table 4 line-up on p.18 (extracted table): five rows. [OBSERVED]
- **Suggested severity:** Minor (local counting/typographic error; if anything understates the breadth, but it makes the caption factually inconsistent).
- **Confidence:** High on the mismatch; moderate on whether "four fields sharing no physics" was intended to count only the four physics rows while leaving pure mathematics out of the phrase. Even on that reading the caption is ambiguous/incomplete.
- **Counterargument / uncertainty:** "four fields sharing no physics" could be read as four *physics* fields, with the fifth row being pure mathematics (not a physics field). The caption does not say "four physics fields plus pure mathematics"; flag as a wording/count error rather than a substantive overclaim.

---

### A03-F03 — **Medium** — Table 4's "independently checkable" claim is not supported: data, system definitions, methods, and citations are all absent

- **Location:** p. 18, Table 4 and caption; cross-check pp. 16–17 and companions.
- **Exact claim:** "Values are as committed; the established reference is named alongside, so each row is independently checkable." Also: "each invariant derived from exact data with the governing law withheld."
- **Problem:** The table supplies only a generic domain label, a generic "Data given" phrase, a recovered number, and a named reference law/value. It supplies no data, system size, Hamiltonian/map parameters, boundary conditions, sampling/unfolding procedure, uncertainty, or method; it cites no literature. The "established reference" column gives no numeric target for row 5 and no citations for any row. Four of the five rows (all except the Riemann-zero row) have no public derivation in the supplied companions or elsewhere in the main paper.
- **Concrete evidence:**
  - Full-text search of the main paper: the values `1.0002`, `0.5103`, `4.66920160872`, `0.5306`, `0.6166` appear only in Table 4 (pp. 18); no section, appendix, table, or reference discusses their derivation. [OBSERVED]
  - Companion [2] is the linear hydrogen-chain paper (H2–H100; basis-set/FCI results), with no "ring" or central-charge calculation in its text; companion [3] covers the six Millennium problems (Riemann, Yang–Mills, Navier–Stokes, Hodge, BSD, P vs NP), not Ising/Feigenbaum/spin-chain recovery; [1] is the GFTQC stack; [36] is the NS/Riemann frontier-confirmation paper. None contains the Table 4 rows. [OBSERVED by text search]
  - Missing citations: main reference list [1]–[43] contains no Feigenbaum, Montgomery, or Odlyzko bibliographic entry (Montgomery and Odlyzko appear only in companion [3]'s refs [7],[8]); the GOE/CFT benchmark names are uncited. [OBSERVED]
  - Reference convention: the GOE reference "(0.5307)" is the fitted large-N GOE value in Atas et al. (2013), whereas the analytic Wigner-surmise value is 4−2√3 ≈ 0.53590; the table does not identify which convention it uses or cite the source. For GUE, [3] Appendix A uses "GUE value 0.5995" (≈ large-N 0.5996; analytic surmise 0.60266). [OBSERVED in [3]; external convention checked]
  - "Exact data": the ζ zero ordinates are numerical approximations, and the Feigenbaum value is a numerical estimate; "exact" is undefined for these rows.
- **Suggested severity:** Medium. Table 4 is the paper's evidence for cross-domain invariant recovery; as written, recovered values cannot be reproduced or checked beyond looking up the textbook constants.
- **Confidence:** High on the absence of data/method/citations and on absence from companions; moderate on the exact force of "independently checkable" (could mean "known reference exists", not "reproducible").
- **Counterargument / uncertainty:** The authors' proprietary boundary may intentionally withhold the *method* used to recover invariants; we do not treat withholding itself as a defect. The defect is narrower: the caption says each row is independently checkable and "values are as committed", but the underlying data, definitions, sizes, and references needed for an independent check are not published; four rows have no public companion at all. The recovered values are broadly close to standard constants, which is consistent with, but does not establish, the claimed derivation.

---

### A03-F04 — **Minor** — Main-paper Riemann spacing ratio 0.6166 conflicts with companion [3]'s 0.6168; reference convention and sample count missing

- **Location:** p. 18 Table 4 row 5 vs. [3] Appendix A, p. 48 (layout line 2689).
- **Exact claims:**
  - Main: "Pure mathematics — the Riemann ζ zeros — hr̃i = 0.6166 — GUE class, Montgomery–Odlyzko."
  - [3] Appendix A: "The unfolded nearest-neighbour spacings carry the GUE (β=2) law—spacing-ratio hr̃i = 0.6168 against the GUE value 0.5995, histogram L1 = 0.0489—the Montgomery–Odlyzko signature..."
- **Problem:** The same statistic is reported as 0.6166 in the main paper and 0.6168 in the companion. The main paper does not give the sample size (companion uses 300 ordinates) or define r̃ (tilde present in both; row 4 uses r without tilde), nor the numeric GUE reference. The main reference list lacks Montgomery/Odlyzko entries.
- **Concrete evidence:** Values and companion quote as above. [OBSERVED] Companion [3] §7.1/Fig. 5 (300 ordinates; first 100 spacing L1 0.0676 vs 0.1297) supports qualitative "GUE class" but not the exact main number. [DERIVED] Difference 0.0002 (0.6168−0.6166).
- **Suggested severity:** Minor (isolated numeric discrepancy/typo-level; may reflect different sample sizes, but the paper never states which sample).
- **Confidence:** High on the numeric difference; low–moderate on cause (rounding/typo vs different zero sample).
- **Counterargument / uncertainty:** Table 4 may use the first 100 ordinates instead of the 300 in Appendix A; if so, the paper should state the sample and the companion's 0.6168 is not directly comparable. The qualitative "GUE class" is independently supported by the companion's histogram; this is a precision/provenance issue, not a refutation of GUE classification.

---

### A03-F05 — **Medium** — Figure 14's eight "computed gap" values are exactly the closed-form lattice-dispersion formula, not evidence of quantum computation

- **Location:** p. 23, Figure 14 and §3.9 text; companion [3] §8, Lemma 8.2.
- **Exact claims:**
  - Fig. 14 caption: "The intelligence specifies the spectral question; **quantum computation supplies its refinement sequence**."
  - Text: "Across L = 8, 16, 32, 64, 128, 256, 512, 1024, with a = ℓ/L, the computed gap increases from **4.361494235** to **4.386489316**."
  - Fig. 14 labels: "Computed gap: L = 8 → 1,024"; "Recorded center-flux operator sector at fixed ℓ."
- **Problem:** These eight values are reproduced to all printed digits by the elementary closed form
  \[
  \lambda_L = \frac{2}{a^2}\big(1-\cos(a k)\big),\qquad a=1/L,\ k=\frac{2\pi}{3},
  \]
  giving \(\lambda_L=2L^2(1-\cos(2\pi/(3L)))\), which is exactly the lattice-dispersion lemma in companion [3] (Lemma 8.2: \(\omega_a(k)^2=(2/a^2)(1-\cos ak)\to k^2\)), applied to the lowest mode of the Z₃-twisted continuum Laplacian in Lemma 8.1. Companion [3] does not report the eight values; it only states the formula and the continuum bound. The figure and paragraph provide no quantum-execution record, circuit, shot data, or committed-eigenvalue certificate; the values can be generated on a pocket calculator or any classical computer.
- **Concrete evidence [DERIVED]:**
  - For L = 8: \(2·8^2(1-\cos(2π/24)) = 4.361494235\) (matches printed 4.361494235).
  - For L = 1024: \(2·1024^2(1-\cos(2π/3072)) = 4.386489316\) (matches printed 4.386489316).
  - Full sequence: 4.361494235, 4.380230977, 4.384925207, 4.386099394, 4.386392979, 4.386466378, 4.386484728, 4.386489316.
  - Limit \((2π/3)^2 = 4.386490844928603\); difference 1.52927×10⁻⁶ matches Fig. 14's "1.529×10⁻⁶".
  - Companion [3] §8 text searched: no "4.361", "4.386", or L=8…1024 sequence anywhere.
- **Suggested severity:** Medium. The "quantum computation supplies its refinement sequence" claim is not established by the evidence offered; the figure reduces to a classical formula evaluation from the companion's own lemma.
- **Confidence:** High on the exact formula reproduction; moderate on whether a quantum computation separately produced the same numbers.
- **Counterargument / uncertainty:** A governed quantum execution could in principle have evaluated the same twisted-Laplacian eigenvalues and produced the same numbers; the figure's label "recorded center-flux operator sector" asserts a record. No such record is supplied or referenced, and [3] itself specifies the analytic dispersion formula, so the claim is unsupported rather than proven false.

---

### A03-F06 — **Medium** — "Uniform floor 2.193245" is exactly half the companion's proved cutoff-uniform floor (4.386490845); last recorded value lies below the companion floor

- **Location:** p. 23, Figure 14 and caption.
- **Exact claims:** Fig. 14: "Limit 4.386490845"; "Uniform floor 2.193245"; caption: "Eight recorded values at fixed physical size ℓ = 1 remain above the uniform floor 2.193245, approaching 4.386490845 as the spacing decreases." Text: "The same floor remains positive throughout."
- **Problem:** Companion [3] Lemma 8.1 proves the cutoff-uniform floor \( (2π/(3ℓ))^2 \). At ℓ = 1 this is **4.386490845**, which the figure itself labels "Limit 4.386490845". The plotted "Uniform floor 2.193245" is its half:
  \[
  4.386490845 / 2 = 2.1932454225 \approx 2.193245.
  \]
  [3] contains no value 2.193245 and no factor-of-two bound. Moreover the last recorded value, 4.386489316, is **1.529×10⁻⁶ below** the companion's floor 4.386490845; only the halved 2.193245 line keeps all eight values "above the uniform floor." Thus the caption's "uniform floor" conflicts with the companion's cutoff-uniform theorem by a factor of 2, and the claim "same floor remains positive throughout" is ambiguous/misleading about which bound is meant.
- **Concrete evidence [DERIVED]/[OBSERVED]:**
  - [3] Lemma 8.1: \(\lambda_n = (2πn+2π/3)^2/ℓ^2 \ge (2π/(3ℓ))^2\); Lemma 8.2 continuum limit; §8 final theorem identifies mass gap \(m = c = (2π/3ℓ)^2\) and calls it "the cutoff-uniform twisted floor."
  - Fig. 14 "Limit" equals \((2π/3)^2\) to 9 decimals; "uniform floor" equals exactly half.
  - Search of all companion texts: no 2.193245; only main paper.
- **Suggested severity:** Medium (factor-2 discrepancy in a load-bearing positivity statement in the YM example; terminology directly mirrors companion's "uniform floor").
- **Confidence:** High on arithmetic and on absence from companion; moderate on whether "uniform floor" is meant as an arbitrary conservative visual guide rather than the theorem's bound.
- **Counterargument / uncertainty:** The figure might deliberately plot a conservative visual reference line at half the limit; if so, the caption should say so, and the companion's proved floor 4.386490845 is the actual theorem bound. But calling it "the uniform floor" alongside "Limit 4.386490845" invites the reader to identify it with [3]'s cutoff-uniform floor, which is off by 2. Either way, the claimed theorem-level "floor" is unsupported at 2.193245.

---

### A03-F07 — **Medium** — FeMoCo claim depends on an unlocatable companion [38]; "0.000 µHa" DMRG agreement is undefined and unverifiable

- **Location:** pp. 23–24, §3.10; Figure 15; reference [38].
- **Exact claim:** "The companion chemistry manuscript reports agreement with DMRG at the displayed **0.000 µHa** precision on its dinitrogen and Mo–Fe–S reactive-cluster checks [38]." Fig. 15: "0.000 µHa — Difference from DMRG at reported precision."
- **Problem:** Reference [38] is "D. Holt and D. Ovseyenko, Demonstrating Quantum Value on FeMoco, AIX Global companion manuscript (2026), reduction-pathway intermediate energies and DMRG comparisons." It has no DOI, URL, arXiv/Zenodo identifier, repository, or local file in the companion set. The only quantitative FeMoCo evidence in the main paper is the "0.000 µHa" figure claim. The precision is undefined: a displayed 0.000 µHa at three decimals of µHa would ordinarily mean \(< 0.0005\,\mu\text{Ha} = 5\times10^{-10}\,\text{Ha}\) if rounded to nearest 0.001 µHa (unless the display is truncated or nominal), yet no DMRG active space, basis, bond dimension, geometry, or uncertainty is given. The claim is wholly `[UNVERIFIED]`, not shown false.
- **Concrete evidence:**
  - Reference list [38] lacks identifier; METHODOLOGY explicitly records that [38] has no locatable public identifier. [OBSERVED]
  - PDB 3U7Q check: header/JRNL match Spatzal et al. 2011; ICS ligand composition = 7 Fe, 1 Mo, 9 S, 1 C, confirming MoFe7S9C molecular context. [OBSERVED] — but this is contextual structure only, not electronic-structure agreement.
  - Search of supplied companion texts: no FeMoCo DMRG comparison or 0.000 µHa claim outside main paper. [OBSERVED]
- **Suggested severity:** Medium (public evidence chain for §3.10/Fig. 15 is unavailable; quantitative claim not independently checkable).
- **Confidence:** High on missing identifier and undefined precision; no claim of falsity.
- **Counterargument / uncertainty:** Under the proprietary boundary, the authors may withhold the companion manuscript and methods; that is permitted. The audit does not treat withholding as an error; it records that the public paper's quantitative FeMoCo claim rests on a non-locatable source and therefore cannot be verified. If [38] exists privately or is later public with DMRG details, the finding should be revisited.

---

### A03-F08 — **Minor** — ARC "Seed IQ exceeded the human baseline" omits 7 of 183 levels scoring below 100

- **Location:** p. 20 §3.6 vs. `arc-scorecard.json`.
- **Exact claim:** "The scorecard also scores each level against the platform's human action baseline, awarding up to 115 where the human baseline is 100: Seed IQ exceeded the human baseline, scoring the maximum 115 on 168 of the 183 levels with a mean per-level score of 112.35..."
- **Problem:** The aggregate and cap counts are correct (168/183 at 115; mean 112.3474 → 112.35), but the unqualified clause "Seed IQ exceeded the human baseline" conceals that **7 of 183** levels scored below the 100 human-baseline equivalent. A reader can reasonably read the clause as a campaign-level statement (true on average) or per-level (false for 7 levels). The paper reports only the maximum and mean, which do not reveal the 7 sub-baseline levels.
- **Concrete evidence [OBSERVED]/[DERIVED]:**
  - `arc-scorecard.json` 183 level scores: 168 are 115; 176 are ≥100; 7 are <100:
    - `bp35-0a0ad940` L1: 29 actions vs 21 baseline → 52.4376
    - `bp35-0a0ad940` L2: 50 vs 48 → 92.16
    - `ka59-38d34dbb` L4: 80 vs 51 → 40.6406
    - `sc25-635fd71a` L6: 56 vs 50 → 79.7194
    - `sk48-d8078629` L8: 133 vs 92 → 47.8489
    - `sp80-589a99af` L3: 55 vs 25 → 20.6612
    - `su15-1944f8ab` L7: 10 vs 8 → 64.0000
  - Mean = 112.34742094019629; all 183 scores match `min(115, 100*(baseline/actions)^2)` to <1e-9.
- **Suggested severity:** Minor (selective reporting; could be raised to Medium if "exceeded the human baseline" is read as a per-level claim about all 183 levels).
- **Confidence:** High on JSON numbers; moderate on whether the report's wording implies every level.
- **Counterargument / uncertainty:** The sentence's main quantitative content (mean 112.35, 168 max levels) is accurate; "exceeded the human baseline" is true for the campaign average and for 176/183 levels. This is best treated as a required qualification rather than a false arithmetic claim. Note one of the sub-baseline levels is **SK48 level 8** (47.85), a final-five game level, which is relevant to A03-F01's "resolve better still" claim.

---

### A03-F09 — **Minor** — KaiB "eigenvalue variance 9.22×10⁻²⁵" is an unprovenanced/undefined stability number

- **Location:** p. 19 §3.5.
- **Exact claim:** "In the KaiB computation, the admitted two-fold state has eigenvalue variance **9.22×10⁻²⁵** and absolute energy error 7.1 × 10⁻¹⁵ against the independent reference; the single-fold description remains 10.850055 above it."
- **Problem:** "Eigenvalue variance" is undefined and appears only here; no table, appendix, method, repeated-run record, or companion mention. The paper's KaiB records (Tables 13, 21; Appendix B) report the 7.1×10⁻¹⁵ oracle error and +10.850055 gap but not 9.22×10⁻²⁵. The value is presented as the "explicit numerical consistency record" supporting admission, yet the record is not supplied.
- **Concrete evidence [OBSERVED]:** Full-text search for `9.22` returns only this sentence in the 65-page paper; `variance` appears nowhere else in a KaiB context; companion texts do not contain it. [DERIVED] 7.1×10⁻¹⁵ and 10.850055 are repeated elsewhere.
- **Suggested severity:** Minor (isolated unsupported number; may exist in internal records).
- **Confidence:** High on absence of public definition/record; `[UNVERIFIED]` as to existence in proprietary records.
- **Counterargument / uncertainty:** "Eigenvalue variance" could be the variance of repeated committed eigenvalues across runs (a determinism/consistency measure) computed in the withheld pipeline; if so, it is plausible but not independently checkable. It is not central enough to affect the KaiB result itself, which rests on 7.1×10⁻¹⁵ and +10.850055.

---

### A03-F10 — **Minor** — GB1 exact R² numbers are internally consistent but not independently reproducible from the public dataset (split/model unspecified)

- **Location:** pp. 18–19 §3.5; Tables 18–19; public GB1 CSV.
- **Exact claims:** 14,936 measured variants (10%) → higher-order R² = 0.666193; pairwise 0.607403 at 119,489 variants (80%); higher-order 0.877903 at 80%; pairwise levels off near 0.61; Table 18 headline split 0.614285/0.883546 at 80%.
- **Problem:** All quoted values match Tables 18/19 and counts match the CSV, but the public GB1 CSV does **not** contain the paper's 80/20 split of all 149,361 rows or the learning-curve subsamples; no random seed, split indices, predictor features, or fitting code is given. The CSV's only `sampled` column labels 8,733 rows (6,988 train/1,745 test), which is an 80/20 split of the `three_vs_rest` subset (8,733 rows), not the full dataset. Exact reproduction of the R² values is therefore not possible from published inputs.
- **Concrete evidence:**
  - CSV: 149,361 data rows (149,362 including header). [OBSERVED]
  - `sampled` column counts: train 6,988, test 1,745, blank 140,628; `three_vs_rest` counts: train 2,990, test 5,743, blank 140,628; sums both 8,733. [OBSERVED]
  - Table 19 counts equal `round(149,361·f)` for f = 0.01, 0.02, 0.05, 0.10, 0.25, 0.50, 0.80 (1,493; 2,987; 7,468; 14,936; 37,340; 74,680; 119,489). [DERIVED]
  - Table 18 vs 19 80% difference is explained in Table 19 caption as separate runs (0.883546 vs 0.877903), so not an inconsistency. [OBSERVED]
- **Suggested severity:** Minor (reproducibility gap in a local quantitative support; internal arithmetic and ordering are consistent, and no direct contradiction).
- **Confidence:** High on missing split seed/model; moderate on whether "independent numerical comparison" in §16 claims exact R² reproduction (it says public results, inputs and definitions permit independent numerical comparison).
- **Counterargument / uncertainty:** A reader can reconstruct a split and fit a comparable model, but will not reproduce the exact R² without the authors' split and regularization; the paper discloses Seed IQ internals as proprietary. The 8× sample-efficiency direction is robust to split noise and supported by all seven Table 19 train fractions, so this does not undermine the qualitative claim.

---

### A03-F11 — **Minor** — Navier–Stokes attribution precision exceeds what companion [36] reports

- **Location:** p. 22 §3.8; compare [36] §7.1–7.3.
- **Exact claim:** "The recorded attribution assigns **0.5025635** of the integrated positive budget to external injection and **0.0141839** to intrinsic stretching."
- **Problem:** Companion [36] reports only 4-decimal values: 0.5026 and 0.0142 (abstract, §7.1 table, §7.3 text, Fig. 3). The 7-digit values in the main paper are not in [36] and are not attributed to another record. The 97.3% and rounded values are consistent.
- **Concrete evidence [OBSERVED]/[DERIVED]:** [36] §7.1/§7.3: "external injection 0.5026 against intrinsic 0.0142, i.e. 97.3% external"; main precise values give 0.5025635/(0.5025635+0.0141839) = 0.9725516 (97.255% → 97.3%). [36] text search for "0.5025635" returns no hits.
- **Suggested severity:** Minor (unsupported extra precision; no numerical contradiction).
- **Confidence:** High on text mismatch; likely internal-record precision.
- **Counterargument / uncertainty:** The authors' underlying run records could carry more digits; [36] may simply print four decimals. This is a provenance/completeness note, not an error in the 97.3% claim.

---

### A03-F12 — **Minor** — Citation/identifier gaps for author-local records and named Table 4 benchmarks

- **Location:** pp. 18–21, 24, references [21], [38], [40]; Table 4.
- **Exact evidence:**
  - [40] AIX Global, "Seed IQ ARC-AGI-3 implementation and timing records: SK48, authors' technical campaign record (2026)" — no DOI/URL/public location; cited on pp. 19–21 for SK48 timing, stall recovery, and quantum involvement. [OBSERVED]
  - [38] companion manuscript — no identifier (see A03-F07). [OBSERVED]
  - [21] ARC Prize reference describes the scorecard and AIX campaign summary URL `aix.us.com/arc-agi/` but gives no direct scorecard URL/card id; the JSON card id is `29cc8510-ad14-4966-919d-44b8b76d4e11`. [OBSERVED]
  - [37] OpenAI URL `https://openai.com/index/navier-stokes-solution/` is cited but not included in local source mirror; only [36]'s description of it was available. [UNVERIFIED] external content.
  - Table 4's named benchmarks (Montgomery–Odlyzko, Feigenbaum constant, GOE level-spacing ratio, free-Dirac/Ising CFT central charges) have no reference-list entries in the main paper; Montgomery/Odlyzko appear only in [3]'s reference list. [OBSERVED]
- **Suggested severity:** Minor (metadata/citation accessibility; no false attribution found).
- **Confidence:** High on missing identifiers; proprietary boundary means [40]/[38] unavailability itself is not misconduct, but public claims resting on them remain unverified.
- **Counterargument / uncertainty:** [21]'s scorecard was independently located and verified by the auditor (JSON), so [21]'s missing direct URL did not prevent verification here; [37]'s existence is attested by [36] and the URL pattern, but was not fetched.

---

## 4. Validated non-errors / rejected false positives

The following were checked and found consistent or not defects; recorded so later audit stages do not re-flag them.

1. **ARC totals and mean/cap counts.** 25 environments, 183 levels, 6,921 actions, 100.00 score, 168/183 levels at 115, mean 112.3474 → 112.35, 17,135 human-baseline actions, 17,135/6,921 = 2.476× ≈ 2.5×; scorecard published 2026-07-25. All verified from `arc-scorecard.json`.
2. **ARC level-score formula.** All 183 `level_scores` equal `min(115, 100·(level_baseline_actions/level_actions)^2)` to <1e-9. The paper's phrase "awarding up to 115 where the human baseline is 100" matches the data and ARC documentation.
3. **Table 5 arithmetic.** All five rows match the scorecard environment rows exactly; sums 38 levels, 2,008 actions, 0 resets; every scorecard environment has 0 resets. "Final five" order is not encoded in JSON (uncertainty only, not an arithmetic error).
4. **Figure 11 / GB1 numbers.** Table 19 contains seven fractions and matches every quoted R² (0.666193, 0.607403, 0.877903); Table 18 headline split 0.614285/0.883546 is explicitly distinct from Table 19; 119,489/14,936 = 8.00007 → "eight times fewer"; CSV has 149,361 data rows; all Table 19 counts equal round(149,361·f).
5. **Table 4 reference constants themselves.** Feigenbaum δ = 4.66920160910299… (printed estimate 4.66920160872 differs 3.8×10⁻¹⁰, consistent with a high-precision estimate); c=1 free-Dirac and c=1/2 Ising are standard CFT central charges; 0.5307/0.5995 are the fitted large-N GOE/GUE values consistent with Atas et al. (2013); the measured 0.5306 matches 0.5307 to 1×10⁻⁴. The issue is provenance/specification, not that the target constants are wrong.
6. **GUE classification direction.** Companion [3] reports 300-zero spacing histogram comparison (L1 = 0.0489 vs β=2; first 100: 0.0676 vs β=1's 0.1297); "GUE class" is qualitatively supported by [3] even though the 0.6166/0.6168 ratio differs numerically from 0.5995/0.5996/0.60266.
7. **Adenylate kinase arithmetic.** Pearson r recomputed from Table 22 = 0.98373955 → 0.9837 (Fig. 10 caption) and 0.984 (plot/Table 22 rounding); 36.66→20.91 Å rounds to 36.7→20.9 Å; six PDB structures exist with matching titles; 2 chains each → 12 chains; "separate measurements" is explicitly stated. The 12/12 assignment itself remains method-withheld [UNVERIFIED], not contradicted.
8. **Yang–Mills arithmetic.** Limit 4.386490845 = (2π/3)²; final difference 4.386490845−4.386489316 = 1.529×10⁻⁶; boundary condition ψ(x+ℓ)=e^{2πi/3}ψ(x) matches [3] §8; all eight values follow the companion's Lemma 8.2 dispersion formula exactly (this is also the basis of A03-F05, not a numerical arithmetic error). The 4.38649 floor identification is correct; only the 2.193245 "uniform floor" is the issue.
9. **Navier–Stokes values.** 0.5026/0.0142, 97.3%, correlation 0.8065, decay 11.5427→11.2302 and 12.348→9.930 all appear in [36]; main rounding 11.543→11.230 and 12.348→9.930 is correct (11.2302→11.230). [36] §9 does frame OpenAI's construction as an external test; the extra 7-digit attribution precision is flagged only as provenance.
10. **FeMoCo crystallographic context.** PDB 3U7Q header/title confirms *A. vinelandii* nitrogenase MoFe protein; JRNL matches Spatzal et al., Science 334, 940 (2011), DOI 10.1126/science.1214025; ICS ligand contains 7 Fe, 1 Mo, 9 S, 1 C = MoFe7S9C. No error in the PDB citation/composition.
11. **AlphaEvolve opening (§4, p.24).** Reference [6] exists (arXiv:2506.13131v1, 16 Jun 2025), describes an evolutionary coding agent mutating code with evaluator feedback, and reports genuine mathematical/algorithmic discoveries; the mechanism description and "genuine advances on open mathematical and algorithmic problems" are supported by [6]. The "representation boundary" contrast is framing.

---

## 5. Uncertainties and access limits

- **[38] FeMoCo companion unavailable.** No identifier in the reference list; no local file; the 0.000 µHa DMRG claim cannot be checked. Marked `[UNVERIFIED]`, not false.
- **[40] AIX local technical record unavailable.** SK48 timing (70 ms/action; 1–3 s level-0), stall recovery, and final-five quantum-involvement claims rely on it. [21] scorecard is public and verified for outcome counts/scores/action counts only.
- **ARC replay trajectories/frames not retrieved.** JSON has per-level action counts/scores, no action sequences or frame indices. Saved HTML/JS shows replay URLs `/replay/{guid}` and recording API routes, but frame numbers (265, 205, 3500) and screenshots were not independently verified; "final five" order likewise unverified from JSON.
- **OpenAI [37] not in local source mirror.** Only [36]'s description was verified; external URL content/title/date not fetched here.
- **Proprietary Seed IQ methods.** 12/12 blind AdK assignments, GB1 predictor internals, Table 4 derivations, stability/escape process descriptions, and GFTQC claims are `[UNVERIFIED]` by design; not treated as false.
- **Table 4 rows 1–4 have no companion or public derivative.** Could be internal benchmark outputs; values are close to standard constants, but no data/method/source is available in this audit.
- **GB1 exact split/model not published.** Public CSV supports row counts and 93.35% coverage; exact R² replication withheld/unavailable. Table 18 vs 19 80% difference is explained by the paper as separate experiments; not an error.
- **ARC "final five" ordering and quantum attribution** cannot be reconciled from public records alone; A03-F01 is based on the paper's own inconsistent statements plus one-run scorecard evidence, not on any proof that a private second run did not exist.
- **Figure 14 "uniform floor" interpretation** could be an arbitrary visual reference; flagged because it equals half the companion's theorem bound and shares that bound's terminology. No explicit derivation is given in either [3] or the main paper.
- **External reference conventions:** GOE/GUE 0.5307/0.5995 vs 0.53590/0.60266 were cross-checked against Atas et al. (2013); the paper itself cites none. Not used as a standalone error.

---

### Summary of top candidate findings

1. **A03-F01 (Major):** §3.6/Table 5 give contradictory accounts of whether the final-five ARC campaign runs involved quantum computation ("quantum computation participated in solving each game" vs "These levels did not require it. Seed IQ had already completed them on its own"), with no second run/trace in the public scorecard and no evidence for "resolve better still" (37/38 levels already at the 115 cap).
2. **A03-F03 (Medium)** with **A03-F04 (Minor)**: Table 4's "each row is independently checkable" claim is unsupported: no data, system sizes, methods, or citations for the five rows; four rows absent from companions; Riemann `<r̃>` 0.6166 conflicts with companion [3]'s 0.6168 and its GUE 0.5995.
3. **A03-F05 + A03-F06 (Medium):** Figure 14's eight "computed gap" values are exactly the closed-form lattice dispersion \(2L^2(1-\cos(2π/(3L)))\) from companion [3] Lemma 8.2, not evidence of quantum computation; its "uniform floor 2.193245" is exactly half the companion's proved cutoff-uniform floor \((2π/3)^2=4.386490845\), and the final value lies 1.529×10⁻⁶ below that true floor.
4. **A03-F07 (Medium):** FeMoCo's only quantitative claim ("0.000 µHa" agreement with DMRG) rests on unlocatable companion [38] (no identifier/DOI) and an undefined precision.
5. **A03-F08, F09, F10, F11, F12 (Minor):** ARC "exceeded the human baseline" omits 7/183 sub-baseline levels; KaiB variance 9.22×10⁻²⁵ is undefined/unprovenanced; GB1 exact split not reproducible from public CSV; NS 7-digit attribution exceeds [36]; and citation identifiers are missing for local records/Table 4 benchmarks.

**Errors rejected after verification:** ARC totals/cap/mean/date arithmetic; Table 5 sums; GB1 counts, 8× comparison, and Table 18/19 separation; AdK r=0.9837/0.984 and 36.7→20.9 Å; YM limit/difference and boundary condition; NS 97.3%, r=0.8065, and decay values; FeMoCo PDB 3U7Q/Spatzal citation/composition; AlphaEvolve [6] mechanism/citation.
