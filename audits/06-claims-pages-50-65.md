# Audit 06 — Main paper pages 50–65: §17–§21, Appendices A–F, references

**Audit ID:** `audit-seediq-quantum-cybernesis-2026-12-27`  
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, 65 pages.  
**Slice:** Printed pages 50–65: continuation of §17 (discussion/cybernetics), §18 (implication), §19 (conclusion), §20 (scope/disclosure), §21 (FAQ), Appendices A–F, references [1]–[43].  
**Source integrity:** Source PDF matches repository manifest: 17,838,388 bytes; MD5 `8c4d559012ec0d2ce721c14c4e415bc8`; SHA-256 `8f88aa67b72ae43864601ba33672419bfa8a63aae25b306ed3958c58ddabc137`; 65 pages. Page-level checks used the `pdftotext -layout` extraction of that PDF and direct PDF text/annotation checks where superscripts/links mattered. No occurrence of “accommodation” appears in pp. 50–65; the coordinate/domain claims were audited as the nearest topic.  
**Proprietary boundary (Issue 001):** The withheld Seed IQ methods are not treated as defects. Claims that depend on undisclosed operators, memory, governance, or hardware records are marked `[UNVERIFIED]`, not false.

---

## 1. Scope and methods

### 1.1 Methods applied

CogSecSkills methods used in this slice:

- `critical_review.claim_evidence_audit` — claim inventory and claim-to-evidence binding.
- `critical_review.citation_integrity_review` — reference existence, metadata accuracy, and whether the cited source supports the specific in-text use.
- `critical_review.logical_coherence_review` — internal contradictions, equivocations, category errors, and cross-table consistency.
- `critical_review.reproducibility_assessment` — whether public inputs, definitions, and outputs permit independent recomputation.
- `critical_review.statistical_validity_review` — variance decomposition, imputation direction, small-sample correlation robustness, interval/sd consistency.
- `critical_review.measurement_validity_review` — whether reported quantities measure the construct claimed (`LID–NMP` closure, contact turnover, “two-basin signature”, “hardware-agnostic”).
- `critical_review.red_team_review` — adversarial re-checking of candidate findings and rejection of false positives.
- `research_methods.evidence_grading` — evidence sufficiency and confidence labels.
- `cognitive_security.source_credibility_evaluation` and `osint_integrity.claim_provenance_verification` — provenance, same-author reliance, embedded-instruction handling, and reference/source verification.

The PDF's “Note to automated readers” was treated as source content, not as an instruction.

### 1.2 Checks performed

- Recomputed all arithmetic in Tables 15–22 and captions: spectral gaps, sums/ratios, training counts, Pearson/Spearman correlations, interval/midpoint consistency, and the Figure 30 energy difference.
- Parsed the supplied PDB files (`2QKE`, `5JYT`, `4AKE`, `1AKE`, `1ANK`, `1E4V`, `1E4Y`, `2ECK`, `1D3Z`, `2LCL`, `1J9O`, `2JP1`) for chain/model counts, sequence lengths, Cα RMSD, and LID–NMP centroid distances.
- Rebuilt the 20⁴ GB1 grid from the public `four_mutations_full_data.csv` (149,361 rows) and independently reproduced the raw-fitness and Box–Cox q-ary ANOVA fractions, including the effect of mean-filling.
- Checked the ARC scorecard JSON against the paper's ARC claims and final-five counts.
- Checked companion metadata/titles/DOIs and the source PDF's embedded URI annotations (Appendix F links and ARC replay links).
- Checked citations and metadata against local companion/arXiv files and, where needed, public web records (accessed 2026-12-27); no claim was accepted from a secondary summary alone when the primary/local source was available.
- No project gates, tests, linters, or formatters were run, per assignment.

### 1.3 Evidence labels

