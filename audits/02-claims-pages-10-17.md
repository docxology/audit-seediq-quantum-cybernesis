# A02 — Claims audit of pages 10–17 (§2 benchmarks; §3 Seed IQ, AMAC, zero-communication, recursive updating, scientific capability, Table 3, Figures 5–9)

**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, 65 pp.
**Slice:** Printed pp. 10–17 (end of §1; §2; §3.1–3.4; Figures 5–9; Table 3; p. 16–17).
**Report ID prefix:** `A02-`.
**Proprietary boundary:** Seed IQ governance, operator construction and verification methods are withheld. Withheld internals are marked `[UNVERIFIED]`, not false; no reconstruction was attempted. This report audits public assertions, definitions, arithmetic, citations, and checkable external evidence.

---

## 1. Scope, methods, and sources actually examined

### 1.1 Sources used

| Source | Locator / file used | Purpose |
|---|---|---|
| Main paper pp. 10–17 | `pages/page-10.txt` … `page-17.txt`; `source-layout.txt` | Primary claims under audit; cross-checks against later sections |
| Main paper pp. 18–62 | `source-layout.txt` | Internal consistency only (GB1 §11/appendix C; KaiB/AdK §7–10/appendix A–E; math §4; FAQ p. 57–59; Table 1/2 p. 5–6) |
| AlphaEvolve white paper [6] | `arxiv/alphaevolve.txt` (arXiv:2506.13131) | AlphaEvolve characterisation, rank-48, sums/differences B.6 |
| Georgiev, Gómez-Serrano, Tao, Wagner, *Mathematical Exploration and Discovery at Scale* | `arxiv/mathexplore.txt` (arXiv:2511.02864v3) | Problems 6.39/6.40/6.43/6.44; 380 hinted; 1.1479 U1; LABS absent |
| Dream-RSI [9] | `arxiv/dream_rsi.txt` (arXiv:2609.14858v2) | 162× claim context, replay simulator, policy recursion |
| Bellec–Fritz | `arxiv/bellec_fritz.txt` | Beat-the-average comparison context |
| GB1 data | `data/gb1/four_mutations_full_data.csv`, `FLIP-README.md` (149,361 rows) | Dataset size, missingness, exact ANOVA recomputation, FWAA/WT |
| PDB structures | `pdb/{2QKE,5JYT,4AKE,1AKE,1ANK,2ECK,1E4V,1E4Y,1D3Z,2LCL,1J9O,2JP1}.pdb` | Sequence alignment, Kabsch RMSD, chain/model counts, mutations, contact turnover |
| ARC scorecard | `arc-scorecard.json` | Verify 100.0 / 25 environments / 183 levels / 6,921 actions |
| FLP theorem [12] | Fischer, Lynch & Paterson, *J. ACM* 32(2):374–382 (1985), primary PDF/ACM abstract | Exact hypotheses and conclusion |
| AlphaFold 2 / AlphaFold 3 | Jumper et al., *Nature* 596:583–589 (2021); Abramson et al., *Nature* 630:493–500 (2024) plus supplementary Table 3 / inference docs | Training data, output multiplicity, triangle operations |
| Chakravarty & Porter [25] | *Protein Science* 31(6):e4353 (2022), abstract/results | AlphaFold2 fold-switching failure |
| Tseng et al. [33] / RCSB 5JYT–2QKE metadata | PDB headers and RCSB/PMC pages | KaiB fold switch, 5JYT engineered mutant, 2QKE wild type |

### 1.2 Methods

- **CogSecSkills `citation-integrity`:** compared every quoted/paraphrased numerical or conceptual assertion against its cited source/excerpt; flagged omitted qualifiers (e.g., "hinted" 380; FLP determinism/asynchrony/crash qualifiers; 5JYT mutation status).
- **CogSecSkills `claim-provenance`:** traced benchmark claims to earliest visible source: mathexplore (Georgiev et al., Problem 6.40/6.44) rather than white paper [6]; Dream-RSI's 162× to the Lasso task vs SimpleTES; KaiB "one sequence" to two different PDB constructs; Ruzsa 1.188048 to an unnormalised log-cardinality ratio.
- **CogSecSkills `source-credibility`:** separated primary experimental/crystallographic records and primary papers from same-author self-reported operator results; treated withheld Seed IQ mechanisms as one non-independent evidence stream `[UNVERIFIED]`.
- **Independent computations `[DERIVED]`:**
  1. Parsed Cα coordinates and SEQRES/SEQADV; Kabsch superposition; exact sequence identity; chain/model counts.
  2. Contact maps (Cα/Cβ, cutoffs 5–12 Å, minimum sequence separation 2–4, Jaccard turnover) against paper's 70% (KaiB) / 21% (AdK) values.
  3. Exact orthonormal ANOVA on the 20⁴ GB1 grid with observed-mean completion; reproduced paper's raw fractions exactly.
  4. Synthetic mean-imputation counterexample using the exact GB1 mask: true additive-only and additive+pairwise landscapes (≥3-body variance exactly zero) become ~1.8% (additive-only) and ~4.6% (additive+pairwise) ≥3-body after mean filling; measured structured missingness by site/level.
  5. Arithmetic: 10,639/160,000; 93/98 identity; 4⁶ = 4,096; log-ratio 1.188048; Gyarmati bound inversion; FWAA/WT ratio; AdK Pearson r; ARC totals.