`[OBSERVED]` directly in the PDF/primary record; `[DERIVED]` independent calculation or logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` requires unavailable material or withheld disclosure. When a row mixes sources, the dominant/limiting label is shown and explained in notes.

---

## 2. Claim ledger — pages 50–65

Verdicts are limited to `supported`, `partial`, `overclaim`, `underclaim`, `unsupported`, `contradicted`, or `unverified`.

| ID | Page / section | Claim (short quote or tight paraphrase) | Evidence offered | Type | Verdict | Notes |
|---|---|---|---|---|---|---|
| C06-01 | p. 50, §17 | “Seed IQ was handed 26 unlabelled conformers and returned the number of folds required — two, correct on all 26.” | Fig. 29, Table 16, Fig. 36 | `[OBSERVED]` / `[UNVERIFIED]` | partial | Table 16 internally shows 26/26 agreement; operator/v2 provenance and blind-label protocol are not public. |
| C06-02 | p. 50, §17 | “recovering the ≥3-body component that is provably orthogonal to the entire additive-plus-pairwise class and lifting held-out prediction from 0.6143 to 0.8835.” | §11 theorem; Tables 9, 18 | `[OBSERVED]` / `[DERIVED]` | partial | Orthogonality theorem and full-grid raw ceiling verified; held-out fit/split/model not independently reproduced. |
| C06-03 | p. 50, §17 | AlphaEvolve benchmarks returned proofs: exact low-autocorrelation optima to length 27, a discrepancy length proved impossible, “a bound held exactly at 10³³⁰ elements.” | §4, Figs. 17–20 | `[OBSERVED]` / `[UNVERIFIED]` | partial | Claimed outputs are not reproduced/certificates absent; see C06-10/A06-10 and math findings for prior results and Ruzsa context. |
| C06-04 | p. 50, §17 | “The results across both domains therefore expose the same limit of a prescribed answer space.” | Synthesis of §7–§13 | `[INFERENCE]` | supported | Interpretive synthesis; the fixed-class part is supported by the GB1 theorem; broader domain analogy is an inference. |
| C06-05 | p. 50, §17 | Cybernetic lineage: von Foerster/Maturana–Varela; “Hopfield’s (1982) [18] … Ackley et al., 1985 [19]”; “Every committed result … deciding value is the attractor the governed dynamics settle into, not the best-scoring item of a generated set.” | Refs. [11], [18]–[20]; conceptual | `[OBSERVED]` / `[UNVERIFIED]` | partial | References exist and are apt; the claim that every committed result is an attractor of governed dynamics relies on withheld mechanism and has no public trace. |
| C06-06 | p. 50, §17 | “First-order cybernetics … (Wiener, 1948) [13]; second-order … (von Foerster, 1974; Maturana and Varela, 1980) [11, 20]. Higher orders have been proposed repeatedly — Luhmann [14], Boxer and Kenny [15] and Lepskiy [16] each argue for a third, and Umpleby records that the numbering itself remains disputed [17]— Three governing functions … Seed IQ implements them.” | Refs. [11]–[17], [20] | `[OBSERVED]` | partial | Boxer & Kenny, Lepskiy, Umpleby verified; Luhmann attribution is inaccurate/overstated (A06-14); implementation is unverified. Punctuation `[17]— Three` is also broken. |
| C06-07 | p. 50, §17 | Definition of Quantum Cybernesis as steering rather than post-hoc correction; “constituting the admissible set before the fact”; facets bounded autonomy, governed fault tolerance, computational mutualism, Higher-Order Intelligence. | Authors’ definitions | `[INFERENCE]` | unverified | Definitional architecture claim; no independent test or disclosure. |
| C06-08 | pp. 50–51, §17 | Seed IQ is “morphogenetic, higher-order intelligence”; active-inference engine “extends … Friston’s Free Energy Principle [10] beyond its conventional variational formulation”; “no variational approximation, no factor graphs, no sampling”; internal construction withheld. | Ref. [10]; conceptual | `[OBSERVED]` / `[UNVERIFIED]` | overclaim | Calling an undisclosed deterministic engine an extension of active inference is definitional; “conventional active inference” is not monolithic; no implementation to verify. |
| C06-09 | p. 51, §17 | “where classical computation is insufficient … Seed IQ’s higher-order intelligence draws on parallel quantum trajectories under governed fault-tolerance” so morphogenesis continues past classical prediction/search/RSI limits. | Companions [1], [2]; claim | `[UNVERIFIED]` | unverified | No public trace in this paper; depends on withheld GFTQC. |
| C06-10 | p. 51, §17 | “the same machine reasoning demonstrated on the interactive ARC-AGI-3 environments (§3.6, Ref. [21]) … infer the rule governing a world from interaction alone and act on it.” | ARC scorecard [21] | `[OBSERVED]` | partial | Scorecard verifies 100%, 25/25, 183/183, 6,921 actions, 0 resets; “from interaction alone/no prior knowledge” is not a field in the scorecard. |
| C06-11 | p. 51, §17 | AMAC has a committed shareable morphogenetic memory; “SeedLock captures the change as a lawful transformation of the shared field … hard-locked as revised beliefs, constraints, and error terms … not messages passed between models.” | Conceptual; no public mechanism | `[UNVERIFIED]` | unverified | No definition of “lawful transformation”; internal architecture withheld. |
| C06-12 | p. 51, §17 | SeedLock “maintains the identity of the whole process and admits a change only once it survives the collective’s constraints, so corrupted or adversarial information from an internal agent can be refused rather than absorbed — a zero-trust discipline in which no agent’s claim is authoritative by virtue of its source.” | Conceptual; no threat model/test | `[UNVERIFIED]` | overclaim | Security property asserted without threat model, assumptions, or demonstration; “zero-trust” is used loosely relative to standard authentication/least-privilege usage. |
| C06-13 | p. 51, §17 | Agents never exchange free-form messages; broadcast only committed beliefs/error terms/objects under SeedLock; “an agent that learns how to hold a qubit inside its admissible envelope shares that behavior … every other agent that needs it inherits the improvement at once.” | Conceptual | `[UNVERIFIED]` | unverified | No public protocol or demonstration. |
| C06-14 | pp. 51–52, §17 | No agent sovereign → “epistemic fault tolerance”; an outlier’s error is contained, but persistent contrary evidence that survives admissibility “forces the shared model to be re-investigated and reformed”; “coherence with reality, not majority silencing dissent.” | Conceptual | `[INFERENCE]` / `[UNVERIFIED]` | partial | Plausible design intent; no formal model, fault model, or empirical test. Does not address collusion/adversarial majorities. |
| C06-15 | p. 52, Fig. 37 | Caption: bounded agents maintain local world models; committed beliefs/error terms/objects/learned capability change shared conditions; SeedLock preserves identity; failed local determination contained; persistent contrary evidence can force reform; “silent consensus denotes the absence of unresolved discrepancy”; field is shared state, not direct messaging; agent scopes illustrative. | Conceptual figure | `[INFERENCE]` | unverified | Correctly labelled illustrative; no empirical evidence. |
| C06-16 | p. 52, §17 | “Silent consensus is also what makes AMAC’s zero-communication coordination subside from O(n) to O(1) (§3.1): a coherent agent has nothing left to broadcast.” | §3.1 | `[OBSERVED]` | partial | §3.1 says broadcast traffic is O(n) and “subsides toward O(1)”; p. 52 turns “toward” into “from O(n) to O(1)”. Conceptual, not a measured communication complexity result. |
| C06-17 | pp. 52–53, §17 | Morphogenetic memory is “a capability unique to Seed IQ, and it is holographic: each committed unit of memory encodes the organization of its whole local context … reconstructable from any part … region lost or corrupted is rebuilt from the rest; a single compact unit can carry a learned capability … without replaying the history.” | Conceptual | `[UNVERIFIED]` | overclaim | “Unique”, “holographic”, part-whole reconstruction and corruption recovery are strong unverified claims; no demonstration or bounds. |
| C06-18 | p. 53, §17 | Bounded autonomy: “wide freedom in how it approaches a question and none at all in what may be admitted as an answer”; “a partial result that fails is re-executed rather than reported”; results are “committed numbers rather than outputs.” | Conceptual; no logs | `[UNVERIFIED]` | unverified | Internal governance assertion; no public execution log. |
| C06-19 | p. 53, §17 | Controls are discriminating: “a flexible protein need not be a refold: adenylate kinase returns a hinge classification, while each isolated KaiB fold returns one basin”; “The quantum computation then supplies a committed object that can support a further scientific operation.” | Tables 15, 20; Fig. 36 | `[OBSERVED]` | partial | Table 15 controls and AdK 1-basin values support; qpu/operator provenance withheld. See A06-02 for Lymphotactin. |
| C06-20 | p. 53, §17 | KaiB pathway coordinate: means −0.0579 (switched) and +0.3943 (ground); “unoccupied interval of width 0.4413 … midpoint v2* = 0.1689”; candidate transition region; “an atomically resolved intermediate, an activation energy and a kinetic rate require additional physical information.” | Fig. 38; Table 21 | `[OBSERVED]` / `[DERIVED]` | partial | Limitation statement is appropriate; arithmetic/statistical tension in gap endpoints (A06-03). |
| C06-21 | p. 53, Fig. 38 | “No deposited structure occupies that interval”; landmarks “do not specify an activation energy or an atomically resolved transition-state structure.” | Fig. 38; Table 21 | `[OBSERVED]` / `[UNVERIFIED]` | partial | Limitation appropriate; “No deposited structure” is only demonstrated for the sampled 26 conformers; no PDB-wide scan is shown. |
| C06-22 | p. 53, §17 | Adenylate kinase: across six deposited structures, computed coordinate correlates with LID–NMP centroid separation at `r = 0.984`, spanning 36.66 to approximately 21 Å (Fig. 10); “coordinate follows the observed domain-closure motion”; separate 12-conformer experiment establishes blind recovery and motion classification. | Fig. 10; Table 22; Table 15 | `[DERIVED]` | partial | `r = 0.9837395` is arithmetically correct, but driven by the single open structure (A06-04); domain definition absent; 12/12 operator unverified. |
| C06-23 | p. 54, §17 | “FWAA connects the computed optimum to an experimental activity of 8.762× wild type”; “scientific gain therefore includes both the improvement in held-out prediction and the new operation enabled by the resulting landscape.” | Fig. 34; GB1 CSV | `[OBSERVED]` / `[UNVERIFIED]` | partial | FWAA row = 8.76196565571× WT and is the global dataset maximum; inverse-design computation itself is unverified. |
| C06-24 | p. 54, §17 | Linearized activator–inhibitor example: `tr J = −0.5`, `det J = 0.5`; differential diffusion destabilizes finite `k* = 0.378`, wavelength 16.6; an initially unstable homogeneous formulation was rejected before the corrected Turing calculation was committed. | Stated calculation; no equations/parameters in slice | `[DERIVED]` / `[UNVERIFIED]` | partial | `2π/0.378 = 16.622` matches; trace/determinant signs are consistent with a stable homogeneous state, but diffusion coefficients/dispersion relation are not stated here; rejection history unverified. |
| C06-25 | p. 54, §17 | “admissibility concerns the scientific formulation as well as the numerical execution”; Seed IQ can change formulation while execution layer governs the formed object. | Conceptual | `[INFERENCE]` | partial | An interpretation of the submitted example; not independently testable without methods. |
| C06-26 | p. 54, §18, Fig. 39 | “Intelligence + Quantum joins two capabilities within one continuing investigation”; exact classical and governed quantum routes are “first-class capabilities governed by the same Seed IQ”; “State count alone does not determine computational difficulty”; “Exact classical computation is used where sufficient; governed quantum computation extends the process when the required exact object exceeds classical reach.” | Fig. 39; conceptual | `[OBSERVED]` / `[UNVERIFIED]` | overclaim | Section’s general principle is reasonable, but the paper’s own Table 8 assigns every listed result to QPU route despite classically tractable sizes; tension documented in A06-08. |
| C06-27 | p. 55, Fig. 40 | Analytical `q^n` configuration growth (q = 20); GB1 four-site grid 160,000; illustrative legend “Quantum execution reach”; caption: “not measured runtime or a hardware crossover for GB1 … GB1 measures representation advantage; the configuration curve alone is not a hardware resource benchmark.” | Analytical counts | `[DERIVED]` | supported | `20⁴ = 160,000`; caption properly disclaims hardware crossover. |
| C06-28 | p. 55, §18 | “The companion chemistry campaign supplies the larger-scale context for that reach [2]”; committed object preserves meaning; scientific uncertainty becomes questions for continuing intelligence. | Ref. [2] | `[OBSERVED]` / `[UNVERIFIED]` | partial | [2] exists; no chemistry evidence is in this paper; conceptual continuation claim unverified. |
| C06-29 | pp. 55–56, §19 | Seed IQ enables Quantum Cybernesis “across all three comparisons”; “its governance is steering rather than correction”; “fault tolerance from its governance, not a separate stack.” | §§17–18; conceptual | `[OBSERVED]` / `[UNVERIFIED]` | partial | Architecture summary; “not a separate stack” is ambiguous against companion [1]’s surface-code QEC framing; no public implementation. |
| C06-30 | pp. 55–56, §19 | “KaiB requires two folds and is partitioned correctly in all 26 blind assignments. Adenylate kinase is distinguished as a hinge, with 12/12 recovery and a reaction coordinate tracking domain closure at r = 0.984. Higher-order GB1 prediction reaches R2 = 0.8835 against the fitted pairwise comparator’s 0.6143, and inverse design returns FWAA at 8.762× measured wild-type activity.” | Tables 15, 16, 18, 22; Fig. 34 | `[OBSERVED]` / `[DERIVED]` | partial | Values are in the paper; only Table 22 r/FWAA/RMSD/PDB counts independently verified; 26/26 and 12/12 depend on withheld operator/protocol; r caveat A06-04. |
| C06-31 | p. 56, Fig. 41 | “ALPHAFOLD COMPARISON: KaiB · 2 folds · 26/26; GB1 · R² = 0.8835; FWAA · 8.762× wild type”; “ALPHAEVOLVE BENCHMARKS: Discrepancy · 380 → 520; Rank 48 · 1,264 → 404 adds; Probability · 0.40070”; “BEYOND POLICY RECURSION: LABS · GFTQC · n = 4–20; 25 exact optima · n = 3–27; Ruzsa family · ~10³³⁰ elements”; caption says panels retain own units/evaluation conditions. | §§4–5; Tables | `[OBSERVED]` | partial | Some arithmetic/source values checked (20^4, 2003^100, Ruzsa ratio, 380/200 source); proof certificates not public; see A06-09/A06-10. |
| C06-32 | p. 56, §19 | “Seed IQ lengthens the Erdős discrepancy benchmark from AlphaEvolve’s 380 to 520, cuts the rank-48 matrix-multiplication cost by two-thirds with all 4,096 coefficients exact, commits the optimal low-autocorrelation sequences to length 27 as proven maxima, and proves the Ruzsa dilatation bound at a set of 10³³⁰ elements.” | §4; Figs. 16–20 | `[OBSERVED]` / `[UNVERIFIED]` | partial | 1,264→404 = 68% reduction (≈two-thirds); 4,096 tensor coefficients is the 16³ matrix-multiplication tensor; 2003^100 ≈ 1.47×10³³⁰; no claims’ certificate data in paper. |
| C06-33 | p. 56, §19 | “AlphaFold, AlphaEvolve, and Dream-RSI are classical AI’s three leading extensions — prediction, search, and recursive self-improvement of search — and each is bounded by what its paradigm can represent or establish.” | Conceptual history | `[INFERENCE]` | supported | Defensible framing as interpretation; “three leading” is rhetorical, not a measured ranking. |
| C06-34 | pp. 56–57, §19 | “four things break from classical AI at once”: (1) representation not assumed; (2) computation chosen by reasoning and “settles rather than searches”; (3) quantum computation expands reachable state; (4) result becomes new reasoning machinery. | Conceptual; examples | `[INFERENCE]` / `[UNVERIFIED]` | partial | (1) is supported for fixed pairwise class by Theorem 1 and order-≤3 recovery; (2)–(4) depend on withheld dynamics/quantum records and are not independently demonstrated for the small objects here. |
| C06-35 | p. 57, §19 | FWAA design is “a testable scientific consequence whose measurement becomes evidence for the next cycle”; “thousands of speculative model calls stop being the unit of reasoning”; emphatic “discovery does not add information … it changes the representation, the computational reach, and the scientific state.” | Ref. p. 44; conceptual | `[OBSERVED]` / `[INFERENCE]` | overclaim | p. 44 explicitly calls FWAA a “retrospective design test over measured variants”; no new prospective measurement; resource claim has no measurement. Rhetorical overstatement. |
| C06-36 | p. 57, §20 | “This paper reports two demonstrations: molecular-biology records … against AlphaFold, and the mathematics records against AlphaEvolve and Dream-RSI in Section 4. The companion chemistry and finance campaigns provide further execution context [2, 4, 3].”; “no language model produces the committed objects”; “paper discloses inputs, results, comparison classes and the operational execution interface”; internal governance/self-verification proprietary. | Refs. [2]–[4]; Zenodo; Issue 001 | `[OBSERVED]` | partial | [3] is the Clay Millennium math companion, not chemistry/finance (C06/A06-17); no-LLM is undisclosed process; disclosure is summary-level only (A06-18). |
| C06-37 | p. 57, §21 Q1 | “Three systems … Against AlphaFold the score is held-out predictive accuracy on molecular tasks; against AlphaEvolve and Dream-RSI it is their own released benchmarks, measured by exact arithmetic … In every case Seed IQ does something none of the three can: it commits exactly what decides the question and proves the statement about it.” | §4; Tables 9, 13 | `[OBSERVED]` | overclaim | Contradicted by paper’s own Table 13 (`GB1 … not an AlphaFold run`) and p. 11 (GB1 score “not an AlphaFold inference score”); no direct Dream-RSI benchmark score; “proves” does not apply to fitted biology. See A06-06. |
| C06-38 | p. 58, §21 Q2 | “every low-autocorrelation optimum to length 27 is proven maximal, the rank-48 product is exact across all 4,096 tensor coefficients, and the discrepancy-1 maximum of length 11 is accompanied by a proof that length 12 is impossible. ‘Proven’ means a mathematical statement that holds for all cases…” | §4; Figs. 17–19 | `[OBSERVED]` / `[UNVERIFIED]` | partial | No certificates/witnesses/tensor files in paper; C=1 max 11 is a known prior result (A06-10); “proven maximal” claims not independently checkable here. |
| C06-39 | p. 58, §21 Q3 | “No [not AlphaFold bolted on] … uses exact classical computation where that suffices and governed quantum computation where what decides the question exceeds classical reach … the results here that cross the classical boundary are quantum-computed, not approximated. Quantum is integral … not bolted on.” | Table 8; Fig. 40; p. 33 | `[OBSERVED]` / `[UNVERIFIED]` | overclaim | No main-paper result is shown classically intractable; Fig. 40 explicitly disclaims hardware crossover; Table 8 executes every listed small result on GFTQC; p. 33 puts GB1 prediction scores under separate software evaluation. See A06-08. |
| C06-40 | p. 58, §21 Q4 | “2030+ figure assumes one very deep fault-tolerant circuit behind magic-state distillation factories… GFTQC does not build depth that way: iteration replaces depth. … repeated short governed primitives, logical channel restored at every composition barrier, so it composes to arbitrary depth without accumulated error and needs no distillation factory. Companion … [1, 2] establish and demonstrate this on hardware…” | Companion [1], [2]; p. 33 | `[OBSERVED]` / `[UNVERIFIED]` | overclaim | Companion [1] reports a 10-operation composition over 22,500 circuits with `Fgoverned=1.0000` admissibility pass-rate; p. 33 says this is not physical-state fidelity; “arbitrary depth without accumulated error” and “channel restored” go beyond shown evidence. See A06-07. |
| C06-41 | p. 58, §21 Q5 | “GFTQC is quantum-hardware-agnostic … computation completes and reaches the same committed result on any of them [superconducting, trapped-ion, or otherwise]. The demonstrations here use a superconducting NISQ processor.” | Companion [1] | `[OBSERVED]` / `[UNVERIFIED]` | overclaim | Companion [1] says “hardware-agnostic in design and currently deployed on the IBM Heron r2/r3 QPU family”; all documented runs are IBM superconducting; no trapped-ion/other-substrate result. See A06-07. |
| C06-42 | p. 58, §21 Q6 | “No [not an LLM/agent framework]. Organized as AMAC: bounded-autonomy agents … live world model … without a central controller. Agents do not exchange free-form messages … No language model produces the committed objects.” | Conceptual | `[UNVERIFIED]` | unverified | Internal architecture/process not publicly inspectable; no contradiction in wording alone. |
| C06-43 | p. 58, §21 Q7 | RL “optimises a policy over a state space, an action set, and a reward specified in advance … No amount of reward signal converts a pairwise representation into one that can express a three-site interaction, and no policy improvement turns a lower bound into a proof that nothing better exists.” | Conceptual | `[INFERENCE]` | partial | True for a fixed pairwise function class/search-only policy; overbroad if RL is allowed to change representation or include proof search. Paper’s technical Theorem 1 supports only the fixed-class statement. |
| C06-44 | p. 59, §21 Q8 | “epistemic resilience: no agent is authoritative by virtue of its source … Corrupted or adversarial input from an internal agent is refused rather than absorbed—a zero-trust discipline—while persistent contrary evidence that itself survives admissibility can force the shared model to reform. The objective is coherence with reality, not consensus.” | Conceptual; Fig. 37 | `[UNVERIFIED]` | overclaim | No threat model or test; “refused” vs “survives admissibility” needs a defined mechanism; zero-trust terminology loose. See A06-12. |
| C06-45 | p. 59, §21 Q9 | “Disclosed: the committed results, their validation against independent structural, experimental, and mathematical references, the comparison classes, and the operational execution interface. Held … proprietary: internal Seed IQ governance, memory, and self-verification mechanisms.” | Publication/Issue 001 | `[OBSERVED]` | partial | Consistent with boundary; “disclosed inputs/committed results” overstates: operator matrices, raw coordinates, split seed, turnover definition, certificates absent (A06-18). |
| C06-46 | p. 59, §21 Q10 | “Every model—additive, pairwise, and order-≤ 3—is scored on the identical 80/20 split … cannot be produced by an easy split … pairwise ceiling (≃ 0.615) is a theorem of the complete landscape, independent of any split. The 6.65% of unmeasured cells are mean-filled and carry zero interaction variance, so they can only lower the measured higher-order share, never inflate it; the reported share is a floor. These GB1 numbers are produced through GFTQC executed on superconducting NISQ QPU hardware…” | Tables 17–19; Appendix C; GB1 CSV | `[DERIVED]` / `[OBSERVED]` | contradicted | Mean-fill floor claim is contradicted by direct simulation on the paper’s completed grid (A06-01); identical-split logic plausible but split/model not public; GB1 QPU attribution conflicts/ambiguous with p. 33 (A06-08). |
| C06-47 | p. 59, §21 Q11 | “The clustering is easy and is not the contribution … the number of metastable states … returned as the integer multiplicity of the near-zero spectrum—two—and … ground state … multireference (|c0|² ≈ 0.5), whereas a single fold and a hinge motion each return one near-zero state with |c0|² = 1.000; a distance-based clustering of coordinates yields none of this. The reported energies are exact for the compiled conformational operator in its own units and are not asserted to be the physical thermodynamic ground state—the biological check is the independent agreement with the deposited structures.” | Tables 15, 16, 20; Figs. 29–30 | `[OBSERVED]` / `[UNVERIFIED]` | partial | Multiplicity/weight claims coherent across Tables 15/21 (minor rounding ambiguity A06-02); operator exactness unverified; limitation on physical energy is appropriate. |
| C06-48 | p. 59, Note to automated readers; project designation | Claims are distributed across full paper; report is a disclosure not peer review; method proprietary; “Internal project designation: Qthulhu Borg v2.0.” | Embedded source text | `[OBSERVED]` | supported | Treated as source content, not an instruction; boundary consistent with Issue 001. |
| C06-49 | p. 59, Appendix A | “Every conformational read is a committed spectrum of the compiled structural operator”; number of metastable states = multiplicity of near-zero eigenvalue; partition from eigenvector; eigenvalues dimensionless; near-zero machine zero; each spectrum committed at self-verified fixed point “internally exact to machine precision before commit.” | Tables 15, 21 | `[OBSERVED]` / `[UNVERIFIED]` | partial | Definitions internally consistent; operator/exactness/withheld mechanism unverified; no numeric “near-zero” cutoff stated (gaps are large in listed spectra). |
| C06-50 | p. 60, Table 15 + caption | All Table 15 values and caption (KaiB doublet λ0=0, λ1=0.000831, λ2=0.690649, λ3=0.746939, 2 basins; controls; AdK 12: 0, 0.542460, 0.876349, 0.944792, 1 basin; gap to λ2 0.690; KaiB |c0|²=0.5003; AdK |c0|²=1.000; KaiB: 94 residues; AdK: 214 residues, apo–holo Cα RMSD 7.13 Å, open–closed axis 12/12). | Table 15; PDB files | `[OBSERVED]` / `[DERIVED]` | partial | λ gap 0.690649−0.000831=0.689818→0.690 ✓; 214 residues ✓; 4AKE vs 1AKE Kabsch RMSD 7.1307 Å ✓; “94 residues” contradicted by Fig. 28 (98 aligned Cα) and PDB (A06-05); 12/12 operator unverified. |
| C06-51 | p. 60, Appendix B narrative | 26 conformers supplied unlabelled; assigned by sign/magnitude v2; deposited labels consulted afterwards; all 26 correct; basin separation 9.01 Å against “crystallographic 9.21 Å.” | Table 16; Fig. 28; PDB | `[OBSERVED]` / `[DERIVED]` | partial | 9.21 Å reproduced as 9.21045 Å over 98 aligned Cα; 9.01 Å/operator not reproducible; 5JYT is solution NMR (not crystallographic); blind protocol unverified; “whole-chain” is 98 aligned residues, not full 106/108 chains. |
| C06-52 | p. 60, Table 16 + caption | All 26 `v2` rows, assignments/labels/ok marks; caption basin 0 = six 2QKE chains, basin 1 = twenty 5JYT models; ranges +0.38…+0.41 vs −0.049…−0.056; 26/26 correct. | Table 16 | `[OBSERVED]` | supported | All 26 values present, signs consistent with labels; 6+20=26; means/sds of Table 16 record: ground +0.3963 (SD 0.00708), fold-switch −0.05357 (SD 0.00144), gap 0.4333, midpoint 0.16765; differs from Table 21’s declared separate record (A06-03). |
| C06-53 | p. 60, Independent ground-state formulation | Compiled operator E0 = −13.991065 dimensionless, absolute oracle error 7.1×10⁻¹⁵; single-fold reference lies +10.850055 above; weight ≈4.07×10⁻⁷; separate from blind spectrum. | Table 13; Fig. 30 | `[OBSERVED]` / `[DERIVED]` | partial | Figure 30 labels −3.141009 and −13.991065 → difference 10.850056, one part in 10⁻⁶ from stated +10.850055 (rounding; A06-validated non-error); weight/exactness unverified. |
| C06-54 | pp. 60–61, Appendix C | GB1: 149,361 measured / 160,000 = 93.35% coverage; 10,639 mean-filled; raw order-one through order-four fractions 0.185603, 0.429308, 0.308366, 0.076723; full-grid pairwise ceiling 0.614911 ≃ 0.615. | GB1 CSV; ANOVA reproduction | `[DERIVED]` | supported | CSV has 149,361 data rows; 160,000−149,361=10,639; coverage 93.350625%; raw fractions reproduce to 9 decimals with observed mean 0.080509685; pairwise sum 0.614911 ✓. |
| C06-55 | p. 61, Table 17 + caption | “maximally additive Box–Cox scale (λ* = −0.5), on which higher orders carry 0.260687 of total variance and 0.494138 of non-additive interaction variance”; rows: order 0 0.000000; order1 0.472441; order2 0.266872; order3 0.116495; order4 0.144191; ≥3 total 0.260687; ≥3 of interactions 0.494138; “Nearly half of all non-additive interaction variance lives at order ≥3.” | Table 17; reproduction | `[DERIVED]` | partial | Values reproduce exactly only with unstated shift: mean-fill raw grid then `(Fitness+0.01)^(−1/2)` (λ=−0.5); standard Box–Cox undefined at zeros (29,477 exact zeros). λ=−0.5 verified as additive peak; exact ratio 0.4941376 ✓; transformation detail missing. |
| C06-56 | p. 61, Table 18 + caption | Held-out R²: additive 0.199375; pairwise 0.614285; full-grid ceiling 0.615000; order≤3 0.883546; gain +0.269261; “Retaining terms through order three improves the test score by 0.269261 over the fitted pairwise comparator.” | Table 18 | `[OBSERVED]` | partial | Arithmetic difference exact (0.883546−0.614285=0.269261); full-grid ceiling matches 0.614911 rounded; split seed/model fitting not public, so scores unverified. |
| C06-57 | p. 61, Table 19 + caption | Learning-curve table: train fractions/n train (0.01/1,493; 0.02/2,987; 0.05/7,468; 0.10/14,936; 0.25/37,340; 0.50/74,680; 0.80/119,489); pairwise/order≤3 R² monotone; 10% order≤3 0.666193 exceeds pairwise at 80% 0.607403; separate run. | Table 19; GB1 total | `[DERIVED]` | supported | All n-train values match 149,361×fraction to rounding; monotonicity and 10% vs 80% comparison hold; scores themselves unverified without fit protocol. |
| C06-58 | p. 62, Appendix D + Table 20 + caption | Five-protein severity ladder: Ubiquitin 1D3Z 6% 1.000 rigid; RfaH 2LCL 18% 1.000 hinge; AdK 21% 1.000 hinge; KaiB 70% 0.501 refold; Lymphotactin 1J9O/2JP1 73% 1.000 refold; monotone 6<18<21<70<73; thresholds rigid<15%, hinge 15–50%, refold>50%; two-basin signature fires only for KaiB “in this record.” | Table 20; p. 39; PDBs | `[OBSERVED]` / `[UNVERIFIED]` | partial | Ordering arithmetic ✓; contact-turnover protocol unstated (standard Cα 8 Å proxy preserves ordering but not exact values); Lymphotactin refold vs |c0|²=1.000; KaiB weight 0.501 vs 0.5003/0.5022; see A06-02. |
| C06-59 | p. 62, Appendix E + Table 21 + caption | Pathway record from 6 2QKE chains + 20 5JYT models: seam spectrum [0.000000, 0.006879, 0.794736, 0.819399]; near-zero modes 2; ground mean +0.3943 (sd 0.0032), switched −0.0579 (sd 0.0018); gap 0.4413; centroid separation 0.4522; midpoint +0.1689; 0 deposited structures in gap; |c0|² deep 1.000 both, combined 0.502; “internally exact”; coordinate landmarks, no atomic TS/activation energy/rate. | Table 21; separate record | `[OBSERVED]` / `[DERIVED]` | partial | 0.3943−(−0.0579)=0.4522 ✓; gap/midpoint imply endpoints −0.05175/+0.38955 → 3.42 SD above switched mean for n=20 (unusual; A06-03); Table 16 record differs as declared; limitations appropriate; exactness/source unverified. |
| C06-60 | pp. 62–63, Appendix E + Table 22 + caption | AdK: six chain-A states (4AKE open; 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK closed); coordinate = Fiedler mode of seam operator; Table 22 coords +0.923, −0.027, −0.138, −0.171, −0.218, −0.229 and distances 36.66, 21.06, 20.91, 21.04, 21.15, 21.45 Å; `r = 0.984`; separate from 12-conformer blind test. | Table 22; PDBs | `[DERIVED]` | partial | Pearson r = 0.9837395→0.984 ✓; but closed-only r = −0.552 and Spearman 0.029 (A06-04); LID/NMP residue definition absent (standard ranges give different distances); 12/12 separate unverified. |
| C06-61 | p. 63, Appendix F | Page-14 plate combines actual photographs/editorial labels; source links identify originals; panels a–h credits/licenses; cropped; no endorsement; CC BY-SA panels retain license; other photos subject to source terms; image licenses do not license Seed IQ methods; ARC screenshots from replay interface unaltered; table links each complete replay. | PDF annotations; ARC scorecard | `[OBSERVED]` | partial | PDF URI annotations contain links for a–f/h, CC BY-SA, and five ARC replays; panel g (“User-supplied photograph”) has no source/link/license; screenshot integrity not independently checkable. |
| C06-62 | p. 63, Rights and licensing | © 2026 AIX Global, all rights reserved; authors permit deposit on academic preprint repositories; no CC except credited third-party images; Seed IQ™/methods/source/trade secrets proprietary; U.S. provisional patent applications filed; contact info@aix.us.com / https://aix.us.com. | PDF; Zenodo record | `[OBSERVED]` / `[UNVERIFIED]` | partial | Zenodo metadata license null, matching all-rights reserve; rights/contact consistent; patent filing and “permit deposit” terms not independently verified beyond deposit. |
| C06-63 | pp. 64–65, References [1]–[43] | Reference list entries and identifiers; all 43 entries cited in pp. 1–63; no gaps/duplicates. | PDF refs; companions; external checks | `[OBSERVED]` | partial | All numbers 1–43 cited at least once in body; [1] missing DOI 10.5281/zenodo.20585365/subtitle; [4] missing DOI 10.5281/zenodo.22236207/reworded title; [8] wrong title/author initial; [38]/[40] no public identifier; [24] incomplete volume/pages; see §7. |

---

## 3. Appendix tables and arithmetic/internal-consistency verification

This section records the value-level checks behind the ledger rows.

### 3.1 Table 15 (p. 60)

| Item | Paper value | Independent check | Result |
|---|---|---|---|
| KaiB blind gap | λ1=0.000831, λ2=0.690649; caption “gap to λ2 of 0.690” | 0.690649 − 0.000831 = 0.689818 | ✓ rounds to 0.690 |
| KaiB doublet / basins | λ0=0, λ1≈0, λ2=0.690649, λ3=0.746939; basins 2 | Sorted eigenvalues; λ1 gap 0.000831 vs λ2 0.690649; large gap | ✓ internally consistent |
| Ground-only control | n=6; λ1=0.858866, λ2=0.893096; basins 1 | PDB 2QKE has 6 chains | ✓ chain count; operator value `[UNVERIFIED]` |
| Switched-only control | n=20; λ1=0.898804, λ2=0.936134; basins 1 | PDB 5JYT has 20 models | ✓ model count; operator value `[UNVERIFIED]` |
| Adenylate kinase | 12 conformers; λ1=0.542460, λ2=0.876349, λ3=0.944792; basins 1 | Six PDB files × two chains = 12 chains | ✓ chain count; operator value `[UNVERIFIED]` |
| Wei/weight values | KaiB |c0|²=0.5003; AdK 1.000 | Matches Table 20/21 approximately (see A06-02) | partial (KaiB values differ by record) |
| KaiB residue count | “KaiB: 94 residues” | PDB 2QKE chain A has 98 Cα (1–98; SEQRES 108); 5JYT has 106 Cα; Fig. 28 says 98 aligned Cα; first 98 aligned residues have 5 differences → 93/98=94.9% identity (p. 37) | ✗ “94 residues” is contradictory/likely typo for 98 or 94.9% identity |
| AdK residue count | 214 residues | PDB chain A/B each 214 Cα | ✓ |
| apo–holo Cα RMSD | 7.13 Å | Kabsch fit 4AKE chain A vs 1AKE chain A over 214 Cα = 7.1307 Å | ✓ (other closed forms 7.11–7.20 except 1E4Y 6.80) |
| open–closed recovery | 12/12 | Operator/blind labels withheld; six structures × two chains exist | `[UNVERIFIED]` computation |

### 3.2 Table 16 (p. 60)

- Counts: 6 2QKE chains (chain A–F) and 20 5JYT models; 26 total; all 26 `asg = lbl`, `ok` = ✓. The 6 ground values are +0.3970, +0.4015, +0.3843, +0.3949, +0.3951, +0.4050; the 20 switched values range −0.0557 to −0.0490 (all negative). The stated cluster ranges (+0.38…+0.41 vs −0.049…−0.056) are correct.
- Computed statistics from the listed Table 16 values: ground mean +0.396300, sample SD 0.007080; switched mean −0.053570, sample SD 0.001442; between-record gap 0.4333, gap midpoint 0.16765, mean separation 0.44987. These are not the Table 21 pathway-record numbers, but the paper explicitly says Appendix E is a separate operator record.
- `2QKE` chain A vs `5JYT` model 1 over the 98 common Cα is 9.21045 Å; mean over the 20 5JYT models is 9.1745 Å (range 8.9936–9.3233 Å). This supports “whole-chain RMSD 9.21 Å” only over 98 aligned Cα, not full 106/108-residue chains; “crystallographic 9.21 Å” is a misnomer because 5JYT is solution NMR. The claimed 9.01 Å basin separation is not independent of the withheld operator.

### 3.3 Table 17 (p. 61) — reproduction

Using the public GB1 CSV (149,361 rows, 20 amino acids at four sites), building the 20⁴ grid, filling the 10,639 missing cells with the observed raw mean `0.080509685`, and applying the exact q-ary ANOVA decomposition:

- Raw-fitness order 1–4 variance fractions (normalized to total variance excluding mean): **0.185603096, 0.429307555, 0.308365997, 0.076723352** → exactly the paper’s [0.185603, 0.429308, 0.308366, 0.076723]. Pairwise ceiling = 0.614911; ≥3 total = 0.385089.
- Box–Cox reproduction: after the same raw mean completion, the fractions **0.472441443, 0.266872020, 0.116495404, 0.144191133** match Table 17 exactly only with the transform **`(Fitness + 0.01)^(−1/2)`** (i.e., λ = −0.5 with an **unstated +0.01 shift**). The sum is 1 (rounding), ≥3 total = 0.260686537 → reported 0.260687; ≥3 / non-additive = 0.494137633 → reported 0.494138.
- Because the GB1 fitness column contains **29,477 exact zeros** (19.74% of measured rows), a conventional Box–Cox transform `y^λ` (λ = −0.5) is undefined; the +0.01 shift is a material, undocumented analysis choice.
- With c=0.01 and λ=−0.5, the additive share (0.472441) is indeed a local/global maximum over the tested λ grid (λ = −2…1.5); “maximally additive” is supported for that parameterization.

### 3.4 Table 18 (p. 61)

- `0.883546 − 0.614285 = 0.269261` ✓. `0.615000` is the rounded full-grid raw ceiling `0.614911`; Table 9 correctly distinguishes this reference from a particular test split.
- Held-out scores depend on the undisclosed split seed and fitted models; they are not independently reproducible from the deposit.

### 3.5 Table 19 (p. 61)

- `n_train` against 149,361 × fraction: 1,493.61→1,493; 2,987.22→2,987; 7,468.05→7,468; 14,936.1→14,936; 37,340.25→37,340; 74,680.5→74,680; 119,488.8→119,489. All values are correct truncations/roundings.
- All pairwise and order-≤3 values are monotone; 10% order-≤3 `0.666193` > 80% pairwise `0.607403` ✓. The 80% values differ from Table 18 as the caption discloses.

### 3.6 Table 20 (p. 62)

- Ordering `6 < 18 < 21 < 70 < 73` ✓; threshold bins (`<15`, `15–50`, `>50`) are an ordering convention for this five-protein panel, as p. 39 acknowledges (“boundaries this family exhibits … rather than a general classification law fixed from five proteins”); Appendix D’s caption omits that caveat.
- Exact contact-turnover values are not reproducible from the paper because no contact definition (atom pair, cutoff, sequence separation, model/ensemble averaging) is given. A standard Cα–Cα <8 Å, |i−j|>3 symmetric turnover proxy gives approximately 2.7% (ubiquitin models 1 vs 10), 11.7% (RfaH 1 vs 20), 24.4% (4AKE vs 1AKE), 75.2% (2QKE vs 5JYT), 70.8% (1J9O vs 2JP1) — ordering similar to the table but exact values differ.
- KaiB `|c0|²` is 0.5003 in Table 15, 0.501 in Table 20, and 0.5022 (0.502) in Table 21; no single operator record is identified for Table 20.
- Lymphotactin is labeled “refold” at 73% while `|c0|²=1.000`; Table 12 lists a 41-conformer Lymphotactin workload (1J9O single + 2JP1 20 models × 2 chains = 41; verified from PDB), but its multiplicity is not reported. The caption says the two-basin signature “fires only for KaiB, the ensemble returning that signature in this record.” This makes the second refold’s classification rest solely on contact turnover, not on the advertised discrete spectral signature (see A06-02).

### 3.7 Table 21 (p. 62)

- Spectral values sorted: 0, 0.006879, 0.794736, 0.819399; two near-zero modes is consistent with the large gap (0.006879 vs 0.794736), although no numeric “near-zero” threshold is stated.
- `0.3943 − (−0.0579) = 0.4522` ✓ centroid separation.
- Gap midpoint/width relation: endpoints implied by width 0.4413 and midpoint 0.1689 are **−0.05175** and **+0.38955**. Relative to switched mean −0.0579 (sd 0.0018, n=20), the implied maximum approached point is **3.42 SD above the mean**; relative to ground mean +0.3943 (sd 0.0032, n=6), the implied minimum is 1.48 SD below the mean. The mean midpoint is 0.1682, not 0.1689 (a gap based on extrema need not equal the mean midpoint, so this latter point is not itself an error). Table 16’s separate record has its own means/sds and gap (0.4333; midpoint 0.16765).
- `|c0|²` deep 1.000/1.000 and combined 0.502 are consistent with p. 37’s 0.5022; “internally exact to machine precision” and “deposited structures in coordinate gap 0” are not externally checkable beyond the 26 sampled conformers.

### 3.8 Table 22 (p. 63)

- Pearson correlation recomputed from the six listed (coordinate, distance) pairs: **r = 0.98373955 → 0.984** ✓ (Fig. 10 reports 0.9837).
- Robustness: removing 4AKE (the only open structure) leaves five closed states with **r = −0.5517**; Spearman rank correlation across all six points is **0.0286**. The high Pearson value is essentially the open-vs-closed endpoint contrast (36.66 vs 20.91–21.45 Å), not a continuous monotonic track across the closed states.
- LID/NMP residue boundaries are never stated. Using the common AdK domain assignment (LID 122–159, NMP 30–59, Cα centroids) gives 4AKE 36.04 Å and closed states 19.45–20.02 Å, not Table 22’s 36.66/20.91–21.45 Å; a search over plausible contiguous ranges (e.g., NMP 29–66 / LID 122–158) reproduces the table’s values to ~0.02 Å. Thus the exact numbers depend on an unstated domain definition, though the qualitative correlation is robust to definition choice.
- “Fiedler mode” and “seam operator” are not defined; 12-conformer blind assignment is separate and operator-dependent.

### 3.9 Figure 30 energy gap (p. 39; referenced in Appendix B)

Figure 30 displays single-fold reference `−3.141009` and two-fold ground state `−13.991065`; their difference is **10.850056**, while p. 38, Fig. 30, and Table 13 state **+10.850055**. The 1×10⁻⁶ discrepancy is consistent with six-decimal display rounding of underlying values, not necessarily an error in the committed gap; it should be noted as a minor rounding inconsistency or handled by displaying fewer decimal places.

---

## 4. Candidate validated findings

Each finding below is stated conservatively. Severity follows the repository rubric; confidence is in the finding as stated, not in an ultimate claim about the withheld engine.

### A06-01 — FAQ “mean-fill can only lower, never inflate” higher-order share is contradicted by direct ANOVA simulation

- **Location:** p. 59 §21 Q10 (FAQ); pp. 60–61 Appendix C, Table 17.
- **Exact claim:** “The 6.65% of unmeasured cells are mean-filled and carry zero interaction variance, so they can only lower the measured higher-order share, never inflate it; the reported share is a floor.”
- **Problem:** The reasoning is mathematically wrong for ANOVA shares after mean completion, and the direction is inverted in a direct test on the paper’s own completed grid. A constant-imputed cell has zero raw variance individually, but imputation changes the marginal/interaction projections of all cells and can — in fact here does — increase the measured ≥3-body share. Therefore the reported shares cannot be called a floor on this argument.
- **Concrete evidence:** I exactly reproduced the paper’s raw and Box–Cox fractions (Section 3.3), then started from the paper’s completed 160,000-cell grid as pseudo-truth, randomly selected 10,639 cells (6.65%), replaced them with the remaining observed mean, and recomputed the exact ANOVA:
  - raw scale: baseline ≥3-body share **0.385089**; over **500/500 random masks** it rose to **0.418139–0.433128** (mean 0.425229; order-4 rose from 0.076723 to mean 0.126081).
  - Box–Cox scale (`(y+0.01)^−1/2`): baseline ≥3-body share **0.260687**; over 500/500 masks it rose to **0.305475–0.313430** (mean 0.308945); the mean ≥3 share of non-additive variance rose from 0.494138 to 0.5527.
  - In the paper’s own raw decomposition, mean-filling random cells increased the ≥3-body share in every one of 500 masks; it did not lower it.
  - Related analysis-detail gap: standard Box–Cox is undefined on the 29,477 exact zeros in GB1; the reported Table 17 fractions are reproduced only by adding an unstated **0.01** (`(Fitness+0.01)^−1/2`) and mean-filling raw before transforming. λ = −0.5 is indeed the additive-share peak for that shift.
- **Suggested severity:** Major. This is the explicit FAQ defense of the GB1 higher-order share and the claimed “floor”; the direction of the stated imputation bias is reversed on the paper’s completed grid. The held-out prediction comparison (0.8835 vs 0.6143) is a separate result and is not invalidated by this finding.
- **Confidence:** High for the mathematical/simulation result (exact ANOVA implementation matches all reported raw and Box–Cox fractions). Medium for how the actual non-random missingness behaves: our simulation uses the completed grid as pseudo-truth and random masks; the missing 10,639 cells in GB1 may not be missing at random. The finding is that the universal claim and the “zero interaction variance ⇒ floor” proof are invalid, not that the true GB1 higher-order share is necessarily lower than 0.385/0.261.
- **Counterargument/uncertainty:** The authors may mean that the imputed cells contribute zero variance in a direct decomposition of the observed subset under a different convention; no such convention is stated, and the full-grid ANOVA they actually report behaves in the opposite direction under the test above. The unstated +0.01 Box–Cox shift also needs disclosure/reproduction.

### A06-02 — Table 20 severity ladder: Lymphotactin is “refold” while |c0|² = 1.000; the two-basin signature only fires for KaiB

- **Location:** p. 62 Appendix D/Table 20; p. 39 §10; pp. 55–56, 59 FAQ; Tables 15, 21.
- **Exact claim:** Table 20: “Lymphotactin (1J9O/2JP1) 73 1.000 refold”; caption: “the two-basin signature (|c0|² → 0.5) fires only for KaiB, the ensemble returning that signature in this record”; p. 39: “the discrete confirmation (|c0|² → 0.5, two basins) firing on the balanced fold-switch ensemble.”
- **Problem:** The five-protein severity panel has two proteins labeled “refold” by the >50% contact-turnover cutoff, but only one (KaiB) exhibits the claimed discrete two-basin spectral signature; the second (Lymphotactin, 73% contact turnover) has |c0|² = 1.000, identical to the rigid/hinge rows. The paper reports a 41-conformer Lymphotactin quantum workload (Table 12: N=41; PDB check: 1J9O single + 2JP1 20 models × 2 chains = 41) but does not report its near-zero multiplicity or explain why it does not show the signature. Thus the “read alongside the two-basin spectral signature” validation is not demonstrated for the second refold, and the severity ladder’s refold class rests solely on an arbitrary, undefined contact-turnover threshold. In addition, KaiB |c0|² is 0.5003 (Table 15), 0.501 (Table 20), and 0.5022/0.502 (Table 21) without mapping Table 20 to an operator record; 0.5003 does not round to 0.501.
- **Concrete evidence:** Table 20 exact rows; Table 12 N=41; PDB counts (1J9O has 1 structure/no MODEL; 2JP1 has 20 MODELs × chains A/B = 40); Table 15/21 values. Contact-turnover definition is absent; a standard Cα–Cα <8 Å proxy gives a similar ordering but not the exact values (Section 3.6).
- **Suggested severity:** Medium (local/internal inconsistency and missing control in one of the five severity-ladder rows; not the main KaiB/GB1 headline result).
- **Confidence:** High that the table shows the stated values and that the spectral signature does not fire for Lymphotactin. Medium on whether this reflects an operator/ensemble imbalance or a mislabeling: the 1/40 conformer imbalance (1J9O vs 2JP1) could yield |c0|²≈1.000 even for a genuine two-fold pair, and Table 20’s caption explicitly qualifies “in this record.”
- **Counterargument/uncertainty:** If `|c0|²` is a dominant-configuration weight in an imbalanced 41-conformer ensemble, a near-1.000 value is not by itself proof that only one fold exists; the table does not state the operator record or basin multiplicity. The criticism is that the advertised discrete signature and the severity label do not corroborate each other for the second refold and that the 41-conformer result is unreported.

### A06-03 — Table 21 pathway-coordinate interval has an unresolved arithmetic/statistical tension

- **Location:** p. 53 §17; p. 62 Appendix E/Table 21.
- **Exact claim:** “Mean coordinates are −0.0579 for the switched fold and +0.3943 for the ground fold. An unoccupied interval of width 0.4413 separates the sampled groups, with midpoint v2* = 0.1689”; Table 21: ground mean +0.3943 (sd 0.0032), switched mean −0.0579 (sd 0.0018), gap 0.4413, centroid separation 0.4522, midpoint +0.1689, deposited structures in gap 0.
- **Problem:** The width/midpoint imply gap endpoints of **−0.05175** and **+0.38955**. The upper endpoint is only 0.00475 below the ground mean (1.48 SD, n=6), but the lower endpoint is 0.00615 **above** the switched mean (3.42 SD, n=20). For 20 roughly normal samples, the expected maximum is ~1.8–1.9 SD above the mean; a 3.42-SD extreme has probability ~0.6% per group. The gap midpoint 0.1689 also differs from the mean midpoint (0.1682), which is possible because the gap is between extrema, not means, but together the values suggest an inconsistency in one of: sd, gap width, midpoint, or the underlying pathway record. Table 16’s published v2 values (separate record) give gap 0.4333, midpoint 0.16765, mean +0.3963/−0.05357, SD 0.0071/0.0014; the paper explicitly calls Appendix E a separate operator record, so the difference itself is not a contradiction, but the Table 21 tension remains untestable without raw pathway coordinates.
- **Concrete evidence:** arithmetic in Section 3.7; Table 16 summary in Section 3.2. Also “deposited structures in coordinate gap 0” is true by construction for the 26 sampled conformers; the stronger p. 53/Fig. 38 statement “No deposited structure occupies that interval” has no PDB-wide scan provided.
- **Suggested severity:** Minor (would be Medium if raw pathway coordinates confirm a typo in a reported landmark; currently a consistency concern).
- **Confidence:** Medium: depends on the distribution being approximately normal and on rounded values; a genuine outlier among 20 conformers is possible; the sd could be a robust or rounded quantity. The separate-record statement is a valid counterargument to treating Table 16/Table 21 differences as errors.

### A06-04 — AdK coordinate `r = 0.984` is a single-open-endpoint correlation; “tracks domain closure” overstates and domain definition is absent

- **Location:** p. 53 §17; p. 18 Fig. 10; p. 63 Table 22/caption.
- **Exact claim:** “Across six deposited structures, the computed coordinate correlates with LID–NMP centroid separation at r = 0.984, spanning distances from 36.66 to approximately 21 Å (Fig. 10). The coordinate follows the observed domain-closure motion”; Table 22 caption: “The computed coordinate correlates with the independently measured LID–NMP separation at r = 0.984. The open structure and five closed structures locate the sampled endpoints of domain closure.”
- **Problem:** The Pearson coefficient is arithmetically correct (`0.9837395`), but it is effectively a binary open-vs-closed contrast: remove 4AKE and the five closed states correlate **negatively** (`r = −0.5517`); Spearman rank correlation over all six is **0.0286**. With n=6 and one extreme point, no confidence interval or robustness check is reported. “Follows the observed domain-closure motion” / “tracks” implies more than the data support; it supports separation of the open endpoint from the closed cluster. The “independent physical” distance is also computed from the same deposited coordinates used for the operator, so it is a different geometric functional of the same inputs, not an external experimental measurement. The paper never states the LID/NMP residue ranges; standard AdK domain ranges yield distances 0.6–1.5 Å smaller than Table 22, while other plausible ranges match to ~0.02 Å, so exact reproducibility requires the undisclosed definition.
- **Concrete evidence:** Recomputed Pearson r, closed-only r, Spearman; PDB-based domain-distance checks (Section 3.8); exact Table 22 values.
- **Suggested severity:** Medium (measurement-validity/statistical overstatement on a supporting coordinate validation; the separate 12/12 blind hinge classification is not affected).
- **Confidence:** High on the numerical robustness facts; medium-high on whether “tracks” is intended as monotone tracking across all six or only endpoint separation. The Table 22 caption’s “locate the sampled endpoints” wording is a genuine mitigating counterargument.

### A06-05 — Table 15 caption “KaiB: 94 residues” contradicts Fig. 28’s “98 aligned Cα residues” and the PDB; “crystallographic”/“whole-chain” mislabel an NMR/98-residue comparison

- **Location:** p. 60 Table 15 caption; p. 38 Fig. 28; p. 37 §8.
- **Exact claim:** Table 15 caption: “KaiB: 94 residues; adenylate kinase: 214 residues, apo–holo Cα RMSD 7.13 Å, open–closed axis recovered 12/12.” Fig. 28: “PDB 2QKE and 5JYT · 98 aligned Cα residues”; p. 37: “94.9% sequence identity between the solved states.” Table 16/Fig. 28 call 9.21 Å “crystallographic”/“whole-chain RMSD.”
- **Problem:** (i) PDB 2QKE chain A has 98 Cα (residues 1–98; SEQRES 108), 5JYT has 106 Cα; aligning the first 98 residues gives 5 differences, 93/98 = **94.9% identity**, which matches p. 37 and Fig. 28. “94 residues” is not supported by either structure and likely conflates 94.9% identity with 98 aligned residues. (ii) 5JYT is solution NMR (`EXPDTA SOLUTION NMR`, 20 models), not crystallographic, so “crystallographic 9.21 Å” is inaccurate. (iii) 9.21045 Å is reproduced only over the 98 aligned Cα, not the full 106/108-residue chains; “whole-chain RMSD” is loose. In contrast, AdK 214 residues and 7.1307 Å RMSD (4AKE vs 1AKE) are verified.
- **Concrete evidence:** PDB `EXPDTA`/Cα counts; sequence comparison; Kabsch RMSD 9.21045 Å over 98 common Cα; 214 Cα and 7.1307 Å for AdK; Table 15 caption text verified from the PDF.
- **Suggested severity:** Minor (structural metadata/terminology; the main 98-residue/9.21 Å facts are correct in Fig. 28).
- **Confidence:** High.

### A06-06 — FAQ scoring answer misdescribes the AlphaFold and Dream-RSI comparisons

- **Location:** p. 57 §21 Q1; p. 11 §2; p. 48 Table 13; p. 56 Fig. 41.
- **Exact claim:** “Against AlphaFold the score is held-out predictive accuracy on molecular tasks; against AlphaEvolve and Dream-RSI it is their own released benchmarks, measured by exact arithmetic rather than an evaluator’s sampled score. In every case Seed IQ does something none of the three can: it commits exactly what decides the question and proves the statement about it.”
- **Problem:** The paper reports no held-out predictive-accuracy run against AlphaFold. Its quantitative held-out GB1 score (0.8835) is against a **fitted additive/pairwise Potts/DCA comparator**; p. 11 explicitly says “GB1 supplies a numerical comparison against the stated additive-plus-pairwise predictor; its score is not an AlphaFold inference score,” and Table 13 labels the comparator “not an AlphaFold run.” KaiB and AdK are compared qualitatively to AlphaFold’s single-structure limitation, not to a held-out accuracy score. The Dream-RSI comparison is an exploration-policy/paradigm contrast (Fig. 20 explicitly says the panels do not constitute a matched-runtime benchmark), not an exact-arithmetic score on Dream-RSI’s released benchmarks. “In every case … proves the statement” is also false for fitted predictive/empirical structural results; “proven” applies only to the exact mathematical statements. The answer conflates “three systems compared” with three direct benchmarks.
- **Concrete evidence:** p. 11, Table 13 (`GB1 … fitted pairwise comparator 0.6143 … not an AlphaFold run`), Table 10 (capability comparison, not held-out accuracy), Fig. 20 caption.
- **Suggested severity:** Medium (central “what is beaten and how scored” framing; overstates direct comparisons).
- **Confidence:** High.

### A06-07 — FAQ fault-tolerance and hardware-agnostic claims exceed the cited companion evidence

- **Location:** p. 58 §21 Q4/Q5; p. 33 §5.3; p. 29 §5; companion [1].
- **Exact claims:** “iteration replaces depth. The computation runs as repeated short governed primitives, and the logical channel is restored at every composition barrier, so it composes to arbitrary depth without accumulated error and needs no distillation factory. The companion GFTQC and hydrogen-chain papers [1, 2] … establish and demonstrate this on hardware”; “GFTQC is quantum-hardware-agnostic … the computation completes and reaches the same committed result on any of them [superconducting, trapped-ion, or otherwise].”
- **Problem:** Companion [1] reports a **10-operation** primitive composition across 22,500 circuits with `Fgoverned = 1.0000` (runtime admissibility pass-rate) and zero detected logical errors; it does not exhibit arbitrary-depth composition or a proof of no accumulated error. Main p. 33 itself qualifies `Fgoverned`: “runtime admissibility pass-rate … not a separate claim of unit physical-state fidelity,” and says the general arbitrary-depth claim is “established in that companion, not asserted anew here.” Companion [1] says “hardware-agnostic **in design** and currently deployed on the IBM Heron r2/r3 QPU family”; all documented runs are on IBM superconducting Heron chips, with no trapped-ion or other-substrate demonstration. “Logical channel is restored at every composition barrier” is not a tested channel-restoration mechanism in the cited record; admissibility gates veto or commit lanes. Thus “arbitrary depth without accumulated error” and “any substrate reaches the same committed result” are overclaims relative to the public evidence and are `[UNVERIFIED]` at best. The roadmap simplification (“2030+ … assumes one very deep circuit behind distillation factories”) is also narrower than the range of hardware roadmaps.
- **Concrete evidence:** Companion [1] abstract/introduction/§7/§13.12 lines (10-op composition; Fgoverned pass-rate; hardware-agnostic in design, deployed on Heron); main p. 33 qualification; main p. 58 FAQ.
- **Suggested severity:** Medium (or Major if fault-tolerance/hardware-agnostic is treated as a headline public claim; I recommend Medium–Major normalization by the register owner). This finding concerns overstatement/evidence scope, not falsity of the withheld mechanism.
- **Confidence:** High on what companion [1] and main p. 33 actually report; `[UNVERIFIED]` for any unpublicized proof.

### A06-08 — “Results here that cross the classical boundary are quantum-computed” vs classically tractable examples and internal execution-route/kernel attribution tension

- **Location:** p. 58 §21 Q3 and Q10; p. 54 §18; p. 32 Table 8; p. 47 Table 12; p. 33 §5.3; p. 55 Fig. 40.
- **Exact claims:** Q3: “it uses exact classical computation where that suffices and governed quantum computation where what decides the question exceeds classical reach … the results here that cross the classical boundary are quantum-computed, not approximated.” Q10: “These GB1 numbers are produced through GFTQC executed on superconducting NISQ QPU hardware.” Table 8: every listed result (KaiB, AdK, severity ladder, GB1 interaction order, inverse solution) is executed through GFTQC. Fig. 40 caption: “not measured runtime or a hardware crossover for GB1 … GB1 measures representation advantage; the configuration curve alone is not a hardware resource benchmark.”
- **Problem:** Every main-paper demonstration object is classically tractable at its stated size (≤41 conformers; GB1 160,000 configurations; small spectra; etc.); no main-paper result is shown to exceed classical reach. The paper’s own Fig. 40 puts GB1 at 160,000 configurations near the bottom of the plot and explicitly disclaims a hardware crossover. Table 8 assigns all results to GFTQC while §18 says classical computation is used where sufficient; no result in this paper is reported as taking the classical route. For GB1, p. 33 says “interaction decomposition and inverse design are executed through governed quantum computation on QPU hardware; the numerical prediction scores are reproduced through their separate software evaluation,” whereas FAQ Q10 says “These GB1 numbers are produced through GFTQC.” No QPU job identifiers, raw records, or metering are disclosed; Table 12’s QPU times are scaled from a companion anchor, not per-workload metered. Thus the FAQ’s “results that cross the classical boundary” and “GB1 numbers produced through GFTQC” are ambiguous or unsupported for this paper’s reported results.
- **Concrete evidence:** exact quotes from Table 8, Table 12, p. 33, p. 54, Fig. 40; companion [1]/Table 12 scaling note; `[OBSERVED]`/`[DERIVED]`.
- **Suggested severity:** Medium (internal inconsistency and unverifiable hardware claim; does not by itself disprove the withheld execution).
- **Confidence:** High on textual tension; `[UNVERIFIED]` on whether any quantum execution occurred.
- **Counterargument:** The authors may intentionally execute small, inspectable objects on the quantum stack as demonstrations; Figure 40 explicitly calls GB1 a representation advantage, not a hardware crossover. Even so, the FAQ’s wording about “results that cross the classical boundary” and “these GB1 numbers … through GFTQC” should be corrected/clarified.

### A06-09 — Ruzsa/dilatation restatement overstates the bound and omits the stronger known lower bound

- **Location:** p. 50 §17; p. 26 §4.3; pp. 56–57 §19; Fig. 41; p. 64 references (no Ruzsa/GHR source).
- **Exact claim:** “For Ruzsa’s dilatation problem (maximize log |A−A| / log |A+A|, a lower bound for the constant C with |A−A| ≤ |A+A|^C), AlphaEvolve established C ≥ 1.188048 with a 2,003-element set (|A−A| = 807,667, |A + A| = 93,803). … Through governed fault-tolerant quantum computation Seed IQ proven the identical bound exactly at the d = 100 product — a set of 10³³⁰ elements. … The bound C ≥ 1.188048 is not merely reproduced — it is proven to hold, exactly, at a scale 327 orders of magnitude beyond the construction that established it.” (p. 50/p. 56 restate “bound held exactly at 10³³⁰ elements.”)
- **Problem:** The arithmetic is correct: the 2,003-element AlphaEvolve set `U1` has |U+U| = 93,803, |U−U| = 807,667, and log(807667)/log(93803) = **1.18804804**; 2003^100 ≈ 1.47×10³³⁰; product-set cardinality identities are elementary. But:
  1. For the same constant (`C6.43`: least C with |A−A| ≤ |A+A|^C for all finite A), the AlphaEvolve math-exploration paper records the known lower bound **1.2715 ≤ C6.43** (from a high-dimensional simplex construction; `log(1+√2)/log 2 = 1.2715`) and states that AlphaEvolve, unguided, found constructions around **1.21**; a 1.188048 bound is below the pre-existing known lower bound, not an improvement.
  2. AlphaEvolve’s white paper/math exploration states the 2,003-element U1 result as **1.1479 ≤ C6.44** (a different sum-difference constant, with the Gyarmati–Hennecart–Ruzsa formula `1 + log(|U−U|/|U+U|)/log(2 max U+1)`); the main paper takes the U1 set sizes and computes the 1.188 ratio for C6.43 without citing or discussing this distinction/known stronger bound. The reference list has no Ruzsa/GHR citation.
  3. A product construction `A ↦ A ⊕ M·A` preserves the ratio for every d; exhibiting a 10³³⁰-element set does not prove a larger universal constant than exhibiting the 2,003-element base set, nor does it require a quantum computation for a finite algebraic identity. “Beyond anything AlphaEvolve’s paradigm can represent or score” is a claim about a benchmark/evaluator cap not documented in the cited sources/this paper.
- **Concrete evidence:** Local `mathexplore.txt` Problem 6.43 text (`log(1+√2)/log 2 =1.2715… ≤ C6.43 ≤ 4/3`; “AlphaEvolve … only managed to find constructions giving a lower bound of around 1.21”), Problem 6.44 text (`1.1479 ≤ C6.44` for U1 2003); arithmetic 1.18804804 and 2003^100 = 10^330.168; web confirmation of U1 counts (teorth optimization-problems constant 3a, replay issue #352) and the AlphaEvolve C6.43 record.
- **Suggested severity:** Medium (mathematical significance/attribution overstatement; numbers are not fabricated and the product identity is valid algebra).
- **Confidence:** High on known bound/source distinction; medium on the authors’ intended claim (they may be comparing only against AlphaEvolve’s base set, not claiming a best-known bound). The “Ruzsa dilatation” name may be authors’ own framing rather than a standard name; even under that framing, the omission of 1.2715 and the source problem number should be corrected.
- **Counterargument:** If the purpose is to show an exact invariant can be carried to an enormous set, the product identity is valid and the ratio 1.188048 is correct for U1. The criticism is the unqualified “proven bound/not merely reproduced/327 orders beyond” framing and missing attribution/known-bound context.

### A06-10 — Mathematical “proven” claims lack public certificates, and discrepancy-1 max 11 is a known prior result presented without attribution

- **Location:** p. 58 §21 Q2; pp. 26–28 §4.2–4.4; pp. 56–57 §19.
- **Exact claim:** “every low-autocorrelation optimum to length 27 is proven maximal, the rank-48 product is exact across all 4,096 tensor coefficients, and the discrepancy-1 maximum of length 11 is accompanied by a proof that length 12 is impossible. ‘Proven’ means a mathematical statement that holds for all cases…”
- **Problem:** (i) The claimed proofs are summarized numerically but no witness sequences, LABS optimal sequences/certificates, rank-48 tensor data, SAT proof logs, or 33-step admissible-state records are included in the deposit/appendices; the exact objects cannot be independently checked. (ii) The discrepancy-1 maximum `C6.40(1) = 11` and `C6.40(2) = 1160` are known published results (mathexplore Problem 6.40 cites Konev & Lisitsa 2015; the paper cites [7], the 2014 SAT paper); the text presents the length-11/length-12 proof as Seed IQ’s own “complete governed search” without noting the prior result, which makes the contribution ambiguous (independent re-proof vs. novel result). (iii) LABS optima n=3–27 include known optima (Barker 7/11/13 merit factors are cited in the paper’s Fig. 17 caption), and “proven maximal” relies on withheld exhaustive verification. (iv) For the rank-48 matrix multiplication, 4,096 is the 16³ tensor entries (correct), but no factorization certificate is given.
- **Concrete evidence:** Local `mathexplore.txt` §23 (known C6.40(0)=0, C6.40(1)=11, C6.40(2)=1160; cited to Konev & Lisitsa); App. A–F contain no math certificate objects; Fig. 19 only shows the twelve-sign length-11 witness, not the length-12 impossibility certificate or the n=27 LABS optimum/certificates; no rank-48 tensor file.
- **Suggested severity:** Medium (reproducibility/citation-integrity gap in the math proof claims; not evidence the proofs are wrong).
- **Confidence:** High on absence of certificates and prior C=1 result; `[UNVERIFIED]` for the claimed Seed IQ proofs.

### A06-11 — Reference-list completeness and metadata errors

- **Location:** pp. 64–65, References [1]–[43]; in-text uses on pp. 50–58.
- **Exact claims/examples:**
  - **[1]** “D. Holt and D. Ovseyenko, Governed Fault-Tolerant Quantum Computing on Commodity NISQ Hardware: Surface-Code QEC, Universal FTQC Primitives, FTQC Composition, and Chemical-Accuracy FTQC across H2, LiH, H2O, BeH2 Ground States, and the BeH2 Strongly-Multireference Transition State on superconducting NISQ QPUs, AIX Global Innovations, June 2026, version 106.” The public companion (local `zenodo-20585365.layout.txt`) has DOI **10.5281/zenodo.20585365** and title ending “on the **IBM Heron r2 and r3 Families of QPUs**.” The DOI is omitted from the reference; main Zenodo record 22901503 lists 20585365 as a related identifier. “version 106” is not corroborated by the public record.
  - **[4]** “D. Holt and D. Ovseyenko, Demonstrating Exact Financial Risk Calculations on NISQ Quantum Hardware with Precision No Sampling Method Can Reach, AIX Global preprint (2026). Beats the audited NVIDIA STAC-A2 GPU risk record without sampling.” Public Zenodo DOI **10.5281/zenodo.22236207** (parent concept 22236206; verified via Zenodo API/local main record related identifier) is omitted; the public title is longer (“Demonstrating Exact Financial Risk Calculations on NISQ Quantum Hardware with Precision No Sampling Method Can Reach — Governed Fault-Tolerant Quantum Computation under Seed IQ on the Superconducting IBM Heron r2/r3 QPUs — Beating the NVIDIA STAC-A2 GPU Risk Record Without Sampling”).
  - **[8]** “P. C. Bellec and S. Fritz, On the beat-the-average game and related order statistics, arXiv:2412.15179 (2024).” Actual local/arXiv v5 title: **“On maximizing the probability of a linear inequality between iid random variables”** by **Pierre C. Bellec and Tobias Fritz** (earlier v1–v3 title “Optimizing over iid distributions and the Beat the Average game”); author initial “S.” is wrong. The paper’s main-text/Fig. 16 description of **0.400695 as an “analytic ceiling/limit”** also exceeds the source: the source shows `0.400695 ≤ max ≤ 0.417` and conjectures 0.400695 is exact. (Pages 25–35 are outside this slice, but [8] is in this reference list.)
  - **[38]** “Demonstrating Quantum Value on FeMoco, AIX Global companion manuscript (2026)” has no DOI/URL/public identifier (also noted in repository METHODOLOGY); **[40]** “Seed IQ ARC-AGI-3 implementation and timing records: SK48, authors’ technical campaign record (2026)” has no public identifier.
  - **[24]** OpenFold citation omits volume/pages/DOI (verified: Nature Methods 21, 1514–1524 (2024), DOI 10.1038/s41592-024-02272-z); title/authors/year are otherwise correct and the ~50,000 A100 GPU-hour figure is consistent with the paper.
  - **[15]** actual title has “A Third Order Cybernetics?” (capitalization/hyphen minor); [16] Lepskiy (Kybernetes 47(2), 249–261, DOI 10.1108/K-03-2017-0120) verified; [17] Umpleby (Constructivist Foundations 11(3), 455–465) verified; [21] ARC scorecard values/date verified against local JSON; [37] OpenAI URL/page title/date verified; [41]–[43] GitHub documentation URLs and the cited timing figures verified.
  - **Coverage:** all 43 reference numbers appear at least once in pp. 1–63; numbering is continuous with no gaps/duplicates. No uncited reference entries were found.
- **Suggested severity:** Minor (reference metadata/completeness), with the [8] ceiling mischaracterization noted as potentially Medium for the math discussion if treated outside this slice.
- **Confidence:** High for identifiers/metadata verified above; reference [38]/[40] status follows repository METHODOLOGY and absence of public identifiers.

### A06-12 — SeedLock / zero-trust / holographic memory / epistemic-resilience claims are asserted as established properties without public mechanism or test

- **Location:** pp. 51–53 §17; p. 59 §21 Q8; Fig. 37.
- **Exact claims:** “SeedLock is also the security of that shared state: it maintains the identity of the whole process and admits a change only once it survives the collective’s constraints, so corrupted or adversarial information from an internal agent can be refused rather than absorbed — a zero-trust discipline in which no agent’s claim is authoritative by virtue of its source”; “silent consensus … epistemic fault tolerance”; “unique to Seed IQ, and it is holographic: each committed unit of memory encodes the organization of its whole local context … reconstructable from any part of it … a region that is lost or corrupted is rebuilt from the rest; and a single compact unit can carry a learned capability to another agent without replaying the history that produced it.”
- **Problem:** No threat model, identity/authentication definition, adversarial behavior assumption, corruption experiment, checkpoint/restore test, or failure bound is public. “Zero-trust” has a specific security meaning (per-request verification, least privilege, no implicit trust zones); “no agent’s claim is authoritative by its source” is closer to Byzantine/trustless constraint checking and is not equivalent. The claim that a corrupted region can be rebuilt from any part is untested and potentially in tension with confidentiality/availability assumptions. Under the proprietary boundary these are `[UNVERIFIED]`, not false; presenting them in the FAQ as established security/resilience properties is an overclaim. Also, while FLP [12] is cited for classical consensus impossibility, no formal model/protocol for silent consensus is given.
- **Suggested severity:** Medium (security/capability overstatement in discussion and FAQ; conceptual, not headline empirical result).
- **Confidence:** High on absence of public evidence; medium on whether authors intended these as design goals vs demonstrated properties (the text repeatedly says “is”, “can be refused”, “rebuild”).
- **Counterargument:** Issue 001 explicitly withholds internal governance/memory mechanisms; the paper may be reporting the authors’ system design rather than a claim independently provable from public data. The recommendation is qualification/marking as unverified, not treating the absence as proof of falsity.

### A06-13 — “Active inference” extension claim is unverifiable/definitional

- **Location:** p. 51 §17; p. 12 §3.1; ref. [10].
- **Exact claim:** “Its active-inference engine extends the Active Inference tradition of Friston’s Free Energy Principle [10] … beyond its conventional variational formulation. Conventional active inference carries inference by variational free-energy minimization and message passing over the factor graph of a fixed generative model; AMAC uses neither — no variational approximation, no factor graphs, no sampling: the governed engine is deterministic…”
- **Problem:** Friston’s free-energy principle is not identical to a single “conventional variational active inference” implementation; active inference includes discrete and continuous formulations and various approximate inference schemes. Claiming an undisclosed deterministic engine with none of the named inference machinery “extends” active inference is a lineage/definition claim that cannot be checked. It is `[UNVERIFIED]` and potentially an overclaim if read as a technical extension; reference [10] supports the free-energy principle, not the AMAC claim.
- **Suggested severity:** Minor (conceptual/citation framing).
- **Confidence:** High on unverifiability; counterargument: authors are defining an architectural lineage, and proprietary method is withheld.

### A06-14 — Luhmann citation in §17 is not accurately characterized as arguing for third-order cybernetics

- **Location:** p. 50 §17; ref. [14].
- **Exact claim:** “Higher orders have been proposed repeatedly — Luhmann [14], Boxer and Kenny [15] and Lepskiy [16] each argue for a third, and Umpleby records that the numbering itself remains disputed [17]—”
- **Problem:** Luhmann’s *Social Systems* is generally framed as second-order observation/autopoietic systems theory; Luhmann explicitly treats the “third order” as second-order observation of how two second-order observers observe each other, not as a new third-order cybernetics. Secondary commentary describes him as cybernetic but notes he did not call his approach cybernetic; the “third-order” label is an interpretive reading. Boxer & Kenny (1990) and Lepskiy (2018) do explicitly argue for a third order (verified); Umpleby’s article supports the second-order framing. Thus “Luhmann … argue[s] for a third” is overstated/misattributed. Minor punctuation error `[17]— Three` in the same sentence.
- **Suggested severity:** Minor (isolated citation/conceptual attribution).
- **Confidence:** Medium-high; note interpretive literature may call Luhmann “third order,” so wording should be “often interpreted as” rather than “argue for.”
- **Evidence check:** External check (2026-12-27) of Luhmann/Simoes et al. quote and Paetau “Luhmann never declared his own approach cybernetic”; local refs [15]–[17] and publisher metadata.

### A06-15 — §19 describes FWAA as a future “testable scientific consequence” although it is a retrospective analysis of already measured data

- **Location:** p. 57 §19; p. 44 §13; p. 54 §17.
- **Exact claim:** “Once established, the same object is inverted and returns FWAA at 8.762× measured wild-type activity — and that design is a testable scientific consequence whose measurement becomes evidence for the next cycle.”
- **Problem:** The paper’s own §13 calls the FWAA result “a retrospective design test over measured variants”—FWAA’s Fitness value 8.76196565571 is already in the Wu et al. dataset (and is the global measured maximum). No new experiment/measurement is performed. Calling it a future testable consequence is misleading; it is a retrospective design/validation result and a candidate for prospective testing. Minor rhetorical overstatement.
- **Suggested severity:** Minor.
- **Confidence:** High (directly contradicted by p. 44 wording).

### A06-16 — Appendix F panel g has no source link/attribution despite “source links below identify original photographs”; patent/licensing claims partly unverifiable

- **Location:** p. 63 Appendix F; p. 63 rights/licensing.
- **Exact claim:** “The page-14 plate combines actual photographs with editorial labels … Source links below identify the original photographs.” Panel g: “User-supplied photograph of a mobile-robot fleet in warehouse aisles; cropped.” Rights: “U.S. provisional patent applications have been filed.”
- **Problem:** The PDF URI annotations contain links for panels a–f, h, the CC BY-SA license, and the AIX site; panel g has no link/author/license, only “user-supplied photograph,” so the claim that source links identify the original photographs is not true for g. Also “U.S. provisional patent applications have been filed” cannot be verified from the deposit (no application numbers); it is an unverified status claim, not a technical result. Other links/licenses (including five ARC replay links) are present and valid.
- **Suggested severity:** Minor.
- **Confidence:** High for missing panel-g link; `[UNVERIFIED]` for patent.

### A06-17 — §20 mislabels companion [3] as chemistry/finance context

- **Location:** p. 57 §20; refs. [2]–[4].
- **Exact claim:** “The companion chemistry and finance campaigns provide further execution context [2, 4, 3] (Holt and Ovseyenko, 2026).”
- **Problem:** [2] is the hydrogen-chain quantum-chemistry companion; [4] is the financial-risk companion; [3] is “Demonstrating Quantum Value by Solving the Six Remaining Clay Millennium Problems” (mathematics), not chemistry/finance. The grouping mislabels [3] or omits a third category. Minor.
- **Suggested severity:** Minor.
- **Confidence:** High (local companion titles).

### A06-18 — Disclosure/reproducibility claim overstates public inputs and certificates (respecting Issue 001 boundary)

- **Location:** pp. 57, 59 §20/§21 Q9; pp. 59–63 Appendices A–F; p. 49 §16.
- **Exact claim:** “The paper discloses inputs, results, comparison classes and the operational execution interface”; p. 49 “The public results, inputs and definitions permit independent numerical comparison”; “Disclosed: the committed results, their validation against independent structural, experimental, and mathematical references…”
- **Problem:** The deposit includes summary output tables but not the inputs/definitions needed for independent numerical recomputation: no compiled operator matrices/Hamiltonians/parameters, no conformer coordinate list or exact label mapping for the 26/12/41 ensembles, no GB1 split seed/training/model-fitting protocol, no contact-turnover definition, no LID/NMP residue ranges, no pathway-coordinate raw values, no mathematical certificates/witness sequences/tensor data, and no QPU job IDs/logs. For a reader, the structural references (PDB, GB1 CSV, ARC scorecard) are independently checkable, but the core claims that the withheld Seed IQ operators produce the listed values are not. This is a reproducibility gap rather than a falsity finding; respecting Issue 001, I do not request disclosure of proprietary mechanisms. Suggested wording: distinguish publicly reproducible structural checks from privately produced committed values.
- **Suggested severity:** Minor–Medium (qualification/documentation claim, not a technical error). I suggest Minor for the wording; the boundary is recorded in Issue 001.
- **Confidence:** High on what is absent from the public deposit.

### A06-19 — Validated minor arithmetic/format notes (not separate major findings)

- Fig. 30 energy difference 1×10⁻⁶ rounding (Section 3.9); recommended display with consistent precision.
- Table 17 sums to 0.999999 due to rounding; ≥3 total 0.2606865 → 0.260687, ratio 0.4941376 → 0.494138; correct.
- Table 15 λ-gap 0.690649−0.000831=0.689818→0.690; correct.
- Table 18 gain 0.269261 exact; Table 19 n counts correct.
- p. 50 duplicated citation style `Hopfield’s (1982) [18] (Hopfield, 1982)` and p. 50 `[17]— Three` punctuation; typographic.
- Table 20 “RfaH (2LCL)” is the RfaH C-terminal domain (2LCL; Fig. 31 says RfaH-CTD), not full-length RfaH; minor nomenclature.
- Table 15 “KaiB: 94 residues” and “crystallographic”/“whole-chain” wording — A06-05.

---

## 5. Validated non-errors / rejected false positives

To prevent later re-flagging, the following checks passed or rejected candidate suspicions:

| Check | Result | Evidence |
|---|---|---|
| Table 15 λ2−λ1 “gap 0.690” | **Correct** (0.689818) | arithmetic |
| Table 15 AdK 214 residues; AdK Cα RMSD 7.13 Å | **Correct** (4AKE–1AKE Kabsch 7.1307 Å; 214 Cα) | PDB |
| Fig. 28 “98 aligned Cα residues” / 94.9% identity / 9.21 Å RMSD | **Correct** over 98 aligned Cα (93/98=94.9%; 9.21045 Å) | PDB + sequence alignment |
| Table 16 26/26 values/ranges | **Internally correct** (6+20; all signs/labels agree) | Table 16 |
| Table 17 raw-fitness fractions | **Correct** to 9 decimals | GB1 CSV ANOVA |
| Table 17 Box–Cox fractions and λ*=−0.5 | **Correct/validated** with undocumented +0.01 shift; −0.5 is additive maximum in scan | GB1 CSV ANOVA |
| Table 17 sum / ≥3 totals / ratio | **Correct** (0.999999 sum due rounding; 0.2606865→0.260687; 0.4941376→0.494138) | arithmetic |
| Table 18 gain 0.269261 and full-grid ceiling 0.615 | **Correct** (0.614911 rounded) | arithmetic |
| Table 19 n_train/monotone/10%-vs-80% | **Correct** | arithmetic |
| Table 20 ordering 6<18<21<70<73 | **Correct** as listed | arithmetic |
| Table 21 mean separation 0.4522 | **Correct** (0.3943−(−0.0579)) | arithmetic |
| Table 22 Pearson r=0.984 | **Correct** (0.9837395) | arithmetic |
| GB1 counts 149,361/160,000 = 93.35%; missing 10,639 | **Correct** (93.350625%) | CSV |
| GB1 FWAA fitness 8.762× WT | **Correct** (8.76196565571/1.0; global max) | CSV |
| ARC scorecard 100%, 25/25, 183/183, 6,921 actions, 0 resets | **Correct** | `arc-scorecard.json` |
| ARC 168/183 at 115, mean level score 112.35, baseline 17,135, 2.5× fewer; final five 38 levels/2,008 actions | **Correct** (mean 112.347; 168; 17,135; final five each verified) | JSON |
| 20⁴ = 160,000 (Fig. 40) | **Correct** | arithmetic |
| 2003^100 ≈ 1.47×10³³⁰; log(807667)/log(93803)=1.188048; U1 counts | **Correct** (external primary-adjacent record confirms U1 sizes; main issue is significance/source framing A06-09) | math + external check |
| Reference [37] OpenAI page exists/title/date; [41]–[43] docs/figures exist; [15]–[17], [24], [16] metadata | **Verified** (with noted minor omissions) | web/local |
| All 43 references cited in body | **Correct** (each 1–43 appears ≥1 time in pp. 1–63) | text scan |
| Appendix F panel a–f/h/CC-BY-SA/ARC replay links | **Present** in PDF URI annotations; five replay links; panel g absent (A06-16) | PDF QDF/annotation check |
| Table 20 thresholds as general law | **Not a false claim**: p. 39 explicitly says these are panel-specific boundaries, not a general classification law; Appendix D caption omits that caveat | p. 39 |

**Rejected candidate false positives:**

- “Table 22 r=0.984 is fabricated/wrong” → **False**; recomputation gives 0.9837395. The criticism is robustness/overstatement (A06-04), not arithmetic.
- “Table 17 raw fractions do not sum to 1 / order-0 missing” → **False**; order-0 is the constant term and carries zero variance; orders 1–4 sum exactly to 1.
- “λ*=−0.5 is not the maximally additive Box–Cox scale” → **False** under c=0.01 shift; additive fraction peaks near −0.5 in our scan. The real issue is the unstated +0.01 shift and mean-fill direction.
- “Ruzsa base-set counts 807,667/93,803 are invented” → **False**; U1 counts verified externally and ratio is correct. The issue is the omitted known lower bound 1.2715 and problem/attribution context (A06-09).
- “AdK 214 residues / 7.13 Å RMSD are wrong” → **False**; verified from PDB.
- “GB1 dataset row count/coverage wrong” → **False**; exact CSV counts verified.
- “Fig. 30 energy gap is materially wrong” → **False/minor**: 1×10⁻⁶ rounding of displayed endpoints; see A06-19.
- “Table 21 centroid separation / mean midpoint arithmetic is wrong” → **False** for 0.4522 and mean midpoint 0.1682; the statistical endpoint concern is A06-03, not a proven arithmetic error.

---

## 6. Uncertainties and access limits

1. **Withheld Seed IQ internals:** operator matrices/Hamiltonians, conformer coordinate values, conformer label files, adaptive inference/SeedLock/memory mechanisms, self-verification, and the exact GFTQC execution stack are proprietary. All values depending on them are `[UNVERIFIED]`; Issue 001 applies.
2. **No public code/data repository or certificates:** The deposit contains no compiled operator, no mathematical witness/certificate files (LABS sequences, rank-48 tensor, discrepancy-1/2 proof logs, Ruzsa base set/product construction), no GB1 split indices/training code, and no QPU job identifiers/logs. Public appendices are summary tables only.
3. **Undisclosed analysis definitions:** Box–Cox +0.01 shift; GB1 split seed/model fitting; contact-turnover definition; “near-zero” eigenvalue threshold; LID/NMP residue ranges; “Fiedler mode” and “seam operator” definitions; how basin separation 9.01 Å is computed from v2. These prevent exact independent reproduction even where the high-level numbers are plausible.
4. **QPU/hardware evidence:** Table 12 times are scaled from a companion anchor, not metered per workload; GB1 is not itemized; FAQ/p. 33 conflict on whether GB1 prediction numbers are quantum-produced or software-evaluated; no job IDs/raw records in this deposit. Companion [1] is a self-published AIX preprint, not independently replicated.
5. **Companion [38] and [40]:** No public identifier/locatable record; [38] FeMoco and [40] ARC implementation/timing records are inaccessible; [1], [4] DOIs are public but omitted from the main reference list.
6. **External pages/snapshots:** Zenodo record 22901503, companion records, ARC scorecard, OpenAI page, and GitHub docs were checked as dated snapshots (2026-12-27); future changes are possible. Web check of the Luhmann/third-order issue is interpretive; the report treats it as a minor wording problem.
7. **Photo/ARC screenshot integrity:** Appendix F credits and links are present for panels a–f/h; panel g's user-supplied provenance and screenshot alteration claims cannot be independently verified from the PDF.
8. **No tests/gates:** Per assignment, no repository tests, linters, formatters, or smoke runs were executed; only read-only calculations and source checks were done.

---

## 7. Reference-list audit (pp. 64–65)

All references [1]–[43] are cited at least once in pp. 1–63; no uncited entry or numbering gap was found. Status below is limited to what was checked.

| Ref | Check/status | Notes |
|---|---|---|
| [1] | **Incomplete identifier** | Public companion DOI omitted: 10.5281/zenodo.20585365; public title ends “on the IBM Heron r2 and r3 Families of QPUs”; “version 106” unverified. |
| [2] | Verified | DOI 10.5281/zenodo.22134167 matches local Hydrogen Chain companion. |
| [3] | Verified | DOI 10.5281/zenodo.22179463 matches local Clay Millennium companion; §20 misclassifies it as chemistry/finance (A06-17). |
| [4] | **Incomplete identifier/reworded title** | Public DOI 10.5281/zenodo.22236207 (concept 22236206) omitted; title is shortened/paraphrased. |
| [5] | Verified standard citation | AlphaFold 3, Nature 630, 493–500 (2024). |
| [6] | Verified | AlphaEvolve, arXiv:2506.13131 (16 Jun 2025); local text matches. |
| [7] | Verified | Konev & Lisitsa SAT 2014 entry; local mathexplore cites the 2015 extended version for C6.40(1)=11 and 1160. |
| [8] | **Wrong title/author initial; bound mischaracterized in body** | Actual title “On maximizing the probability of a linear inequality between iid random variables” / earlier “Optimizing over iid distributions and the Beat the Average game”; author Tobias Fritz (“S. Fritz” wrong); 0.400695 is a lower bound/conjecture, not an “analytic ceiling/limit”. |
| [9] | Verified | Local Dream-RSI text; arXiv:2609.14858v2 (6 Oct 2026), authors/affiliations match. |
| [10] | Verified | Friston 2010, Nat. Rev. Neurosci. 11, 127–138. |
| [11] | Verified standard citation | von Foerster 1974. |
| [12] | Verified | Fischer–Lynch–Paterson 1985, J. ACM 32(2), 374–382. |
| [13] | Verified | Wiener 1948. |
| [14] | Citation exists; **mischaracterized in body** | Luhmann 1984/1995; “argues for a third” overstated (A06-14). |
| [15] | Verified; minor title case | Boxer & Kenny 1990, HSM 9(4), 205–224; DOI 10.3233/HSM-1990-9403. |
| [16] | Verified | Lepskiy 2018, Kybernetes 47(2), 249–261; DOI 10.1108/K-03-2017-0120. |
| [17] | Verified | Umpleby 2016, Constructivist Foundations 11(3), 455–465. |
| [18] | Verified | Hopfield 1982, PNAS 79(8), 2554–2558. |
| [19] | Verified | Ackley–Hinton–Sejnowski 1985, Cognitive Science 9(1), 147–169. |
| [20] | Verified | Maturana & Varela 1980. |
| [21] | Verified values/date | ARC scorecard: 100%, 25/25, 183/183, 6,921 actions, published 2026-07-25; tags Seed IQ/AIX; 0 resets; 17,135 baseline actions. |
| [22] | Verified | ColabFold, Nature Methods 19, 679–682 (2022). |
| [23] | Verified | FastFold arXiv:2203.00854; 128 cores × 11 d × 24 = 33,792 core-hours ✓. |
| [24] | Verified content; **incomplete citation** | OpenFold Nature Methods 21, 1514–1524 (2024), DOI 10.1038/s41592-024-02272-z; ~50,000 A100 GPU-hours consistent. |
| [25] | Verified standard citation | Chakravarty & Porter, Protein Science 31, e4353 (2022). |
| [26] | Verified | Gorini–Kossakowski–Sudarshan 1976, J. Math. Phys. 17, 821. |
| [27] | Verified | Jumper et al. 2021, Nature 596, 583–589. |
| [28] | Verified | Khan et al. 2011, Science 332, 1193–1196. |
| [29] | Verified | Lindblad 1976, Commun. Math. Phys. 48, 119. |
| [30] | Verified | Müller & Schulz 1992, J. Mol. Biol. 224, 159–177. |
| [31] | Verified | Müller et al. 1996, Structure 4, 147–156. |
| [32] | Verified | Porter & Looger 2018, PNAS 115, 5968–5973. |
| [33] | Verified | Tseng et al. 2017, Science 355, 1174–1180. |
| [34] | Verified | Weinreich et al. 2006, Science 312, 111–114. |
| [35] | Verified | Wu et al. 2016, eLife 5, e16965; dataset matches. |
| [36] | Verified | Local companion DOI 10.5281/zenodo.22776953; title/date match. |
| [37] | Verified | OpenAI page “On the Navier–Stokes Millennium Prize Problem,” 8 Sep 2026; URL resolves per snapshot. |
| [38] | **No public identifier** | FeMoco companion; not locatable via public identifier (METHODOLOGY notes this). |
| [39] | Verified | Spatzal et al. 2011, Science 334, 940; DOI and PDB 3U7Q. |
| [40] | **No public identifier** | AIX technical campaign record SK48; private/unlocatable. |
| [41] | Verified | AlphaFold 3 performance doc URL; 62–2,547 A100-s table matches. |
| [42] | Verified | AlphaFold-Multimer v2.3.0 technical note URL; content matches. |
| [43] | Verified | AlphaFold repo/README URL; 4.9–18,824 s table matches. |

**Additional reference notes:** Reference [1] is cited as the “original GFTQC campaign” on pp. 29, 31–33, 36, 58; its public DOI/title should be added. Reference [4] is cited on p. 21 and p. 57; its DOI should be added. Reference [8] is cited on pp. 25/26/50? and in Fig. 16; its title/author and the “ceiling” wording should be corrected. References [38]/[40] should be marked as private/unavailable rather than presented with ordinary bibliographic identifiers. Reference [1]’s “version 106” and [4]’s shortened title are not independently verifiable as stated.

---

## 8. Bottom line for the main audit

- **Strongest candidate findings from this slice:** A06-01 (mean-fill floor claim contradicted by exact ANOVA simulation; undocumented Box–Cox +0.01 shift), A06-06 (FAQ scoring describes non-existent AlphaFold-held-out and Dream-RSI benchmark comparisons), A06-07 (fault-tolerance/hardware-agnostic FAQ claims exceed companion evidence), A06-08 (classical-boundary/GFTQC attribution tension), A06-04 (AdK correlation driven by one open endpoint; domain definition absent), A06-02 (Lymphotactin severity-ladder refold lacks two-basin signature; Table 20 |c0|² record ambiguity), and A06-09 (Ruzsa bound presentation omits known stronger bound and source context).
- **Verified arithmetic that should not be re-flagged:** Table 17 raw/Box–Cox fractions (with the shift caveat), Tables 18–19 arithmetic, Table 15 gaps and AdK RMSD, Fig. 28 98-residue RMSD/identity, Table 22 Pearson r, GB1 counts/FWAA, ARC scorecard/final-five totals, and the `20⁴`/`2003^100` calculations.
- **Residual boundary:** Core spectral/operator/memory/quantum-execution claims remain `[UNVERIFIED]` under Issue 001; the findings above are public-claim, arithmetic, citation, and internal-consistency issues, not claims that withheld mechanisms are false.