- **Evidence labels:** `[OBSERVED]` directly in paper/primary record; `[DERIVED]` independent calculation or direct logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` depends on withheld material.
- **Severity rubric:** Critical = invalidates a headline thesis/public claim; Major = material load-bearing error/overstatement substantially weakening a central claim; Medium = local error/gap; Minor = metadata/typography/notation/isolated citation issue.

---

## 2. Claim-by-claim assessment

### 2.1 p. 10–11 — end of §1 and §2 system characterizations

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered in main | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A02-T01 | p.10, §1 end | "Run repeatedly on molecular biology the loop produces one escalating program—states, interaction structure, dynamics, inversion—and that escalation is specific to this domain while the loop producing it is not." | Results §7–13 | `[INFERENCE]` | **partial** | Narrative synthesis of two domains; no comparative test of domain-specific escalation. |
| A02-T02 | p.10, §2 opening | "What each system is, and what each returns. The comparison is stated precisely so that no claim depends on a loose characterisation." | Prose definitions | `[OBSERVED]` | **partial** | Definitions are prose simplifications (AF output multiplicity/training, Dream-RSI task-specific 162×); "against AlphaFold" is not a head-to-head evaluation. |
| A02-T03 | p.10, §2 | "AlphaFold 2 and AlphaFold 3 … supervised deep-learning systems — AlphaFold 3 with a diffusion-based structure module — trained on the Protein Data Bank. Given a sequence, they return one predicted structure with per-residue confidence." | [27,5] | `[OBSERVED]` + external primary | **partial** | AF3 training mixture is ~50% PDB / ~50% model-generated distillation (Table 3, Abramson 2024); AF2 used PDB + self-distillation plus MSA databases. AF2 emits 5 ranked models; AF3 emits 5 structures by default (paper used best of 25 samples). AF3 inputs include complexes/nucleic acids/ligands, not only one sequence. Core "diffusion structure module" and confidence output are correct. |
| A02-T04 | p.10, §2 | "What they return is therefore a single member of the answer class they were trained to produce." | [27,5] | `[OBSERVED]` | **partial** | True for the top-ranked predicted set, but models generate multiple structures/samples and confidence maps; "single" is an output convention, not an expressibility limit. |
| A02-T05 | p.10, §2 | "AlphaEvolve … an evolutionary coding agent: a language model proposes mutations to a program that constructs a candidate object, an automated evaluator scores each candidate, and higher-scoring programs are retained. What it returns is the best construction found within a construction space and scoring function fixed in advance — a lower bound." | [6] | `[OBSERVED]` + primary | **partial** | Core pipeline description accurate. "A lower bound" is orientation-dependent: for minimisation benchmarks (rank-48 matrix mult; packings) an achieved construction is an upper bound on the optimum; evolving code also makes the program space open-ended rather than a fixed construction space. |
| A02-T06 | p.10, §2 | "Dream-RSI (Zheng et al., 2026) [9] adds recursive self-improvement to that loop, learning from prior search history to improve the policy that decides what to try next, and reporting up to 162× fewer agent calls. What it returns is the same class of object as the search it accelerates, obtained more cheaply." | [9] | `[OBSERVED]` + primary | **partial** | 162× verified in Dream-RSI abstract but specifically "using up to 162× fewer agent calls than SimpleTES" on the Lasso path solver, not on the mathematics benchmarks or any single universal baseline. Architecture description (replay worlds, exploration-policy code) accurate. |
| A02-T07 | p.10, §2 | "Why this is a limit and not a shortfall. Each system is at the frontier of its paradigm, and none of the three is beaten here by being outmatched at its own operation. They are bounded by what their operation can establish." | Argument | `[INFERENCE]` | **overclaim** | No AlphaFold 2/3 run, no AlphaEvolve run, no Dream-RSI run against the paper's benchmarks; "limit" is asserted philosophically, not measured on these systems. |
| A02-T08 | p.10, §2 | "A prediction returns a member of a fixed answer class, so when the correct answer is of a different kind — two folds rather than one — accuracy cannot repair it." | Conceptual | `[INFERENCE]` | **overclaim** | A set/ensemble of coordinates is expressible by a generative model (AF3 diffusion samples; AF2 returns 5 models); AF2's empirical failure on fold switchers is documented [25], but "different kind" is a framing, not a formal impossibility. |
| A02-T09 | p.10, §2 | "A search returns a construction, so however good that construction is, failing to find a better one is not a proof that none exists." | Conceptual | `[DERIVED]` | **supported** | True for stochastic/evaluator-guided heuristic search; exhaustive/complete search would be an exception, which the paper later acknowledges and uses for LABS/discrepancy-1. |
| A02-T10 | p.10, §2 | "Recursive self-improvement returns the search's own class of object more cheaply, and reinforcement learning improves a policy over a state space, action set and reward fixed in advance; neither changes what can be established." | Conceptual | `[INFERENCE]` | **partial** | Standard RL framing; however proof-generating RL/search systems can establish formal statements if verification is in the reward/spec; not tested here. Dream-RSI indeed returns constructions. |
| A02-T11 | p.10, §2 | "Quantum Cybernesis is better because it operates on what these hold fixed, and because it does not reach an answer the way a search does." | Assertion | `[INFERENCE]` | **overclaim** | Depends on unproven architecture and on a comparison that was not run against AF 2/3 or AlphaEvolve/Dream-RSI on matched tasks. |
| A02-T12 | p.10, §2 | "A search proposes candidates and keeps those that score higher, so what it can establish is limited to what proposing and scoring establishes. Governed computation does not propose candidates at all. It discovers the attractor." | Hopfield [18], Ackley et al. [19] | `[UNVERIFIED]` | **overclaim** | Mechanism withheld. Later results use "full exhaustion in 33 committed steps" and exhaustive verification over admissible states (§4.4), which is still state enumeration under governance; distinction is semantic and unverified. |
| A02-T13 | p.10, §2 | "The notion is the one established in machine learning by Hopfield (1982) [18] and carried into the energy-based line by Hinton and colleagues (Ackley et al., 1985) [19]: a system whose dynamics converge to stable states, so that computation is performed by settling into one rather than by enumerating possibilities." | [18,19] | `[OBSERVED]` | **supported** (lineage) | Citations exist and support the energy-based stable-state lineage; note Hopfield networks have spurious stable states and Boltzmann machines use stochastic sampling, which does not support the later "nothing sampled" claim. |
| A02-T14 | p.10, §2 | "Here that stable state is the value that decides the question — and that value is admitted only if it satisfies the conditions set for it… this asks what state the system is compelled to occupy." | Governance assertion | `[UNVERIFIED]` | **unverified** | No public definition of admissibility or proof that global settling finds the deciding value; proprietary. |
| A02-T15 | p.10, §2 | "Nothing is sampled, nothing is guessed, and no part of the space is swept blindly — the admissible set is constituted before the fact, so states outside it are never entered. How that governance is carried out is proprietary and not disclosed here." | Disclosure | `[UNVERIFIED]` | **unverified** | Proprietary boundary; later quantum execution and exhaustive verification may involve sampling/enumeration in ordinary senses; internal meaning undisclosed. |
| A02-T16 | p.10, §2 | "Seed IQ determines what would settle the question, judges whether its current representation can contain that answer and reforms it when it cannot, executes the exact computation that forms what is needed — through governed fault-tolerant quantum computation where that exceeds classical reach — admits the result only when it holds, and continues from the scientific state that result creates." | Architecture | `[UNVERIFIED]` | **unverified** | Capability claim; proprietary; not independently checkable. |
| A02-T17 | p.10, §2 | "That is why it returns two folds where a predictor returns one structure, recovers interaction structure provably outside an entire model class, and returns proofs of optimality and impossibility where a search returns candidates." | Results claims | `[UNVERIFIED]`/`[DERIVED]` | **partial** | "Entire model class" is the linear additive-plus-pairwise ANOVA class, not all predictors; KaiB result's "one sequence" framing is false (A02-02); math attribution has errors (A02-06/07). |
| A02-T18 | p.10–11, §2 | "The benchmarks span two domains and all three systems. In molecular biology, against AlphaFold, they test state organization, motion and interaction structure against public structural and fitness data." | Structural/fitness data; [25,30,31,33,35] | `[OBSERVED]` | **contradicted** | No AlphaFold 2/3 evaluation is reported on any benchmark: GB1 comparator is a fitted additive/pairwise model (p.12 itself: "not an AlphaFold inference score"); AdK is compared with structural measurements only; KaiB cites published AF2 fold-switch limitation [25] only. "Against AlphaFold" is a paradigm contrast, not a benchmark comparison. |
| A02-T19 | p.10–11, §2 | "In mathematics, against AlphaEvolve and the recursive-search system Dream-RSI, they are the problems from AlphaEvolve's own released suite, scored by exact integer or rational verification rather than a sampled evaluator. The constructed higher-order recovery example in §12 supplies an additional controlled test with known ground truth." | [6,9]; §4/§12 | `[OBSERVED]` | **partial** | Problems 6.39/6.40/6.44 are from Georgiev et al. arXiv:2511.02864 (uncited); LABS is not in AlphaEvolve's suite and AlphaEvolve "never attempted LABS" (§4.2); Dream-RSI was not run on any benchmark; AlphaEvolve's evaluators for these problems are deterministic/exact on rounded integer candidates, not merely "sampled"; exactness of all Seed IQ witnesses not publicly certifiable. |
| A02-T20 | p.11, §2 | "This section states what each benchmark is and how it is scored; the detailed mathematics results appear in Section 4." | — | `[OBSERVED]` | **partial** | Scope/mapping statement; list is incomplete/inaccurate (omits 6.39 later, includes LABS as AlphaEvolve's). |

### 2.2 p. 11–12 — KaiB, AdK, GB1, generalization panels, mathematics benchmarks, reference comparisons

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered in main | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A02-T21 | p.11, §2 | "KaiB is the circadian-clock protein of Synechococcus/Thermosynechococcus. It interconverts between two folds that share 94.9% sequence identity, with a backbone separation of 9.21 Å and 70% of its contact map rewritten between them—a whole-domain refold, not a hinge (Tseng et al., 2017) [33]." | [33]; PDB 2QKE/5JYT | `[OBSERVED]` + `[DERIVED]` | **partial** | Independently verified: 98 common Cα; 93 identical = 94.898%; Kabsch RMSD 9.21045 Å; 70% turnover reproduced (Cα <8 Å, |i−j|≥3, Jaccard = 0.703). But the two states are not one sequence: see A02-T22/A02-02. Citation to Tseng 2017 appropriate. |
| A02-T22 | p.11, §2 | "This is the sharpest available test of the answer-type limit, because one sequence has two correct answers." | Fig. 28 | `[OBSERVED]` + PDB metadata | **contradicted** | 2QKE is wild-type KaiB (six crystal chains); 5JYT is an engineered "foldswitch-stablized" quintuple mutant (Y8A, N29A, G89A, D91R, Y94A; 20 NMR models). They share 94.9% identity, not 100%; the paper never discloses the five mutations. See Finding A02-02. |
| A02-T23 | p.11, §2 | "We supply 26 experimentally determined conformers—6 ground-state chains and 20 NMR models of the switched fold—with the labels identifying which is which removed. The coordinates are given; what is withheld is the assignment." | PDB 2QKE/5JYT | `[OBSERVED]` | **supported** | Counts verified: 2QKE has chains A–F (6); 5JYT has 20 MODELs. Caveat: six chains are copies in one crystal structure and 20 models are one NMR ensemble of a mutant; not 26 independent experimental determinations; mutations omitted. |
| A02-T24 | p.11, §2 | "This tests whether the number and organization of states can be recovered from an unlabeled ensemble, which is a different question from predicting previously unavailable coordinates from sequence alone." | Design statement | `[OBSERVED]` | **partial** | As stated, the task is ensemble organization; because the ensemble mixes WT and engineered mutant, it is not a pure same-sequence fold-switch test. |
| A02-T25 | p.11, §2 | "Scored on: how many folds are reported, whether the 26 are partitioned correctly, and whether the measured separation matches 9.21 Å." | Protocol | `[OBSERVED]` | **supported** | Protocol statement matches later reported 26/26, 2 folds, 9.01 vs 9.21 Å; operator outputs themselves proprietary [UNVERIFIED]. |
| A02-T26 | p.11, §2 | "Adenylate kinase opens and closes over its substrate by a rigid-body domain motion (Müller & Schulz, 1992; Müller et al., 1996) [30, 31]: a 7.1 Å excursion but only 21% contact turnover." | [30,31]; PDBs | `[OBSERVED]` + `[DERIVED]` | **supported** | 4AKE vs 1AKE Cα Kabsch RMSD = 7.1307 Å; contact turnover reproduced as 20.6% (Cα <8 Å, |i−j|≥3, Jaccard; Cβ 8 Å, sep≥3 = 20.5%). Metric is not defined in the paper; see A02-14. Mechanism refs appropriate. |
| A02-T27 | p.11, §2 | "It is the necessary complement to KaiB, because a method that answers 'two states' to every flexible protein has learned nothing." | Rationale | `[INFERENCE]` | **supported** | Sound control rationale; later AdK result returns one basin / hinge. |
| A02-T28 | p.11, §2 | "Scored on: recovery of the open–closed axis from unlabeled chains, and—the harder question—whether the change is correctly graded a hinge rather than a second fold." | Protocol | `[OBSERVED]` | **supported** | Protocol; later 12/12 uses 12 chains from six PDB entries (4AKE, 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK), including two engineered mutants (1E4V G10V; 1E4Y P9L) and five ligand-bound closed states. |
| A02-T29 | p.11–12, §2 | "The four-site B1 domain of protein G has 20⁴ = 160,000 possible variants, with 149,361 measured by deep mutational scanning (Wu et al., 2016) [35]." | [35]; public CSV | `[OBSERVED]` + `[DERIVED]` | **supported** | CSV has 149,361 unique four-letter variants; 160,000 = 20⁴; coverage 93.35%; Wu et al. eLife 2016 matches. |
| A02-T30 | p.12, §2 | "A full-grid decomposition, with the 10,639 unmeasured entries (6.65%) filled by the observed mean, determines the exact order-by-order variance of that completed landscape." | Public data | `[DERIVED]` | **supported** (completed grid only) | Arithmetic 160,000−149,361 = 10,639; 6.649%. Independent orthonormal ANOVA on mean-completed grid reproduces raw fractions exactly: 0.185603, 0.429308, 0.308366, 0.076723; orders ≥3 = 0.385089. |
| A02-T31 | p.12, §2 | "a mean-filled entry carries zero deviation and so contributes no interaction variance at any order, so the higher-order share it yields is a lower bound on the true landscape's, not an inflation of it." | Completion argument | `[DERIVED]` | **contradicted** | False as mathematics: mean-filled cells have zero cell deviation but change projections onto all order components. With the exact GB1 missing mask, true additive-only and additive+pairwise landscapes (true ≥3 variance 0) yield ~1.8% and ~4.6% ≥3-body share respectively after mean filling. Completion choice also shifts reported share. See Finding A02-03. |
| A02-T32 | p.12, §2 | "models fitted to measured variants are evaluated under an 80/20 train/test split, every model scored on the identical split, so the gain of the order-≤ 3 model over the pairwise comparator reflects retained higher-order structure and cannot be an artefact of an easy split, which would lift all models together." | Tables 9/18/19 | `[OBSERVED]` + `[INFERENCE]` | **partial** | Scores are internally consistent (0.1994 → 0.6143 → 0.8835 on 149,361×80/20). But "easy split would lift all models together" is not a valid argument: split composition can favour higher-capacity order-≤3 differently from pairwise; no split seed/generation/model specification is reported. |
| A02-T33 | p.12, §2 | "The decomposition establishes a representation boundary — a bound that is a theorem of the completed landscape, independent of any split; held-out R² measures the predictive gain from retaining higher-order interactions." | Theorem 1 (§11) | `[DERIVED]` | **supported** (conditional) | Projection bound is valid for order-≤2 linear/sum-of-site-terms functions on the completed grid under uniform measure; conditional qualifier "completed landscape" is crucial; held-out score is separate measure (paper later admits). |
| A02-T34 | p.12, §2 | "Two further panels test that neither result is a single-system artifact: a five-protein family spanning rigid, hinge, and refold behaviour (ubiquitin, RfaH-CTD, adenylate kinase, KaiB, lymphotactin) for the severity grading, and seven complete empirical landscapes—microbial fitness, a β-lactamase [34] (Weinreich et al., 2006), an E. coli population [28] (Khan et al., 2011)—for the interaction-order structure." | Fig. 31/33; PDB refs in appendix | `[OBSERVED]` | **partial** | Five-protein panel uses PDB entries only in appendix; seven-landscape panel: five of seven (yeast growth/mating/sporulation, Krug 1/2) have no citations, accessions, sizes, or decomposition details; "complete empirical" unverified; "microbial fitness, a transcription factor, and protein binding" (p.42) does not clearly identify a transcription factor among Fig. 33's labels. |
| A02-T35 | p.12, §2 | "Four problems from AlphaEvolve's released suite." | [6] | `[OBSERVED]` | **contradicted** | LABS is not in the 67-problem suite of Georgiev et al. (mathexplore) and §4.2 itself says "AlphaEvolve never attempted LABS"; the four listed omit beat-the-average (Problem 6.39), which §4.1 later counts. |
| A02-T36 | p.12, §2 | "Erdős discrepancy (Problem 6.40): the longest ±1 sequence whose every homogeneous arithmetic-progression partial sum stays within a fixed bound; scored on sequence length (AlphaEvolve reached 380)." | [6]; mathexplore | `[OBSERVED]` + primary | **partial** | Definition correct (bound 2 stated later); 380 is the **hinted** result — mathexplore: 200 unguided, 380 "with this hint" (multiplicative/approximately multiplicative). Problem number 6.40 is from uncited Georgiev et al. arXiv:2511.02864, not [6] (white paper contains no discrepancy result or 380). |
| A02-T37 | p.12, §2 | "Rank-48 matrix multiplication: a 4 × 4 complex product carried out in 48 general multiplications; scored on arithmetic-operation count and, here, on exact verification of all 4,096 tensor coefficients." | [6] | `[OBSERVED]` + primary | **supported** | AlphaEvolve white paper Table 2: rank 48 for ⟨4,4,4⟩ complex-valued; 4^6 = 4,096 tensor coefficients (16×16×16). Later "404 additions / 112 linear forms" correctness not independently checked here. |
| A02-T38 | p.12, §2 | "Low-autocorrelation binary sequences (LABS): the sequence of each length that minimizes sidelobe energy; scored on merit factor and, here, on proven optimality." | — | `[OBSERVED]` | **partial** | Definition is fine (F = n²/(2E*)); but not an AlphaEvolve-suite problem; "proven optimality" n=3–27 is exhaustive verification reported by authors (later §4.2), not a standard baseline. |
| A02-T39 | p.12, §2 | "Sums and differences (Ruzsa dilatation): a set maximizing log |A − A| / log |A + A|; scored on the ratio and the scale at which it is verified." | [6] | `[DERIVED]` + primary | **contradicted** | AlphaEvolve's Problem 6.44 objective is not this ratio: it is Gyarmati's C6.44 ≥ 1 + log(|U−U|/|U+U|)/log(2max U+1); AlphaEvolve's 2003-element U1 gives 1.1479 (and 54,265-element U2 gives 1.1584), not 1.188048. For C6.43 = log ratio objective, known simplex lower bound is log(1+√2)/log 2 = 1.2715 > 1.188048. See Finding A02-07. |
| A02-T40 | p.12, §2 | "Dream-RSI is the recursive-search baseline for problems of this kind — it makes such a search dramatically cheaper (162× fewer agent calls) without changing what a search can establish." | [9] | `[OBSERVED]` | **overclaim** | Dream-RSI was not evaluated on these math problems; 162× is "up to" on the Lasso task vs SimpleTES; later Fig. 20 explicitly says panels "do not report a matched runtime comparison." |
| A02-T41 | p.12, §2 | "Every Seed IQ figure is proven by exact integer or rational arithmetic; nothing sampled stands in for a proof." | — | `[OBSERVED]` | **partial** | Applies to math witness figures maybe; not to biological R²/energies or quantum runs; later "maximum numeric error 0.0" / "machine precision" is floating-point verification; scope ambiguous and unverifiable. |
| A02-T42 | p.12, §2 | "Published fold-switch studies document limitations of AlphaFold 2 on alternate folds [25] (Chakravarty and Porter, 2022)." | [25] | `[OBSERVED]` + primary | **supported** | Chakravarty & Porter 2022 tested 98 fold-switching proteins; AF2 captured one conformation but not the other in 94%; captured switching in 8/93; high confidence for 74% of switching residues. Accurate. |
| A02-T43 | p.12, §2 | "A single structural prediction does not itself report a blind ensemble partition or a hinge-versus-refold classification." | Conceptual | `[OBSERVED]` | **supported** | True of standard AlphaFold output; a predictor plus downstream analysis could support classification, but not in its native output. |
| A02-T44 | p.12, §2 | "GB1 supplies a numerical comparison against the stated additive-plus-pairwise predictor; its score is not an AlphaFold inference score. The results tables identify these different comparisons explicitly." | Tables 9/13 | `[OBSERVED]` | **supported** | Honest correction; but it directly conflicts with p.10 "against AlphaFold" and with abstract/Table 1/Table 2/p.29 pairwise labels (see A02-01, A02-09). |
| A02-T45 | p.12, §2 | "The constructed higher-order recovery example in §12 supplies an additional controlled test with known ground truth." | §12 | `[OBSERVED]` | **supported** | Synthetic controlled example; not independent biological evidence; fine as controlled test. |

### 2.3 p. 12–14 — §3.1 Seed IQ, Active Inference, AMAC, zero-communication; §3.2

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered in main | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A02-T46 | p.12, §3.1 | "Seed IQ is what enables Quantum Cybernesis — the cross-domain architecture for Higher-Order Intelligence in which the intelligence reasons about and reforms its own representation, determines what would resolve its objective, governs the computation required to establish it, admits results under its own constraints, and recursively changes its knowledge, representation, capability, and subsequent actions from those results." | Architecture prose | `[UNVERIFIED]` | **unverified** | Definitional claim; no formal specification or external mechanism. |
| A02-T47 | p.12, §3.1 | "Its reasoning is Active Inference in the lineage of Friston's Free Energy Principle [10] (Friston, 2010), extended beyond the variational formulation: no variational approximation, no factor graphs, no sampling — the governed engine is deterministic." | [10] | `[OBSERVED]` + external primary | **partial** | Friston 2010 supports active inference/FEP lineage; it does not support "no variational approximation, no factor graphs, no sampling" or deterministic engine — that is an unrecognised extension claimed by this paper. "No sampling" is in tension with QPU execution elsewhere (not verifiable here). |
| A02-T48 | p.12, §3.1 | "It is an adaptive intelligence organized through Adaptive Multiagent Autonomous Control (AMAC), and governed by steering rather than correction — the admissible set constituted before the fact, so no agent's output is committed until it holds." | Architecture | `[UNVERIFIED]` | **unverified** | Proprietary mechanism. |
| A02-T49 | p.12, §3.1 | "Purpose-specific autonomous agents each maintain a live scientific world model of the portion of the system they govern. In molecular biology, scopes can include conformers, residues, interaction structure, dynamics and design. The allocation follows the problem; the architecture is not restricted to these particular roles." | Architecture | `[UNVERIFIED]` | **unverified** | No public agent inventory, roles, or world-model specification. |
| A02-T50 | p.12–13, §3.1 | "The whole is constituted by these agents operating in a shared field of priors, dynamics and constraints. Their local changes alter the conditions under which the collective proceeds. Coherence arises through those shared dynamics, without a central reasoning controller or direct agent-to-agent instruction passing." | Architecture | `[UNVERIFIED]` | **unverified** | Coherence mechanism not formalised; "without direct instruction passing" is compatible with indirect broadcast in next clause. |
| A02-T51 | p.13, §3.1 | "This coordination is one of Seed IQ's breakthroughs: it is zero-communication." | Architecture claim | `[OBSERVED]` | **contradicted** (with next clauses) | The same paragraph states there is "continuous broadcast of committed beliefs, error terms, and objects into the shared state" — that is communication/information transfer by ordinary usage. See Finding A02-05. |
| A02-T52 | p.13, §3.1 | "Classical multiagent systems negotiate coherence through messages — consensus and gossip protocols whose traffic grows as O(n²) in the number of agents, and which the Fischer–Lynch–Paterson theorem proves cannot even guarantee asynchronous agreement when a single participant may fail [12]." | [12] | `[OBSERVED]` + external primary | **overclaim** | FLP requires deterministic asynchronous message-passing, reliable links, one **crash** fault; proves no protocol guarantees consensus (termination+agreement+validity) in a fair run, not that all "agreement" fails; randomized/synchronous/partial-synchrony/failure-detector protocols can solve it. FLP says nothing about traffic; leader-based consensus can use O(n) messages per decision; gossip can be O(n log n) randomized/2n−4 telephone gossip; only naive all-to-all is O(n²). See Finding A02-04. |
| A02-T53 | p.13, §3.1 | "AMAC's agents never negotiate, because coherence is not produced by communication at all: every agent works only locally, under the same governance and the same shared constraints, and the coherent collective state those constraints admit is unique — so independent agents arrive at it independently, without an agent ever addressing another or even being aware of the others at the protocol level." | Architectural assumption | `[UNVERIFIED]` | **overclaim / unverified** | Uniqueness of admissible state is asserted, not proved; uniqueness of a fixed point does not imply convergence of independent local dynamics from arbitrary initial states (unique equilibrium can be unstable or local dynamics may cycle). Conflicts with "broadcast into shared state", "locked into shared state for every other agent to build on" (p.16), and with p.51–52 divergent local models / contrary evidence forcing shared-model reform. See Finding A02-05. |
| A02-T54 | p.13, §3.1 | "The only traffic that exists is the continuous broadcast of committed beliefs, error terms, and objects into the shared state — O(n), one broadcast reaching n agents — and as the system stabilizes there is less and less to expose, so even that subsides toward O(1): silent consensus, a coherent collective being a quiet one. It never explodes to quadratic, at any number of agents." | Architecture accounting | `[DERIVED]` | **contradicted** | Internal accounting inconsistent: one broadcast reaching n agents is O(n) deliveries; if all n agents continuously broadcast to n agents, total is O(n²). One broadcast per cycle (O(n)) cannot become O(1) deliveries unless no broadcast reaches n agents; O(1) vs O(n) counts different units (events vs deliveries). "Never quadratic" not established by shared state description. p.52 repeats "subside from O(n) to O(1)." |
| A02-T55 | p.13, §3.1 | "The scientist supplies physical priors, observations and a structured objective. Seed IQ determines the quantity that would resolve that objective and whether its current representation can contain the answer. For KaiB, the decisive quantity is the number of folds. For GB1, it is the interaction order carrying the fitness signal." | Task narrative | `[UNVERIFIED]`/`[OBSERVED]` | **partial** | Task descriptions match later §8/§11; general "determines quantity" is post-hoc narration without method. |
| A02-T56 | p.13, §3.1 | "The quantity is problem-dependent, and the same operation covers cases that look unrelated: it is a state multiplicity in one problem, an interaction order in another, and elsewhere a coordinate that tracks a physical transformation, an exact witness for a construction, the bound that excludes anything better, or a spectral or geometric quantity that discriminates between competing mechanisms." | Examples | `[INFERENCE]` | **unverified** | Category catalogue; not demonstrated by public method; different mathematical objects grouped by narrative. |
| A02-T57 | p.13, §3.1 | "The operation is therefore scientific question → deciding quantity → the computation that forms it, rather than input → model → prediction." | Architecture | `[UNVERIFIED]` | **partial** | Conceptual contrast; no formal procedure for mapping question to quantity. |
| A02-T58 | p.13, §3.1 | "Those are determinations about the formulation of the problem, before a final structural or functional answer is produced." | Architecture | `[INFERENCE]` | **partial** | Narrative; no independent trace of pre-answer decisions. |
| A02-T59 | p.13, §3.1 | "Three capabilities remain active together: scientific reasoning, assessment of the representation, and governance of computation. A result is useful only when it enters the agents' scientific world models and changes what can be determined next. The architecture therefore includes both an execution capability and the intelligence that decides how its results matter." | Architecture | `[UNVERIFIED]` | **unverified** | Proprietary; not testable externally. |
| A02-T60 | p.13, §3.2 | "A trained predictor such as AlphaFold answers by evaluating a fixed learned model: it returns the one kind of answer that model can express, and no other." | AF comparison | `[OBSERVED]` + external | **overclaim** | AF2 returns 5 ranked structures; AF3 returns 5 diffusion structures by default (25 candidates in paper); generative/ensemble predictors can express sets. "No other" is too strong; only the default top-ranked coordinate output is singular. |
| A02-T61 | p.13, §3.2 | "Seed IQ does something a predictor does not — before answering, it judges whether the kind of answer the model can produce actually fits the question, and changes the representation when it does not." | Architecture | `[UNVERIFIED]` | **unverified** | Claim about internal decision process; no public trace. |
| A02-T62 | p.13, §3.2 | "KaiB needs an account of two folds and how they are organized, so a single predicted structure is the wrong kind of answer, not merely a worse one." | AF comparison | `[INFERENCE]` | **overclaim** | A model can output a set/distribution; AF3 samples multiple structures; what fails is trained objective/output convention and empirical fold-switch capability, not in-principle expressibility. Also the KaiB benchmark mixes two sequences (A02-02). |
| A02-T63 | p.13, §3.2 | "The GB1 landscape has interactions among three and more sites acting together, so a model written only in pairwise terms has no slot for them at all. In each case Seed IQ replaces the inadequate representation before it continues." | Theorem 1 | `[DERIVED]` | **partial** | True for the additive-plus-pairwise function class; not a statement about AlphaFold, whose Evoformer/Pairformer contains explicit triangle (triple-residue) operations. Paper p.8 itself concedes AF3 pair representations in a nonlinear architecture are not an additive-plus-pairwise function. |
| A02-T64 | p.13, §3.2 | "A pairwise model can be made larger and fit its pairwise part better, but it still has no term for a three-site interaction — that structure is outside what the model can express, and no amount of parameters or training data adds it." | Theorem 1 | `[DERIVED]` | **supported** | True if "pairwise model" is constrained to linear sums of ≤2-site basis functions; if nonlinear transformations/features of pairwise scores are allowed, class escapes (paper later notes this in §11). |
| A02-T65 | p.13, §3.2 | "the held-out GB1 comparison — R² = 0.614 for the pairwise model versus 0.884 once three-site terms are included, scored on the same split — measures what that change is worth." | Table 18 | `[OBSERVED]` | **supported** | Matches Table 18 (0.614285; 0.883546; rounded). Causal claim "measures what that change is worth" is model-comparison, not controlled feature attribution; split details absent (A02-13). |
| A02-T66 | p.13, §3.2 | "Seed IQ does not use a language model to interpret or produce any of the committed results in this paper." | Disclosure | `[UNVERIFIED]` | **unverified** | Internal pipeline undisclosed; cannot verify absent logs. |
| A02-T67 | p.13, §3.2 | "Two things are done with GB1, and they are kept separate: the exact k-body decomposition, which measures directly what interaction structure the landscape contains … and the held-out prediction experiment, in which additive, pairwise, and three-site models are fitted to a training partition and scored on unseen variants." | Tables 17–18 | `[OBSERVED]` | **partial** | Separation conceptually clear; "measures directly what the landscape contains" applies only to the mean-completed grid; see A02-03. |
| A02-T68 | p.14, §3.2 | "The first says which structure is there; the second measures how well a predictor that includes it does." | — | `[INFERENCE]` | **partial** | First is completed-landscape decomposition, not directly observed landscape. |

### 2.4 p. 14–16 — §3.3 recursive updating; §3.4 scientific capability

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered in main | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A02-T69 | p.14, §3.3 | "Each committed result changes three aspects of the continuing investigation: Knowledge … Representation … Working form … The third effect is the consequential one: the system does not merely learn more about an unchanged problem, it changes what computation should happen next." | Narrative | `[UNVERIFIED]` | **partial** | Conceptual framework; no measured evidence of working-form change beyond staged narrative. |
| A02-T70 | p.14–15, §3.3 | "Establishing that KaiB requires two states makes a question meaningful that could not be posed before — what connects them — which requires a reaction coordinate; once that coordinate exists, the unsampled transition region becomes locatable." | Pathway operator later §?/App. E | `[OBSERVED]` | **partial** | Later Appendix E restricts to "candidate transition region" with coordinate gap midpoint; explicitly "does not supply an atomic transition-state structure, activation energy or kinetic rate." "Locatable" overstates; see A02-15. |
| A02-T71 | p.14–15, §3.3 | "The cycle does not end at a design either. A design is a testable consequence of the committed object: compared against experiment or an independent reference, agreement adds support and opens further questions, while disagreement is itself informative — some state, interaction, or constraint is still missing." | General methodology | `[OBSERVED]` + §13 | **partial** | Actual §13 inverse design is retrospective on measured Wu et al. variants; FWAA already measured in same dataset; no new sequence or independent experiment; "independent reference" claim not met. See A02-11. |
| A02-T72 | p.15, §3.3 | "The form is not discover → design → stop but determine → compute → establish → continue → intervene or design → test → incorporate → determine again." | Narrative | `[UNVERIFIED]` | **partial** | Idealized loop; no prospective test/incorporation is demonstrated in the paper. |
| A02-T73 | p.15, §3.3 | "This is not a pipeline executed in order: purpose-specific agents work over different parts of the scientific state at the same time, reasoning continues while representational adequacy is being assessed, execution is governed while the returned object is being evaluated, and one committed result can revise several world models at once. It is a continuously self-reforming scientific control loop rather than a sequence of stages." | Architecture | `[UNVERIFIED]` | **unverified** | No public execution trace/concurrency evidence. |
| A02-T74 | p.15, §3.3 | "This is a different kind of recursion from the recursive self-improvement of search. That recursion changes how efficiently a procedure searches; the search space and the representation over which it operates stay as they were. Here the recursion acts on the understanding itself: once two states are established the next iteration operates over a different representation, once a higher interaction order is required the next iteration has a different interaction space, and once an optimum is proved subsequent reasoning uses that optimum as established structure instead of continuing to search for something better." | Narrative | `[INFERENCE]` | **partial** | Dream-RSI does change exploration policy code but not search objective/representation; the contrast is conceptual; no formal evidence that Seed IQ "understanding" recurses beyond sequential operations. |
| A02-T75 | p.16, §3.3 | "An agent can adapt its beliefs and actions within its scope, but produced is not the same as established: a result is committed — accepted by the system and locked into the shared state for every other agent to build on — only once it satisfies the admissibility conditions of the task. Commitment is the boundary between candidate information and reusable knowledge, and nothing crosses it merely because a computation returned it." | Architecture | `[UNVERIFIED]` | **unverified** | Commitment gate is proprietary; "every other agent" implies shared-state access/communication. |
| A02-T76 | p.16, §3.3 | "There is no human sign-off and no external referee in this step unless one is required: commitment is the system's own admissibility check, and a failed condition prompts further computation or reformation rather than an unsupported conclusion." | Architecture | `[OBSERVED]` | **unverified / methodological concern** | Explicitly self-certifying: "committed" and "verified" are internal, not independent. The paper later calls results validated against independent references, but the commit gate is not external. |
| A02-T77 | p.16, §3.4 | "The intelligence makes five connected decisions: determine the deciding invariant; formulate the operator or interaction object that carries it; replace an inadequate representation; govern when its result may be committed; and select the operation that follows. Inverse design is one such continuation: once the landscape has been formed, a target function can be turned into a configuration." | Narrative | `[UNVERIFIED]` | **partial** | Post-hoc description; no public procedure; inverse design retrospective. |
| A02-T78 | p.16, §3.4 | "The result must also track the phenomenon that motivated the computation. Adenylate kinase provides a concrete test: the recovered coordinate follows physical domain closure, while the state classification distinguishes a hinge from a refold. The coordinate and the classification answer related but different questions." | Fig. 10; App. E | `[DERIVED]` | **supported** | Table 22 six-point Pearson r computed = 0.98374 (paper 0.984 / 0.9837); classification 12/12 proprietary but robust under hinge-vs-refold grading; "different questions" accurate. |
| A02-T79 | p.16, §3.4 | "The same principle appears outside biology. Table 4 records the platform's recovery of invariants in several domains. The separate ARC-AGI-3 result cited here reports a score of 100.0 over 25 environments [21] (ARC Prize, 2026)." | [21]; Table 4 | `[OBSERVED]` + JSON | **partial** | ARC scorecard JSON verifies score 100, 25/25 environments, 183/183 levels, 6,921 actions, published 2026-07-25. Table 4 invariants are outside this slice and not independently verified here. |
| A02-T80 | p.17, §3.4 | "These companion results place the molecular work in the context of a general intelligence architecture; the protein and landscape measurements supply the evidence examined in this paper." | Synthesis | `[INFERENCE]` | **partial** | Framing statement; "general intelligence architecture" unverified. |

### 2.5 p. 11–17 — Figures 5–9, Table 3

| ID | Page/section | Claim (short quote or tight paraphrase) | Evidence offered in main | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A02-T81 | Fig. 5, p.11 | "Computation as settling into an admissible attractor… Conceptual state-space schematic: contours and arrows are not a measured potential, convergence trace or disclosed algorithm… The stable-state interpretation is the one discussed in relation to Hopfield [18] and Ackley, Hinton and Sejnowski [19]." | Figure + citations | `[OBSERVED]` | **supported** (disclaimer) / **unverified** (mechanism) | Figure properly disclaims measurement; conceptual analogy only; does not evidence governed dynamics. |
| A02-T82 | Fig. 6, p.15 | "The KaiB pathway record has dominant-configuration weight 0.5022, exposing the second-fold component excluded by a one-fold description. Right: GB1 held-out prediction increases to R² = 0.8835 with higher-order terms; the 0.615 line marks the separate full-grid pairwise reference." | Appendix A/E; Tables 18/21 | `[OBSERVED]` | **partial** | Values match later appendix (pathway |c0|² = 0.5022 vs blind 0.5003) and Table 18 (0.8835, 0.615 complete-grid reference); "excluded by one-fold description" interpretive; distinct evaluation measures noted in caption. Operator values proprietary [UNVERIFIED]. |
| A02-T83 | Fig. 7, p.15 | "A change of representation adds an interaction type. Edges denote pairwise site terms; shaded faces denote higher-order terms involving three sites together. The diagram depicts the scientific representation, not an agent communication network. Quantum computation supplies the higher-order object that the reformed scientific world models use for prediction and inverse design." | Schematic | `[OBSERVED]`/`[UNVERIFIED]` | **partial** | Representation diagram clear; "Quantum computation supplies the higher-order object" not demonstrated necessary; 160k-grid ANOVA/order-3 fit is classically trivial at this size; no matched quantum/classical evidence in this slice. |
| A02-T84 | Fig. 8, p.16 | "Morphogenetic memory preserves learning through reformation… SeedLock preserves identity and secures admissible changes to the shared state… Figure expresses the public architectural relationships described in this paper, without specifying their proprietary realization." | Architecture diagram | `[UNVERIFIED]` | **unverified** | No public evidence for morphogenetic/holographic memory; disclaimer appropriately concedes proprietary. |
| A02-T85 | Fig. 9, p.17 | "State organization… KaiB · 2 folds · 26/26 blind. Interaction structure… GB1 · held-out R² = 0.8835. Dynamics and design… AdK · r = 0.984 · FWAA · 8.762×. Exact construction… Discrepancy C = 2 · 520 positions. Arithmetic identity… Rank 48 · 4,096 coefficients exact. Optimality… LABS · n = 3–27 · exact optima." | Results §4, §8–13 | `[OBSERVED]`/`[DERIVED]` | **partial** | r=0.9837 verified; FWAA/WT=8.76197 verified and global max in CSV; 4,096 tensor entries correct; 0.8835 matches Table 18; KaiB 26/26 and math witness claims proprietary/unverified here; "one scientific operation" framing conceptual. |
| A02-T86 | Table 3, p.17 (row 1) | "Determine the answer type — how many states the system admits, before any is drawn" / Intelligence: "Establishes that state count is the quantity resolving the question, and compiles an operator whose spectrum carries it" / Quantum: "Forms the near-null space and returns its dimension as an integer." | §8, §10 | `[UNVERIFIED]` | **partial** | Operator/eigenvalues proprietary; "near-zero" requires a threshold (λ1 0.000831 vs λ2 0.690649 in App. A) and "dimension as an integer" is an interpretive cut, not intrinsic; answer-type choice narrative unverified. |
| A02-T87 | Table 3, p.17 (row 2) | "Replace an inadequate representation — identify that a class cannot hold the answer, and supply one that can" / Intelligence: "Classifies the landscape by interaction order and selects the admissible class" / Quantum: "Supplies the exact decomposition that justifies the classification and makes the replacement computable." | §11 | `[DERIVED]`/`[UNVERIFIED]` | **partial** | Decomposition exact only on mean-completed grid (A02-03); class boundary true for additive-plus-pairwise class; "quantum … makes replacement computable" unsupported — no classical infeasibility at n=4, q=20 (2,243/157,757 dims; 149k variants). |
| A02-T88 | Table 3, p.17 (row 3) | "Commit with a proof — return a value exact enough to reason from" / Intelligence: "Sets the admissibility conditions and withholds commitment until they hold" / Quantum: "Produces the quantity on the executed state and proves it to machine precision." | Appendix A energy residuals | `[OBSERVED]` | **overclaim** | "Proves it to machine precision" is not a proof; machine-precision residuals/energy errors (7.1×10−15) are numerical checks. Conflicts with "exact integer or rational arithmetic" p.12 and "commit with a proof" heading; internal procedure withheld. |
| A02-T89 | Table 3, p.17 (row 4) | "Design from discovery — specify the function, obtain the sequence" / Intelligence: "Poses the inverse question and selects the target" / Quantum: "Provides the committed landscape over which the extremum is exact." | §13 | `[OBSERVED]` | **overclaim** | §13 itself says "retrospective design test over measured variants"; FWAA is the measured optimum in the same Wu et al. dataset (8.76197×), no novel/held-out sequence or independent assay; "design from discovery"/"obtain the sequence" overstates. |
| A02-T90 | Table 3 caption, p.17 | "Every row is exercised by a result below: answer type in §8 and §10; replacement of a class in §11; verified commitment throughout; design in §13." | Cross-refs | `[OBSERVED]` | **partial** | Row 3 ("commit with a proof"/verified commitment) has no specific result section, only "throughout"; table's "contribution of quantum computation" column asserts unverified/quantum-nonspecific contributions. |

---

## 3. Candidate validated findings

### A02-01 — The paper claims a comparison "against AlphaFold 2 and AlphaFold 3" but reports no AlphaFold evaluation; the GB1 comparator is a fitted additive-plus-pairwise model, AdK has no AlphaFold comparison, and KaiB relies on a cited AlphaFold-2 limitation study

**Suggested severity:** Major
**Confidence:** High

**Location:** pp. 10–12 §2 (`against AlphaFold`; "reference comparisons"); cross-paper: p. 2 abstract/intro, p. 5 Table 1, p. 6 Table 2, p. 29 table.

**Exact claims:**
- p. 10: "The benchmarks span two domains and all three systems. In molecular biology, against AlphaFold, they test state organization, motion and interaction structure against public structural and fitness data."
- p. 12: "GB1 supplies a numerical comparison against the stated additive-plus-pairwise predictor; its score is not an AlphaFold inference score."
- p. 12: "A single structural prediction does not itself report a blind ensemble partition or a hinge-versus-refold classification."

**Problem:** Despite the title/abstract comparison "against AlphaFold 2 and AlphaFold 3" and p. 10's "against AlphaFold," no inference run, prediction, or head-to-head benchmark of AlphaFold 2 or 3 is reported anywhere in this slice (or visible in the main text):
1. **KaiB:** comparison is to published AlphaFold-2 fold-switching limitations [25] — not a run of AF2/AF3 on this 26-conformer ensemble.
2. **AdK:** compared with crystallographic open/closed structural measurements and hinge-mode sources [30,31]; no AlphaFold comparison at all.
3. **GB1:** compared with a fitted additive-plus-pairwise ANOVA/Potts-like predictor, which the paper itself says is "not an AlphaFold inference score"; AlphaFold does not output 4-site fitness predictions from sequence without additional modeling.
Thus "surpassing AlphaFold" is a paradigm-level claim, not an empirical benchmark win. p. 5 Table 1 even attributes "pairwise class, held-out R² ≈ 0.61" to AlphaFold's "published best," conflating the comparator; p. 8 partially corrects this ("AlphaFold 3 uses pair representations within a nonlinear architecture; that fact alone does not make its complete prediction function an additive-plus-pairwise model"). The "comparison stated precisely" claim on p. 10 is therefore overstated.

**Concrete evidence:** Cited references [25] (Chakravarty & Porter 2022) and [30,31] (Müller papers); public PDB data; paper's own GB1 packings. No AF2/AF3 execution records, no AF-predicted structures, no R²/LDDT/confidence comparison for AF appear in §2, §7–13, or Appendix E.

**Counterargument / uncertainty:** The authors may intend "against AlphaFold" to mean "against the prediction paradigm" rather than a numerical contest, and §2 does carefully qualify the GB1 comparator and cite AF2 fold-switch failure. The title and abstract explicitly say "Surpassing AlphaFold" and "demonstrate it against … AlphaFold," which readers will reasonably take as a comparison; the paper nowhere shows an AlphaFold run. Recommend revision: restrict claims to "contrasted with the prediction paradigm" and report actual AF2/AF3 inference if a head-to-head is intended.

---

### A02-02 — The KaiB "one sequence has two correct answers" benchmark mixes wild-type 2QKE chains (6) with an engineered quintuple-mutant 5JYT NMR ensemble (20); the five stabilising mutations are never disclosed

**Suggested severity:** Major (borderline Medium if the result is read only as unlabeled ensemble clustering)
**Confidence:** High

**Location:** p. 11 §2; repeated p. 37–38 §8, Fig. 28 caption; Appendix A/B.

**Exact claims:**
- p. 11: "It interconverts between two folds that share 94.9% sequence identity… This is the sharpest available test of the answer-type limit, because one sequence has two correct answers."
- p. 38 Fig. 28 caption: "one sequence, 94.9% identical between the states" (internally contradictory: one sequence cannot be 94.9% identical to itself).
- p. 11: "We supply 26 experimentally determined conformers—6 ground-state chains and 20 NMR models of the switched fold—with the labels identifying which is which removed."

**Problem:** The 94.9% identity is between **two different constructs**, not two folds of one sequence. PDB metadata shows:
- **2QKE:** "WILD TYPE CRYSTAL STRUCTURE OF FULL LENGTH CIRCADIAN CLOCK PROTEIN KAIB FROM THERMOSYNECHOCOCCUS ELONGATUS BP-1", X-ray, chains A–F (6 chains, one crystal structure).
- **5JYT:** "NMR STRUCTURE OF FOLDSWITCH-STABLIZED KAIB FROM THERMOSYNECHOCOCCUS ELONGATUS", engineered/mutation, 20 NMR models; SEQADV lists Y8A, N29A, G89A, D91R, Y94A.
- Independent alignment: 98 common Cα residues; 93 identical = 94.898% (5 differences exactly those mutations). Kabsch RMSD 9.21045 Å (matches 9.21).
- Tseng et al. 2017 used mutations to stabilise the rare fold (KaiB_fs); 5JYT is that fold-switch-stabilised mutant.
- The paper nowhere discloses that 5JYT is mutated or that the 26 "conformers" are from two different sequences (plus an expression tag, residues 100–106, and 6 crystal copies from one structure).

Consequences:
1. The benchmark does **not** test "one sequence has two correct answers"; a predictor given the WT sequence would not be expected to output the mutant-stabilised fold. The answer-type framing ("sharpest available test") is not supported by the 26-conformer benchmark as supplied.
2. The 26/26 partition is between two constructs and two very distant coordinate clusters (v2 ≈ +0.38…+0.41 vs −0.049…−0.056); "clustering" is acknowledged easy elsewhere. The count test remains a valid ensemble-multiplicity demonstration, but not a pure single-sequence fold ambiguity.
3. The paper's own Fig. 28 caption "one sequence, 94.9% identical" exposes the slip.

**Concrete evidence:** `pdb/2QKE.pdb` header/SEQRES/chains A–F; `pdb/5JYT.pdb` header/SEQADV (5 engineered mutations) and 20 models; alignment/RMSD computed. RCSB/PMC Tseng 2017: "Using mutations that stabilize the rare fold of KaiB_fs…". No occurrence of "mutant/engineered/Y8A…" in main paper text.

**Counterargument / uncertainty:** WT KaiB genuinely is a metamorphic fold-switching protein (Tseng et al. 2017); the engineered mutant was needed to trap the rare fold for NMR; 94.9% identity is stated honestly (though without mutation disclosure). The 9.21 Å/70% geometric changes and the two-basin result are not invalidated. If the authors' claim is "unlabeled ensemble of two related KaiB states," it stands; the "one sequence, two correct answers" claim and "sharpest available test of the answer-type limit" are false.

---

### A02-03 — The GB1 mean-completion argument is mathematically false: a mean-filled cell does contribute to interaction components at every order, and the completed-grid ≥3-body share is not a lower bound on the true landscape's share

**Suggested severity:** Major
**Confidence:** High

**Location:** p. 12 §2; repeated FAQ p. 58; appendix C p. 60; §11 p. 41.

**Exact claims:**
- p. 12: "a mean-filled entry carries zero deviation and so contributes no interaction variance at any order, so the higher-order share it yields is a lower bound on the true landscape's, not an inflation of it."
- FAQ p. 58: "The 6.65% of unmeasured cells are mean-filled and carry zero interaction variance, so they can only lower the measured higher-order share, never inflate it; the reported share is a floor."
- Contrast: §11 p. 41: "These fractions describe the completed dataset under a uniform measure; the completion convention is part of the reported result."

**Problem:** Under the orthonormal functional ANOVA / tensor basis on the full 20⁴ grid, the order-k component is a global projection (contrast across all 20⁴ cells), not a sum of per-cell local contributions. Setting a missing cell to the observed mean makes its **cell value** equal to the mean (zero overall cell deviation), but that constraint alters the projections onto all order components; missing cells can create spurious interaction variance as easily as reduce it. Therefore:
- The decomposition is exact only for the chosen completed grid (which the paper's own §11 sentence admits), not a theorem about the true GB1 landscape.
- The missing pattern is strongly non-random: 79.7% of variants with D at site 54 (index D) are missing; 38.0% with A at site 39 are missing; other site-level missing rates vary (0.5%–13%). Mean imputation on a structured mask systematically distorts order shares.
- The theorem's ceiling 0.614911 is conditional on that completion; it is not a bound on the true landscape or on all GB1 datasets.

**Concrete evidence (independent calculations):**
1. Reproduced the paper's completed-grid numbers exactly: raw fractions order 1–4 = 0.185603, 0.429308, 0.308366, 0.076723; ≥3 = 0.385089 (matches).
2. Synthetic counterexample using the exact GB1 missing mask (10,639 cells):
   - True purely additive landscape (ANOVA order 1 = 0.9365, orders 2–4 = 0): after mean-filling missing cells, order shares (including mean component 0.068) = 0.887 (1), 0.0269 (2), 0.0089 (3), 0.0093 (4); ≥3 = **1.82%** (true = 0), with an additional 2.69% spurious order-2 variance.
   - True additive-plus-pairwise landscape (orders 3–4 = 0 exactly): after mean fill, order shares = 0.0280 (1), 0.9264 (2), 0.0307 (3), 0.0148 (4); ≥3 = **4.55%** (true = 0).
   Thus spurious higher-order variance of ~1.8–4.6 percentage points is created in additive/pairwise truths; far from a floor, sign of bias is unknown.
3. Completion sensitivity on actual GB1: replacing missing cells shifts the raw ≥3-body share materially (mean fill 38.5% excluding mean component; WT 1.0 fill 36.1%; zero fill 38.4%).
4. Missingness structure: 10,639/160,000 = 6.649%; D at last site 79.7% missing; A at first site 38.0% missing.

**Counterargument / uncertainty:** The paper explicitly calls the reported fractions "completed dataset under a uniform measure" in §11 and says the ceiling is "not a theorem about a particular finite test partition" (Table 9). The formal projection theorem on the completed grid is correct. The empirical held-out gain (0.6143 → 0.8835 on measured variants) independently shows higher-order predictive value and could survive even if the true ≥3 share is below 38.5%. The defect is the repeated "lower bound / floor / can only lower" inference and treating 38.5% as a measured property of GB1.

---

### A02-04 — FLP theorem and the O(n²) traffic comparison are mischaracterised

**Suggested severity:** Medium
**Confidence:** High (on FLP qualifiers and traffic generality); Medium (authors' intended compression)

**Location:** p. 13 §3.1; related p. 52 §? ("Silent consensus … zero-communication … O(n) to O(1)").

**Exact claim:** "Classical multiagent systems negotiate coherence through messages — consensus and gossip protocols whose traffic grows as O(n²) in the number of agents, and which the Fischer–Lynch–Paterson theorem proves cannot even guarantee asynchronous agreement when a single participant may fail [12]."

**Problem:**
1. **FLP hypotheses omitted:** FLP (J. ACM 32(2):374–382, 1985) is a theorem about **deterministic**, **asynchronous message-passing** systems with **reliable message delivery**, **crash faults** (at most one), and the consensus task requiring **termination + agreement + validity**. The paper says "single participant may fail" without saying crash (not Byzantine) or deterministic/asynchronous/message-passing; "agreement alone" is not the actual impossibility (agreement is a safety property trivially satisfiable); it is termination with safety/validity that fails in some admissible run ("every protocol … has the possibility of nontermination, even with only one faulty process"). Randomized asynchronous protocols (Ben-Or/Rabin), synchronous consensus, partial synchrony, and failure detectors can achieve consensus; none is excluded by the paper's sentence.
2. **FLP says nothing about traffic:** The O(n²) clause is attached to "consensus and gossip protocols" as a general claim; leader-based consensus (Paxos/Raft) can use O(n) messages per decision in a complete graph; randomized gossip/rumor spreading can be O(n log n) messages; classical telephone gossip needs 2n−4 calls for all-to-all knowledge; only naive all-to-all dissemination is O(n²). The juxtaposition invites reading that FLP proves a quadratic traffic lower bound, which it does not.
3. **Category mismatch:** FLP concerns computing consensus over arbitrary inputs; a system whose task constraints are assumed to pick a unique admissible state is not performing the same task. Claiming AMAC's "zero-communication" overcomes FLP would be a category error (and is not even needed for the paper's points).

**Counterargument / uncertainty:** The sentence is a compressed lay summary, and "asynchronous agreement" may be shorthand for asynchronous consensus; O(n²) is true for fully-connected all-to-all/naive gossip. But the missing determinism/crash qualifiers and the FLP–traffic coupling overstate the comparison; recommend rewrite: "no deterministic asynchronous message-passing consensus protocol tolerates even one crash in all runs (FLP); naive all-to-all gossip traffic is O(n²), though leader-based consensus can be O(n)."

---

### A02-05 — "Zero-communication", O(n) → O(1) traffic, and "unique coherent collective state" are internally inconsistent or unsupported

**Suggested severity:** Major (architectural breakthrough claim)
**Confidence:** High on textual/mathematical inconsistency; Medium on what proprietary implementation may actually intend

**Location:** p. 13 §3.1; repeated p. 51–52 (silent consensus O(n)→O(1)); FAQ p. 58 ("agents do not exchange free-form messages; they broadcast committed beliefs, error terms, and objects that others reason from").

**Exact claims:**
- "This coordination is one of Seed IQ's breakthroughs: it is zero-communication."
- "AMAC's agents never negotiate, because coherence is not produced by communication at all: every agent works only locally, under the same governance and the same shared constraints, and the coherent collective state those constraints admit is unique — so independent agents arrive at it independently, without an agent ever addressing another or even being aware of the others at the protocol level."
- "The only traffic that exists is the continuous broadcast of committed beliefs, error terms, and objects into the shared state — O(n), one broadcast reaching n agents — and as the system stabilizes there is less and less to expose, so even that subsides toward O(1): silent consensus… It never explodes to quadratic, at any number of agents."
- p. 16: committed result "locked into the shared state for every other agent to build on."

**Problems:**
1. **Definitional contradiction:** A continuous broadcast of committed beliefs/error terms/objects into a shared state is communication (at least one-to-many/indirect via shared memory). Calling it "zero-communication" requires a nonstandard definition ("no direct negotiation/peer messages"), which the paper does not state clearly at the headline; the same paragraph itself admits traffic exists. FAQ p. 58 confirms "they broadcast committed beliefs, error terms, and objects that others reason from." "zero-communication" is therefore misleading; "no peer-to-peer negotiation / shared-blackboard broadcast" would be accurate.
2. **O(n) vs O(1) vs O(n²) accounting:** "One broadcast reaching n agents — O(n)" counts deliveries for one broadcast. If each of n agents continuously broadcasts to the shared state and every broadcast reaches n agents, total per cycle is n×n = O(n²), by the paper's own count. If instead one write per agent into a shared store is O(1) per agent (n writes, local reads), then total O(n) writes, but "one broadcast reaching n agents" is the wrong description. "Subsides toward O(1)" then switches units: one broadcast reaching n agents is at least O(n) deliveries, not O(1); zero broadcasts is 0, not O(1). "Never explodes to quadratic" does not follow from the stated architecture.
3. **Uniqueness does not imply convergence:** Even if the admissible collective state is unique, independent local agents starting from different world models need not converge to it under local updates (unique equilibrium can be unstable; local dynamics may have cycles/spurious fixed points; distributed constraint satisfaction may require communication to rule out inconsistent assignments). No proof or formal model is supplied; the constraining field/priors are themselves a shared communication channel.
4. **Internal textual conflicts:** "without an agent … even being aware of the others at the protocol level" vs. "broadcast … into the shared state," "locked into the shared state for every other agent to build on" (p. 16); vs. p. 51–52 where "an agent fed anomalous … data can diverge in its own world model," "discrepancy … between an agent's interpretation and the constraints the others have established," and "persistent contrary evidence … forces the shared model to be reformed." That mechanism presupposes comparing across agents and an evolving shared state; it cannot be squared with a static unique state that independent agents reach without awareness.
5. **Category mismatch with FLP:** As in A02-04, the contrast with FLP presumes message-passing consensus; a shared-constraint system with a stipulated unique answer is solving a different problem.

**Counterargument / uncertainty:** The proprietary implementation might use a broadcast medium / shared memory with O(1) atomic writes per agent and local reads, making total storage traffic O(n) abstractly; or "zero-communication" might be a deliberate technical term for no agent-to-agent message passing (only field updates). If so, the text should define it and count shared-memory reads/notifications, which are still communication. Uniqueness might follow from a public task-specific theorem in the withheld methods; cannot verify. Regardless, the stated O(n)→O(1) sentence is inconsistent in its own units.

---

### A02-06 — Mathematics benchmark set/provenance is misstated: LABS is not an AlphaEvolve-suite problem, Dream-RSI was not run on these problems, beat-the-average is omitted, and the source paper for Problems 6.39/6.40/6.44 is uncited

**Suggested severity:** Medium
**Confidence:** High

**Location:** pp. 10–12 §2; comparisons with §4.1–4.6 and Fig. 20; reference [6]/[9].

**Exact claims:**
- p. 10–11: "In mathematics, against AlphaEvolve and the recursive-search system Dream-RSI, they are the problems from AlphaEvolve's own released suite, scored by exact integer or rational verification rather than a sampled evaluator."
- p. 12: "Four problems from AlphaEvolve's released suite. Erdős discrepancy (Problem 6.40)… Rank-48… Low-autocorrelation binary sequences (LABS)… Sums and differences (Ruzsa dilatation)…"
- p. 12: "Dream-RSI is the recursive-search baseline for problems of this kind — it makes such a search dramatically cheaper (162× fewer agent calls)…"
- Abstract/Table 1/Table 2: "Dream-RSI … LABS optima to n=27 proven maximal; Ruzsa bound at a 10330-element set."

**Problems / evidence:**
1. **LABS is not in AlphaEvolve's suite.** `mathexplore.txt` (Georgiev et al., *Mathematical Exploration and Discovery at Scale*, arXiv:2511.02864v3, 67 problems) contains no LABS problem; `alphaevolve.txt` (white paper) has no LABS. §4.2 p. 25 explicitly states: "AlphaEvolve never attempted LABS." Yet p. 12 lists LABS among "four problems from AlphaEvolve's released suite."
2. **Beat-the-average (Problem 6.39) omitted from the four-problem list** although §4.1 later reports it on "AlphaEvolve's own released benchmarks" (Table 6); the actual math comparisons include 6.39, 6.40, rank-48, LABS, Ruzsa, plus C=1 discrepancy. The "four problems" enumeration is internally inconsistent.
3. **Dream-RSI was not evaluated on any benchmark in this paper.** p. 12 calls it "the recursive-search baseline for problems of this kind"; 162× is from Dream-RSI's Lasso path-solver task relative to SimpleTES (Dream-RSI abstract: "using up to 162× fewer agent calls than SimpleTES"; local Fig. 20 itself states "Dream-RSI · Lasso · relative to SimpleTES" and "these panels do not report a matched runtime comparison"). Table 1/Table 2 compare Dream-RSI's row against LABS/Ruzsa results even though Dream-RSI did none of them; only a conceptual contrast is possible.
4. **Missing source citation:** Problem numbers 6.39/6.40/6.43/6.44 and the discrepancy 380 result are from Georgiev et al. arXiv:2511.02864; reference [6] (Novikov et al. white paper arXiv:2506.13131) contains no discrepancy result, no 380, no "Problem 6.40" (grep count 0). Main's reference list has no Georgiev et al. entry. "AlphaEvolve's released suite" should cite both [6] and arXiv:2511.02864.
5. **"rather than a sampled evaluator"** is inaccurate for AlphaEvolve's math evaluators: discrepancy score is exact on the prefix; rank-48 is checked with integer/half-integer rounding "to ensure exactness" (alphaevolve.txt §3.1); Ruzsa cardinalities are exact integer set sizes. The valid distinction is construction/lower-bound vs optimality proof, not exact vs sampled evaluation.

**Counterargument / uncertainty:** LABS could be intended as an additional, non-AlphaEvolve benchmark against the search paradigm; "four problems" could be a loose expository list. But the paper explicitly says "four problems from AlphaEvolve's released suite," and the abstract/Table 1 puts LABS/Ruzsa under "AlphaEvolve and Dream-RSI." The missing Georgiev citation is concrete; Ruzsa attribution is a separate Major error (A02-07). Suggest revision: separate AlphaEvolve-suite benchmarks (cite 2511.02864) from independent LABS/discrepancy-1 tests; state Dream-RSI is a paradigm analogue, not a matched baseline.

---

### A02-07 — Ruzsa-dilatation benchmark definition and attribution are wrong: 1.188048 is not AlphaEvolve's published bound (1.1479 for 6.44) and is below the known lower bound 1.2715 for C6.43

**Suggested severity:** Major (headline math result attribution; detailed numeric claims are on pp. 24–27, outside this slice — hand to math verifier / ClaimsPages25to35)
**Confidence:** High (primary text + arithmetic)

**Location:** p. 12 §2 definition; §4.3 pp. 26–27; abstract; Fig. 9 omits Ruzsa but abstract/Table 1/Table 2 include; references [6].

**Exact claims:**
- p. 12: "Sums and differences (Ruzsa dilatation): a set maximizing log |A − A| / log |A + A|; scored on the ratio and the scale at which it is verified."
- §4.3 p. 26: "For Ruzsa's dilatation problem (maximize log |A−A| / log |A+A|, a lower bound for the constant C with |A−A| ≤ |A+A|^C), AlphaEvolve established C ≥ 1.188048 with a 2,003-element set (|A−A| = 807,667, |A + A| = 93,803)."
- Abstract: "the Ruzsa bound carried exactly to 10330 elements through governed fault-tolerant quantum computation."

**Problem / evidence:**
1. Arithmetic: log(807,667)/log(93,803) = 1.188048040… (natural logs), so the paper's 1.188048 is exactly the unnormalised log-cardinality ratio of those two numbers. But AlphaEvolve's released paper (`mathexplore.txt`, Problem 6.44) reports: "It first found a set U1 of 2003 integers that improves the lower bound to 1.1479 ≤ C6.44. By letting the experiment run longer, it later found a related set U2 of 54265 integers that further improves the lower bound to 1.1584 ≤ C6.44." The Gyarmati inequality is `C ≥ 1 + log(|U−U|/|U+U|)/log(2 max(U)+1)`, not `log|U−U|/log|U+U|`. Inverting to the paper's cardinalities: `1 + log(807667/93803)/log(2M+1) = 1.1479` gives `2M+1 ≈ 2.10×10^6` (`M ≈ 1,049,336`), consistent with a 2,003-element integer construction U1. Thus the paper's 2,003-element set is almost certainly AlphaEvolve's U1 for **Problem 6.44**, but the paper removes the `1 +` and `log(2max U+1)` normalisation, turning AlphaEvolve's 1.1479 into 1.188048 and attributing it to AlphaEvolve.
2. For the paper's stated objective `maximize log|A−A|/log|A+A|` (equivalent to C6.43: |A−A| ≤ |A+A|^{C6.43}), `mathexplore.txt` Problem 6.43 records the known lower bound `log(1+√2)/log 2 = 1.2715…` from the high-dimensional simplex construction (upper bound 4/3). A 2,003-element set yielding 1.188048 is not an improvement and is below known values; it cannot ground a "bound" claim against AlphaEvolve's suite.
3. The product-family identity (|P_d−P_d| = 807667^d, |P_d+P_d| = 93803^d, ratio invariant) is mathematically consistent for the paper's unnormalised ratio, and 2003^100 ≈ 1.47×10^330 (the paper's "10330" is PDF superscript loss for 10^330); but composing a non-frontier/non-AlphaEvolve constant over d=100 does not establish a Ruzsa/AlphaEvolve improvement. "Proven ... at a scale 327 orders of magnitude beyond the construction that established it" conflates set cardinality growth with improvement of the constant.

**Counterargument / uncertainty:** The paper may intentionally define a different "Ruzsa dilatation" constant than Problem 6.44 (the log ratio for finite sets), and the 2,003-set cardinalities are from AlphaEvolve's U1 (inference from matching size and the 1.1479 inversion). If the intended benchmark is 6.43, it still cannot claim "AlphaEvolve established 1.188048" and ignores known 1.2715. Either interpretation yields a mischaracterisation. Hand to math verifier for the §4.3 witness arithmetic; at minimum p. 12's "AlphaEvolve's released suite" definition needs correction.

---

### A02-08 — "Search returns a lower bound / can never return an upper bound" mischaracterises minimisation benchmarks (rank-48 is an upper bound on tensor rank)

**Suggested severity:** Minor–Medium
**Confidence:** High

**Location:** p. 10 §2 ("a lower bound"); cross-ref §4.4 p. 26 ("A search returns lower bounds … It can never return an upper bound"), while the paper's own rank-48 and packing benchmarks are minimisation.

**Exact claims:**
- p. 10: "What it returns is the best construction found within a construction space and scoring function fixed in advance — a lower bound."
- p. 26 (§4.4): "A search returns lower bounds — better constructions. It can never return an upper bound, because failing to find a longer object proves nothing."

**Problem:** In minimisation problems (rank-48 matrix multiplication: fewer multiplications is better; packing: smaller outer hexagon is better; LABS: lower energy), an achieved construction is an **upper bound** on the optimum, not a lower bound. AlphaEvolve's rank-48 algorithm establishes rank ≤ 48 (an upper bound; best previous known 49); reducing additions to 404 is an upper bound on addition count. The correct general statement is "an achievable construction certifies one side of the optimum (lower bound for max, upper bound for min), not optimality." §4.4's "never an upper bound" is directly contradicted by their own matrix-multiplication result. The conceptual distinction (achieved construction vs optimality proof) remains valid; only the bound-direction language is wrong.

**Counterargument / uncertainty:** One can describe any achieved objective value as a "lower bound" on "quality" or "best achievable" colloquially; but the paper's formal sentence "can never return an upper bound" is mathematically false for its own minimisation benchmarks. Recommend replacing "lower bound" with "achieved construction / one-sided bound" throughout.

---

### A02-09 — AlphaFold 2/3 characterisation is oversimplified and internally contradicted: AF3 returns multiple structures, training includes large distillation sets, and AF2/AF3 representations contain explicit triple-residue (triangle) operations, not an additive-plus-pairwise function

**Suggested severity:** Medium
**Confidence:** High on external facts; Medium on how much the paper's argument depends on it within pp. 10–17

**Location:** p. 10 §2; p. 13 §3.2; cross-paper p. 2 ("largely pairwise representation"), p. 5 Table 1, p. 29 table; p. 8 caveat.

**Exact claims:**
- p. 10: "AlphaFold 2 and AlphaFold 3 … supervised deep-learning systems — AlphaFold 3 with a diffusion-based structure module — trained on the Protein Data Bank. Given a sequence, they return one predicted structure with per-residue confidence."
- p. 13: "KaiB needs an account of two folds … so a single predicted structure is the wrong kind of answer, not merely a worse one." / "The GB1 landscape has interactions among three and more sites acting together, so a model written only in pairwise terms has no slot for them at all."
- Cross-paper: p. 2 "AlphaFold predicts a structure from a learned, largely pairwise representation — one built from interactions taken two positions at a time"; p. 29 table "AlphaFold 2 / 3 … Predicts one structure from a pairwise representation; … blind to … ≥ 3-body interaction structure the representation cannot express."
- Internal correction p. 8: "AlphaFold 3 uses pair representations within a nonlinear architecture; that fact alone does not make its complete prediction function an additive-plus-pairwise model."

**Problem / primary evidence:**
1. **Not trained on PDB alone:** Abramson et al. 2024 Table 3 training mixture: Weighted PDB 0.5, protein monomer distillation 0.495, short monomer distillation 0.005, RNA distillation 0.05, disordered PDB distillation 0.02, TF pairs; ~half model-generated distillation from AF2/AF-Multimer v2.3. AF2 (Jumper 2021) also trained on PDB + self-distillation (unlabeled sequences) plus MSA databases. "Trained on the Protein Data Bank" is incomplete.
2. **Not one structure:** AF2 returns five ranked models (model_1…model_5) with pLDDT/PAE; AF3 diffusion generates 5 structures per seed by default, and Nature paper predictions use top-confidence sample from 5 seeds × 5 samples = 25 candidates. A predictor therefore does produce multiple candidate structures; the limitation is its objective/output convention and empirical fold-switch failure, not inability to express a set.
3. **AF's representation is not additive-plus-pairwise:** AF2 Evoformer explicitly performs triangle self-attention and triangle multiplicative updates over triples (i,j,k) of residues to update pair representation `z_ij` using `z_ik, z_jk`; AF3 Pairformer retains pair representation plus triangle operations. Thus the paper's p. 2/p. 29 claim that AF2/3 is "a pairwise representation" and "blind to ≥3-body interaction structure the representation cannot express" is factually false, and is contradicted by p. 8's own caveat. (The GB1 comparator is genuinely additive+pairwise linear ANOVA class; that theorem stands.)
4. **KaiB "wrong kind of answer":** AF2's failure on 98 fold-switching proteins (94% one conformation; Chakravarty & Porter 2022) is a strong empirical limitation [25]; describing a set of coordinates as "a different kind of answer" rather than a different training objective/output design is philosophical overclaim (AlphaFold3 diffusion sampling, ensemble methods, AF2 subsampling are existing directions).

**Counterargument / uncertainty:** p. 10's brief characterisation is a high-level simplification; top-ranked output is a single structure, and for fold-switching proteins AF2 does fail empirically. The paper's §2 "reference comparisons" paragraph explicitly says GB1 is not an AF score, and p. 8 corrects the pairwise implication; so the strongest contradiction lies outside this slice (p. 2/p. 29/Table 1), but p. 10/13 carry the simplified premise. Recommend correcting across paper: AF outputs 5 models/structures, training includes distillation, and AF2/3 contain explicit three-residue triangle operations; compare only its output convention/empirical fold-switch performance, not a nonexistent pairwise function class.

---

### A02-10 — Table 3 conflates numerical residual/"machine precision" with proof, and attributes to quantum computation capabilities that are classically trivial at the reported sizes

**Suggested severity:** Medium
**Confidence:** High on logical contradiction; [UNVERIFIED] on actual quantum execution

**Location:** p. 17 Table 3 rows 1–3; p. 12 "Every Seed IQ figure is proven by exact integer or rational arithmetic"; Appendix A/B residual claims (7.1×10⁻¹⁵, 9.22×10⁻²⁵).

**Exact claims:**
- Table 3 row 3: "Commit with a proof — return a value exact enough to reason from"; quantum column: "Produces the quantity on the executed state and proves it to machine precision."
- p. 12: "Every Seed IQ figure is proven by exact integer or rational arithmetic; nothing sampled stands in for a proof."
- Table 3 row 2: quantum column "Supplies the exact decomposition that justifies the classification and makes the replacement computable."
- Table 3 row 1: "Forms the near-null space and returns its dimension as an integer."

**Problem:**
1. "Proves it to machine precision" is oxymoronic: a finite-precision residual (`|E−E_oracle| = 7.1×10⁻¹⁵`; eigenvalue variance 9.22×10⁻²⁵) is numerical verification against an oracle or internal residual, not a proof. The paper characterizes KaiB energies as "exact for the compiled operator in its own units" but also reports machine-precision error; without the operator/certificates these are self-reported numerical tolerances [UNVERIFIED].
2. "Commit with a proof" row is mapped in caption only to "verified commitment throughout," not to a specific formal proof. The mathematics exact-arithmetic claim applies to some witnesses (integer discrepancy/rank/LABS), not to spectral/biological values; combining them under "Every Seed IQ figure" overgeneralizes.
3. "Returns its dimension as an integer": near-zero dimension depends on an arbitrary spectral gap threshold (λ1 = 0.000831 vs λ2 = 0.690649 in App. A); "near-zero doublet" is a physical/interpretive cut, not an intrinsic integer returned by a spectrum without convention.
4. "Quantum … supplies exact decomposition that justifies classification and makes replacement computable": at GB1 size (20⁴ = 160,000 grid; additive+pairwise dims 2,243; order-3 27,436; 149,361 rows) the ANOVA and order-≤3 regression are easily classically computable; no classical-infeasibility or matched quantum-cost evidence is presented in this slice. The table attributes "contribution of quantum computation" without demonstrating necessity; the paper's own §11 held-out model fitting appears to be standard regression (not shown quantum-constrained).
5. Meanwhile the paper claims "Nothing is sampled" and "governed engine deterministic" (p. 13) while later invoking probabilistic QPU execution; no public reconciliation here (quantum provenance is assessed in other slices).

**Counterargument / uncertainty:** The authors can mean "proof to machine precision" as verification of a numerical invariant on the executed operator, and may have formal certificates withheld as proprietary; "machine precision" is common shorthand for high-precision numerical agreement. The classical-feasibility point does not prove quantum execution wasn't used; the paper may claim execution (not advantage) for GB1. Still, the phrasing "proves it to machine precision" contradicts "proof" and exact-arithmetic wording; suggest revise to "verified numerically to machine precision against an oracle; internal certificates withheld" and separate exact-arithmetic proofs from numerical results.

---

### A02-11 — "Design from discovery" is a retrospective retrieval of the already-measured FWAA optimum from the same dataset, not a new sequence design or independent experimental test

**Suggested severity:** Medium
**Confidence:** High

**Location:** p. 17 Table 3 row 4; pp. 14–15 §3.3; §13 p. 44; Fig. 9/Fig. 34; Abstract "designs a protein for a target function."

**Exact claims:**
- Table 3 row 4: "Design from discovery — specify the function, obtain the sequence"; quantum column "Provides the committed landscape over which the extremum is exact."
- p. 14–15: "A design is a testable consequence of the committed object: compared against experiment or an independent reference, agreement adds support and opens further questions…"
- p. 44 §13: "Solving the inverse problem over the committed order-≤ 3 GB1 landscape returns FWAA, whose measured binding fitness is 8.762× that of wild-type VDGV in the Wu et al. dataset… The result is a retrospective design test over measured variants: the higher-order object locates the experimentally measured maximum, and the observed activity supplies its independent score. No experimental activity is assigned to an unmeasured sequence."

**Problem:**
- FWAA is a variant in the same Wu et al. 2016 fitness dataset used for the GB1 analysis (indeed the global measured maximum: 8.76196565571 vs WT 1.0; verified from CSV). The output is the identity of an already-measured optimum under the fitted order-≤3 surface, not a newly designed sequence or a held-out prospective test.
- "Independent score" is not independent: same assay/table; fitting/decomposition used this dataset. If FWAA was in the training 80% or used in full-grid decomposition, its activity is in-sample; if in test split, still same experiment and assay; no new experiment.
- p. 14–15's general "testable consequence compared against experiment or an independent reference" is not exercised by §13; paper itself admits "retrospective" and "No experimental activity is assigned to an unmeasured sequence."
- "Design from discovery"/"obtain the sequence" overstates a retrospective inverse-problem benchmark; the result is still a legitimate consistency/optimization demonstration but not design validation.

**Counterargument / uncertainty:** The paper is explicit in §13 that it is retrospective and uses measured activity; a retrospective design test against a known optimum is a valid methodological check of the inverse operator. The criticism applies to the Table 3/§3.3/abstract framing ("designs a protein," "design from discovery," "testable consequence compared against experiment"), not to §13's honest caveat. Recommend calling it "retrospective inverse-optimization on the measured GB1 landscape" and removing prospective-design language until an unmeasured sequence is synthesized/assayed.

---

### A02-12 — Generalisation panels are small and largely unsourced: five of seven "complete empirical landscapes" have no citation/accession/definition; "complete" and the transcription-factor label are unverified

**Suggested severity:** Medium (evidence provenance for generalisation claim)
**Confidence:** High on missing references; unverified on dataset completeness

**Location:** p. 12 §2; Fig. 33 p. 42; Appendix E p. 49; Table 20 p. 61.

**Exact claims:**
- p. 12: "seven complete empirical landscapes—microbial fitness, a β-lactamase [34] (Weinreich et al., 2006), an E. coli population [28] (Khan et al., 2011)—for the interaction-order structure."
- p. 42: "Across a panel of complete empirical landscapes—microbial fitness, a transcription factor, and protein binding—the share of interaction variance carried by ≥ 3-body terms ranges from 34% to 86%, median 66% (mean 63%) (Fig. 33), including the β-lactamase landscape of Weinreich et al. (2006) [34] and the E. coli landscape of Khan et al. (2011) [28]."
- Fig. 33 labels: Yeast growth 72.0%, Yeast mating 53.1%, Yeast sporulation 65.8%, Krug landscape 1 59.4%, Krug landscape 2 85.9%, β-lactamase 68.4%, E. coli 33.9%.

**Problem:**
- Only β-lactamase and E. coli have references ([34], [28]). The three yeast landscapes and two Krug landscapes have no citation, source accession, number of sites/states, genotype coverage, or measured/imputed status. "Complete" cannot be verified.
- The prose description "microbial fitness, a transcription factor, and protein binding" does not map clearly to Fig. 33 labels: no "transcription factor" dataset is named; "yeast growth/mating/sporulation" are microbial fitness, Krug 1/2 unlabelled, β-lactamase/E. coli protein binding/antibiotic resistance. The reader cannot tell which unnamed dataset is the transcription factor.
- Five-protein severity panel: PDB IDs appear only in Appendix E; "complete empirical" panel of n=5 (one rigid, two hinge, two refold) is small; thresholds (rigid<15%, hinge 15–50%, refold>50%) are derived from the same five proteins and later acknowledged as panel ordering, not a general law (p. 39). It can illustrate but not rigorously test "neither result is a single-system artifact."
- "Range 34–86%" matches Fig. 33 (33.9–85.9) rounded; internal consistency only.

**Counterargument / uncertainty:** These may be standard published landscapes from Krug et al. (e.g., 6-locus yeast data and Krug analyses) that a domain reader recognises; n=5/7 is a reasonable illustration, not proof; the main paper's claims are explicitly "within this panel" in places. Still, without citations/accessions/completeness criteria, the generalisation claim is not independently checkable; add refs and dataset table.

---

### A02-13 — GB1 80/20 held-out protocol is under-specified and the "easy split lifts all models" argument is invalid

**Suggested severity:** Minor–Medium
**Confidence:** High on missing details and logical gap

**Location:** p. 12 §2; Tables 9/18/19 p. 41/60–61; FAQ p. 58.

**Exact claims:**
- p. 12: "models fitted to measured variants are evaluated under an 80/20 train/test split, every model scored on the identical split, so the gain of the order-≤ 3 model over the pairwise comparator reflects retained higher-order structure and cannot be an artefact of an easy split, which would lift all models together."
- FAQ p. 58: "The GB1 held-out R² = 0.8835—could an easy train/test split or the mean-filled cells account for it? No. Every model—additive, pairwise, and order-≤3—is scored on the identical 80/20 split…"

**Problem:**
- No split seed, stratification, or construction procedure is reported. Table 18 gives only n_train/n_test implied by 80/20 (119,489/29,873) and learning-curve n_train values; public CSV's packaged split columns (FLIP) are not described/used (its `sampled` column has only 8,733 labelled rows, not 149,361). Exact R² values depend on the random partition; without a seed/release, headline numbers cannot be independently reproduced.
- No model specification: feature encoding, intercept/contrast handling, regularisation, solver, cross-validation/tuning, whether order-4 terms excluded (yes order≤3), and whether fitted classically or quantumly. "Pairwise (order ≤ 2, Potts/DCA)" may be full 20-level one-hot ANOVA or a Potts parameterisation constrained; test score depends on class/regularisation.
- "An easy split … would lift all models together" is not generally true: a split biased toward configurations well predicted by higher-order terms (or away from them) can change the order-≤3 vs pairwise gap, not move both identically; test-set composition can interact with model class. Identical split guarantees paired evaluation on one sample, not robustness across splits. The legitimate evidence is the full-grid projection theorem (conditional on completion, A02-03) plus held-out gain; a split sensitivity analysis would be needed to establish robustness.
- "test-partition fitness values withheld in their respective evaluations" is standard but not meaningful for reproducibility without protocol.

**Counterargument / uncertainty:** The numbers 0.1994/0.6143/0.8835 match Table 18 and likely come from a simple random 80/20 split; a random split typically yields similar values across seeds; the conclusion "order-≤3 captures higher-order structure" is also supported by the theorem/held-out distinction. The finding is a reproducibility/argument gap rather than proof of a wrong R². Recommend publish split seed/file, feature/regularization details, and split-sensitivity results.

---

### A02-14 — AdK protocol uses 12 chains from 6 PDB entries including two engineered mutants, and the contact-turnover metric is never defined

**Suggested severity:** Minor
**Confidence:** High

**Location:** p. 11 §2; p. 39 §10; App. E p. 49, Table 22; PDB files.

**Exact claims:**
- p. 11: "Adenylate kinase opens and closes over its substrate by a rigid-body domain motion (Müller & Schulz, 1992; Müller et al., 1996) [30, 31]: a 7.1 Å excursion but only 21% contact turnover."
- p. 39: "Given unlabeled chains, the computation recovers the open–closed axis 12/12 and grades it correctly…"
- Appendix E: "Adenylate kinase uses 4AKE, 1AKE, 1ANK, 1E4V, 1E4Y and 2ECK."

**Problem:**
- "12/12 blind" is 12 chains from 6 crystal structures (each has chains A and B), not 12 independent conformations; the two chains within each asymmetric unit are near-duplicates. PDB headers: 1E4V is "MUTANT G10V", 1E4Y is "MUTANT P9L" of E. coli AdK; 1ANK is closed with bound AMP/AMPPNP; 1AKE/1E4V/1E4Y contain Ap5A; 2ECK is a phosphotransferase structure. The paper does not disclose in the benchmark description that two of six states are engineered mutants and five are ligand-bound closed states.
- "7.1 Å excursion": verified 4AKE–1AKE Cα RMSD = 7.1307 Å; "21% contact turnover": reproduced 20.6% with Cα <8 Å, |i−j|≥3, Jaccard (or 20.5% Cβ 8 Å sep≥3). But the paper never states the contact definition (atom type, cutoff, min sequence separation, normalisation); different reasonable definitions yield 15–28%. Similar undefined metric underlies KaiB's 70% and the five-protein ladder (Table 20).
- "12/12" classification from coordinates is not hard (open vs closed differ by ~36.7 vs ~21 Å domain separation); chain duplication inflates apparent N. The hinge classification conclusion is still plausible/valid; this is a protocol/reporting gap, not a refutation.

**Counterargument / uncertainty:** Calling them "chains" (not structures) is accurate; including mutants/ligand-bound closed forms still tests hinge-vs-refold grading; 12 chains may be intended as sample size; contact turnover definition might be in withheld methods. Recommend add PDB state table and exact contact formula; report per-structure (n=6) as well as per-chain.

---

### A02-15 — p. 14 says the transition region "becomes locatable," whereas later Appendix E limits this to a candidate coordinate gap and disclaims any transition state, energy or rate

**Suggested severity:** Minor
**Confidence:** High (textual)

**Location:** p. 14–15 §3.3; Fig. 2/Fig. 9; Appendix E p. 62 Table 21; main §? p. 52.

**Exact claims:**
- p. 14–15: "once that coordinate exists, the unsampled transition region becomes locatable."
- Abstract p. 1: "transition coordinate located" / Fig. 9 "Dynamics and design… What path or configuration?"
- App. E Table 21: "…the record does not supply an atomic transition-state structure, activation energy or kinetic rate." / p. 52: "This identifies a candidate transition region on the computed coordinate."

**Problem:** "Locatable" transition region in p. 14 implies more than the later caveated result: a 1-D spectral coordinate gap between sampled endpoints (unoccupied interval width 0.4413, midpoint 0.1689), with no deposited structures in gap, no atomic transition state, activation energy, or rate. The later caveats are absent from p. 14/abstract/Fig. 9. The claim is defensible only as "a candidate coordinate gap worth further study," not a located physical transition region. Minor overstatement; fix wording to match appendix.

**Counterargument / uncertainty:** The appendix and p. 52 explicitly qualify; a reader of full paper sees the caveat; "candidate transition region" may be intended. Still, the §3.3 statement is unqualified and should be aligned.

---

### A02-16 — "Every Seed IQ figure is proven by exact integer or rational arithmetic" overgeneralises; later key checks are floating-point ("maximum numeric error 0.0", "machine precision")

**Suggested severity:** Minor
**Confidence:** Medium–High (scope ambiguity)

**Location:** p. 12 §2; cross-ref §4.1 p. 25/26; Appendix A/B; Table 3 row 3.

**Exact claims:**
- p. 12: "Every Seed IQ figure is proven by exact integer or rational arithmetic; nothing sampled stands in for a proof."
- §4.1 p. 25: rank-48 verification "maximum numeric error 0.0"; discrepancy exact integer cert; Ruzsa integer counts; LABS integer energies.
- Appendix: energies "exact … to machine precision", |E−Eoracle| = 7.1×10⁻¹⁵, eigenvalue variance 9.22×10⁻²⁵; GB1 R²=0.8835 floating point.

**Problem:** If "Every Seed IQ figure" is read globally, it is false: R², spectral eigenvalues, energy errors, 0.5022 weights, r=0.984 are floating-point numerical results, not exact integer/rational proofs. Even in the math paragraph, "maximum numeric error 0.0" indicates numerical verification; an exact rational certificate for the 48-mult/404-add identity is not supplied in public text. Read narrowly ("every mathematics witness figure"), the claim may be true for discrepancy/rank-48 (if integer-rounded) and LABS; but the wording is overbroad and conflicts with Table 3 "proves it to machine precision." Recommend scope statement: "the mathematical optimality/identity witnesses are exact integer/rational; numerical scores and spectral values are finite-precision."

**Counterargument / uncertainty:** Context is the mathematics benchmarks paragraph, so "Every Seed IQ figure" may mean every mathematics figure; for those, exactness may be true (except possible floating check); cannot verify certificates (not supplied). Minor wording/scope issue.

---

## 4. Validated non-errors and rejected false positives

Useful checks that **passed** (do not re-flag):

- **Citation metadata:** [12] FLP is the correct J. ACM 32(2):374–382 (1985) paper; [18] Hopfield PNAS 79(8):2554–2558 (1982); [19] Ackley, Hinton & Sejnowski Cognitive Science 9(1):147–169 (1985); [10] Friston Nat. Rev. Neurosci. 11:127–138 (2010); [30,31] Müller AdK papers; [33] Tseng Science 355:1174–1180 (2017); [35] Wu et al. eLife 5:e16965 (2016); [25] Chakravarty & Porter Protein Sci. 31:e4353 (2022) — all correct titles/authors/venues where checked.
- **KaiB structural geometry:** 2QKE has 6 chains (A–F), 5JYT has 20 NMR models; 98 common Cα; 93 identical = 94.898% ≈94.9% (over 99-residue alignment 94/99=94.95%); Kabsch RMSD 9.21045 Å = 9.21 Å; contact turnover ≈70% under plausible Cα 8 Å/sep≥3/Jaccard definition (70.3%). So the numerical geometry claims are accurate; only the "one sequence" framing/mutation disclosure is wrong (A02-02).
- **AdK geometry:** 4AKE vs 1AKE Cα RMSD 7.1307 Å = 7.1 Å; contact turnover 20.6% under same plausible definition (matches 21%); six-point coordinate-vs-LID–NMP Pearson r = 0.98374 (paper 0.984/0.9837). Values verified; composition/metric reporting issues only (A02-14).
- **GB1 dataset counts:** 149,361 unique four-site variants observed; 160,000 = 20⁴; 10,639 missing = 6.6494% ≈6.65%; coverage 93.35%. Reproduced.
- **GB1 raw ANOVA:** Exact orthonormal ANOVA on mean-completed grid reproduces paper's raw fractions exactly (0.185603, 0.429308, 0.308366, 0.076723; orders ≥3 = 0.385089; ceiling 0.614911). This does **not** validate the lower-bound inference (A02-03).
- **GB1 inverse optimum:** FWAA fitness = 8.76196565571; WT VDGV = 1.0; ratio 8.76197 ≈8.762×; FWAA is the maximum measured variant in the CSV. Value verified; "design" framing issue (A02-11).
- **Held-out scores internal consistency:** 0.614285→0.883546 (rounded 0.6143/0.8835; p. 13 rounds 0.614/0.884); gain 0.269261; Table 9/18 consistent. Exact split protocol unreported (A02-13).
- **AlphaEvolve facts:** White paper reports rank-48 algorithm for 4×4 complex matrices (Table 2, ⟨4,4,4⟩ 49→48); 4⁶ = 4,096 tensor entries; §2 "48 general multiplications" and "4,096 tensor coefficients" correct. Mathexplore Problem 6.40: 200 unguided, 380 with multiplicative hint (so 380 did occur, with hint—not fabricated); deterministic exact evaluator for discrepancies. Problem 6.40/6.44 numbering is from Georgiev et al. (missing citation, A02-06).
- **Dream-RSI facts:** Abstract supports "up to 162× fewer agent calls than SimpleTES" on Lasso path solver; policy-code recursion and offline replay simulator described accurately; "same class of object" true. The issue is context/generalisation (A02-06), not fabricated number.
- **LABS not attempted by AlphaEvolve:** Later §4.2 explicitly says so and is consistent with mathexplore/white paper absence; only p. 12's placement in "AlphaEvolve's released suite" is wrong.
- **ARC-AGI-3 scorecard:** `arc-scorecard.json` shows score 100, 25/25 environments, 183/183 levels, 6,921 actions, 0 resets, published 2026-07-25, card_id 29cc8510-…; matches p. 16 sentence and [21] metadata. No issue in this slice.
- **"GB1 comparator is not an AlphaFold inference score" (p. 12):** true and appropriately disclosed; the headline framing is the problem (A02-01), not this clarification.
- **Chakravarty & Porter 2022 statement:** Supported by primary abstract/results (98 fold-switching proteins; 94% predicted only one conformation; captured switching in 8/93; moderate-high confidence for 74%); "AF2 fails to predict protein fold switching" accurate.
- **Theorems/projection bound conditional on completion:** The projection identity `E[(f−g)^2] ≥ Var_{>k}` is valid for g in the order-≤k additive/ANOVA class under the stated uniform completed-grid measure; not rejected. Issue is only the extrapolation to "true landscape" (A02-03).
- **Contact map 70%/21% values:** both reproducible under a natural definition; not treated as false claims (definition missing).
- **AdK coordinate/classification distinction:** supported by r=0.9837 and hinge mode; valid.
- **FLP reference itself is not fabricated or wrong; it is the real theorem:** only the paper's compressed statement is imprecise (A02-04).
- **"No experimental activity assigned to an unmeasured sequence" (§13):** honest limitation; not contradicted by data; our design overclaim finding is about Table 3/§3 framing.

---

## 5. Uncertainties and access limits

1. **Proprietary Seed IQ internals:** All AMAC/zero-communication claims, the "unique coherent collective state" proof, active-inference/determinism claims, operator construction, eigenvalues/weights (0.5022, 0.5003, 9.01 Å, 7.1×10⁻¹⁵, 9.22×10⁻²⁵), commitment gate, morphogenetic memory, and SeedLock are `[UNVERIFIED]`; no reconstruction attempted. The self-certification statement p. 16 ("no human sign-off and no external referee") means "committed" is internal attestation, not independent verification.
2. **GB1 held-out protocol:** Public data available (and raw ANOVA reproduced), but split seed, stratification, feature construction, regularization, fitting solver, and exact train/test sets are not published; cannot reproduce exact R² 0.8835/0.6143 or verify "identical split" from paper alone. A random 80/20 split would likely approximate these values; held-out conclusion is plausible but unverified exactly.
3. **Mean-completion counterexample:** We used the exact 10,639 missing mask and synthetic landscapes; this proves the general "lower bound" statement false, not that actual GB1's true ≥3-share is below 38.5%. The true share could be higher or lower; only the logical claim is contradicted.
4. **Mathematics witnesses:** Discrepancy length-520 sequence/certificate, rank-48 404-addition/112-linear-form arithmetic proof, LABS exact optima n=3–27, discrepancy-1 length-11/12 exhaustion, Ruzsa base/product sets are not supplied as data/certificates in scratch; they rest on paper's internal claims. Mathexplore/white paper verify the AlphaEvolve baseline facts (380 hinted/200 unguided, rank-48, U1 2003→1.1479), not Seed IQ's new results.
5. **Ruzsa set identity:** We infer the 2,003-element U1 cardinalities (807,667; 93,803) from matching size and the Gyarmati-bound inversion (`M≈1,049,336`); the actual AlphaEvolve U1 list/repository was not downloaded locally. Even if the set is different, the paper's 1.188048 is the unnormalised log ratio and is below known C6.43 lower bound 1.2715; attribution to AlphaEvolve remains wrong.
6. **Tseng et al. 2017 full text** is not in local scratch; PDB headers/SEQADV, RCSB pages and web excerpts confirm 5JYT is a fold-switch-stabilised mutant and 2QKE is used as ground-state KaiB. Exact "70% contact map rewritten" attribution to Tseng vs authors' computation not confirmed from full paper; our PDB computation reproduces the number under a plausible metric.
7. **AF3/AF2 details** verified from external primary articles/supplementary summaries (Nature/PMC links in search results); exact AF3 default seed count can depend on implementation flags (EBI training says 5 structures by default; Nature paper uses 5 seeds×5 diffusion samples=25 candidates). The core claim that AF outputs multiple samples and contains triangle operations is solid.
8. **Scope of "every Seed IQ figure proven exact"** ambiguous; exactness of rank-48 integer-rounded decomposition not checked here (no certificate file). Marked partial, not definitively false.

---

## 6. Bottom-line summary for Main

**Top candidate findings (priority order):**
1. **A02-01 (Major):** "Against AlphaFold 2/3" is not a head-to-head benchmark; no AF run exists; GB1 comparator is fitted additive+pairwise; AdK has no AF comparison; KaiB cites AF2 literature only.
2. **A02-02 (Major):** KaiB "one sequence has two correct answers" is false for the supplied 26-conformer ensemble: 2QKE wild-type (6 crystal chains) vs 5JYT foldswitch-stabilised quintuple mutant (20 NMR models; Y8A/N29A/G89A/D91R/Y94A; 93/98 = 94.9%); mutations never disclosed; Fig. 28's "one sequence, 94.9% identical" is self-contradictory.
3. **A02-03 (Major):** GB1 mean-completion "lower bound/floor" claim is mathematically false; mean-filled cells affect order components globally; structured missingness (79.7% site-54 D, 38% site-39 A missing); exact GB1-mask synthetic additive/pairwise truths (true ≥3=0) give 1.8% (additive) and 4.6% (additive+pairwise) spurious ≥3 after mean fill; theorem valid only for completed grid.
4. **A02-05 (Major):** "Zero-communication" contradicted by continuous broadcast into shared state; O(n)→O(1)→"never quadratic" internally inconsistent in units; "unique coherent collective state" unproven and uniqueness≠independent convergence; conflicts with "awareness"/shared commitments/reformation mechanics.
5. **A02-07 (Major, cross-slice):** Ruzsa definition/attribution error: 1.188048 = log(807667)/log(93803), not AlphaEvolve's published 1.1479 (Gyarmati Problem 6.44; U1 2003 elements) nor above known C6.43 bound 1.2715; omits `1 + .../log(2max U+1)`.
6. **A02-04 (Medium):** FLP characterisation drops deterministic/asynchronous/message-passing/crash qualifiers; "agreement" vs consensus; O(n²) traffic generalization inaccurate for leader consensus/gossip.
7. **A02-06 (Medium):** Math benchmark set/provenance misstated: LABS not AlphaEvolve suite (§4.2 contradicts p. 12); Dream-RSI not run on these problems (162× = Lasso vs SimpleTES); beat-the-average omitted; Problems 6.39/6.40/6.44 source Georgiev et al. arXiv:2511.02864 uncited; [6] white paper has no discrepancy/380.
8. **A02-09 (Medium):** AlphaFold characterisation: not PDB-only training, multiple output structures (AF2 5; AF3 5/25), explicit triangle 3-residue operations (not additive+pairwise)—contradicts p. 2/p. 29 and p. 8's own caveat; "wrong kind of answer" overclaim.
9. **A02-10/11 (Medium):** Table 3 "proves it to machine precision" conflates residual with proof; "design from discovery" is retrospective FWAA optimum retrieval from same measured dataset; no independent/new sequence; quantum "contribution" unsupported at trivially classical sizes.
10. **A02-12 (Medium):** Five of seven "complete empirical landscapes" and five-protein panel lack citations/accessions/definitions; "transcription factor" label doesn't map to Fig. 33; generalisation claims not independently checkable.
11. **A02-13/14/15/16 (Minor–Medium):** GB1 80/20 split protocol under-specified + invalid "easy split" argument; AdK 12 chains from 6 structures incl 2 mutants, contact-turnover metric undefined; p. 14 "locatable transition region" overstates App. E "candidate"; "every Seed IQ figure exact integer/rational" overbroad vs machine precision.

**False positives rejected / validated non-errors:**
- FLP citation [12] is correct paper/theorem; only wording imprecise.
- PDB counts (6 chains/20 models), 94.9% identity arithmetic, 9.21 Å RMSD, ~70% and ~21% contact turnover, AdK 7.13 Å, r=0.9837, FWAA 8.762×/global max, GB1 149,361/160,000/6.65%, raw ANOVA fractions/0.385089, ARC 100/25/183/6921, AlphaEvolve rank-48/4,096 coefficients/380 (hinted), Dream-RSI 162× (Lasso/SimpleTES) — all verified/arithmetically correct in their stated scope.
- The GB1 projection theorem is valid conditional on the completed grid; not false per se.
- "GB1 score is not an AlphaFold inference score" and "single structural prediction doesn't report ensemble partition" are correct, honest qualifications (though they clash with the "against AlphaFold" headline).
- Chakravarty & Porter 2022 statement is supported.
- The paper's caveat in §13 "retrospective design test … no experimental activity assigned to unmeasured sequence" is honest; our criticism is only that Table 3/§3.3/abstract retain prospective-design language.
