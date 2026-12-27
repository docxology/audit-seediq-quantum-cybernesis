# Audit 05 — Main-paper claims, pages 36–49

**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503.
**Slice:** printed pages 36–49; §6.1, §§7–16; Figures 27–36; Tables 9–14.
**Auditor:** A05. **Date:** 2026-12-27.

## 1. Scope and methods

This audit inventories the substantive public claims in pages 36–49 and binds each to the evidence the paper offers or to ordinary public evidence I could check. It covers the KaiB multireference result, the adenylate-kinase (AdK) hinge result, the five-protein severity ladder, the GB1 pairwise-ceiling theorem and decomposition, held-out prediction, the synthetic fourth-order fold and unbounded-gap argument, the FWAA inverse-design test, the capabilities tables, the resource account, the result tables, and the evaluation protocol.

The proprietary boundary was respected: the Seed IQ internal method, operators, convergence procedure and self-certification are withheld, and their absence is not by itself a defect. Claims that depend on those mechanisms are marked `[UNVERIFIED]`. I did not attempt to reconstruct the withheld operators.

**CogSecSkills applied:**
- `critical_review.claim_evidence_audit` — claim inventory and claim-to-evidence binding.
- `critical_review.logical_coherence_review` — internal consistency and class/level distinctions.
- `critical_review.reproducibility_assessment` — whether public inputs and definitions permit independent checks.
- `critical_review.statistical_validity_review` — ANOVA, imputation, split design, and uncertainty.
- `critical_review.measurement_validity_review` — whether a reported quantity measures the named construct.
- `critical_review.citation_integrity_review` — spot-checks of the resource and literature claims.
- `critical_review.red_team_review` — counterarguments against candidate findings.
- `research_methods.evidence_grading` — confidence and severity normalization.

**Independent checks performed (scratch only; no project tests/gates):**
- Parsed PDB 2QKE and 5JYT: counted chains/models, aligned Cα atoms, and computed sequence identity and Kabsch RMSD. Parsed the six AdK PDBs and computed whole-chain Cα RMSD and chain counts.
- Re-computed the GB1 four-site ANOVA variance decomposition from `four_mutations_full_data.csv` (149,361 measured variants) with the stated mean completion and verified all reported fractions and the pairwise bound.
- Checked GB1 maxima, wild-type value, missing-cell count, and the Box–Cox input domain.
- Fitted additive and pairwise OLS models on random 80/20 splits as a robustness check on the pairwise comparator and its predicted optimum (not a claim of reproducing the withheld Seed IQ model).
- Checked Table 9–12 arithmetic, the scaling arithmetic from the companion anchor, the unbounded-gap numbers, and the AdK correlation from Table 22.
- Checked the cited AlphaFold training/inference numbers and the selectivity of the MSA-time citation.

Evidence labels follow the audit methodology: `[OBSERVED]`, `[DERIVED]`, `[INFERENCE]`, `[UNVERIFIED]`.

---

## 2. Claim inventory

Verdicts use the requested vocabulary. Where a claim has a validated external component and an unverified internal component, it is marked `partial`.

| ID | Page / § | Claim (short quote or tight paraphrase) | Evidence offered | Type | Verdict | Notes |
|---|---|---|---|---|---|---|
| A05-C01 | 36, §6.1 | Proof concerns the computed quantity, distinct from biological validation; both diagnostics and agreement with independent references are reported. | Conceptual distinction; later references. | [OBSERVED] / [INFERENCE] | supported | Sound methodological distinction. |
| A05-C02 | 36, §6.1, Fig. 27 | Three conditions govern every composition barrier (compile, execute in envelope, arbitrary physical/identity admission); only admitted partial commitments advance. | Companion [1, §3.7]; proprietary internal tests. | [OBSERVED] / [UNVERIFIED] | unverified | The stated interface is clear; the purported self-verification and stabilization mechanisms are withheld. |
| A05-C03 | 36, §6.1 | Repeatability and independent-reference agreement are different evidence; KaiB oracle, withheld labels, GB1 held-out scores and FWAA fitness each test a different link. | Conceptual. | [OBSERVED] | supported | Appropriate epistemic distinction, subject to whether each test is actually independent (see A05-F03). |
| A05-C04 | 36, §6.1 | Once admitted, an object updates the agents’ world models and completes the Intelligence + Quantum loop. | Architectural assertion. | [UNVERIFIED] | unverified | No externally testable loop record in this slice. |
| A05-C05 | 36, §7 | Seed IQ determines that the objective needs state multiplicity, obtains the low-lying spectrum, and the doublet establishes a two-fold representation; the eigenvector then organizes conformers. | Asserted operator result; Appendix A. | [OBSERVED] / [UNVERIFIED] | unverified | Depends on the withheld operator and selection procedure. |
| A05-C06 | 36, §7 | The blind conformational spectrum (Appendix A) and the pathway construction (Appendix E) are separate operator records; their eigenvalues are not interchanged. | Separate appendix tables (Table 15 vs Table 21). | [OBSERVED] | supported | Internally consistent distinction; the two records are indeed presented separately. |
| A05-C07 | 37, §8 | KaiB states share 94.9% sequence identity; 26 conformers = 6 ground chains + 20 fold-switched NMR models, supplied unlabeled. | Tseng et al. [33]; PDB files. | [OBSERVED] / [DERIVED] | supported | PDB check: 2QKE has six chains and 5JYT has 20 models; chain A/common-98 identity = 93/98 = 94.898%. |
| A05-C08 | 37, §8 | Before computation the intelligence fixes the answer type as the dimension of the near-zero spectral part; after computation it returns two and refuses a single-structure answer. | Assertion about internal procedure. | [UNVERIFIED] | unverified | Cannot be tested without the withheld method; the pre-commitment claim has no public timestamp or protocol. |
| A05-C09 | 37, §8 | Near-zero doublet separated from bulk; each eigenpair internally verified exact before commitment; multiplicity = two. | Appendix A Table 15; proprietary verification. | [OBSERVED] / [UNVERIFIED] | unverified | Table 15 reports λ0=0.000000, λ1=0.000831, λ2=0.690649; the spectrum is an internal record, not an independent reproduction. |
| A05-C10 | 37, §8, Fig. 29 | Second eigenvector partitions the 26 into 6/20, 26/26 correct (100% purity), basin separation 9.01 Å vs crystallographic 9.21 Å. | Appendix B v2 values; PDB geometry. | [OBSERVED] / [DERIVED] / [UNVERIFIED] | partial | 9.21 Å is independently confirmed (9.21045 Å); 26/26 follows mechanically from the sign of the supplied v2 values; 9.01 Å is not independently checkable without the operator. |
| A05-C11 | 37, §8 | Separating the conformers is not the contribution; the integer multiplicity and multireference |c0|²≈0.5 are not obtainable from distance clustering. | Asserted contrast with clustering. | [INFERENCE] | overclaim | The operator is described (p. 31) as encoding physical relatedness between conformers. Near-zero multiplicity plus eigenvector partition is exactly what spectral clustering / Laplacian methods return. The |c0|² quantity may be additional, but the broad "distance clustering yields none of this" claim is not demonstrated. |
| A05-C12 | 37, §8 | Blind record |c0|²=0.5003; pathway record 0.5022; each isolated-fold control returns a single near-zero eigenvalue and |c0|²=1.000. | Appendix A/E tables. | [OBSERVED] / [UNVERIFIED] | partial | Values are recorded; independent computation is impossible without the operator. |
| A05-C13 | 37–38, §9 | The same fold switch is independently resolved as a ground-state problem; both routes return the same answer. | Assertion; Fig. 30; Appendix A. | [UNVERIFIED] | unverified | "Independent" means a second compiled operator, not an independent public reproduction. |
| A05-C14 | 38, §9 | The ground state is the least-strain structural description in the dimensionless operator; comparison is in the operator's units. | Definition/interpretation. | [OBSERVED] / [INFERENCE] | partial | Dimensional normalization is asserted, not specified numerically; the biological gloss is an analogy. |
| A05-C15 | 38, §9, Fig. 30 | Single-fold reference lies +10.850055 above ground; |E−E_oracle|=7.1×10⁻¹⁵; single-fold weight |cref|²≈4.07×10⁻⁷; multireference character is in the ground state. | Fig. 30 terminal values; Appendix A. | [OBSERVED] / [UNVERIFIED] | unverified | The oracle is not described. Displayed energies (−3.141009 and −13.991065) differ by 10.850056, not 10.850055 (1×10⁻⁶ rounding inconsistency). |
| A05-C16 | 38, Fig. 28 | 98 aligned Cα residues; 94.9% identity; whole-chain RMSD 9.21 Å; displacement distributed along the chain. | PDB 2QKE and 5JYT. | [DERIVED] / [OBSERVED] | supported | My Kabsch calculation over 98 common Cα atoms gives 9.21045 Å; 93/98 sequence identity = 94.9%. The per-residue plot is consistent with distributed displacement. |
| A05-C17 | 38–39, Figs. 28–30 | The figures show the blind spectra, basin partition, single-fold energy gap, and 7.1×10⁻¹⁵ oracle error. | Appendix A/B; internal records. | [OBSERVED] / [UNVERIFIED] | partial | Figure values match the appendix; the underlying operator and oracle remain unavailable. |
| A05-C18 | 39, §10 | AdK interconverts by rigid-body domain closure with a 7.1 Å excursion; the method must decline to call it a second fold. | Müller & Schulz [30], Müller et al. [31]; PDB. | [DERIVED] | supported | 4AKE vs 1AKE chain A whole-chain RMSD = 7.1307 Å. The all-Cα 7.13 Å value in Appendix A is supported. |
| A05-C19 | 39, §10 | Given 12 unlabeled chains, recovers the open–closed axis 12/12, grades a hinge, one basin with soft mode, |c0|²=1.000. | Appendix A/B; assertion. | [OBSERVED] / [UNVERIFIED] | partial | Six PDB structures × two chains = 12 chains; the open/closed labels are available. The 12/12 classification and |c0|² are not independently reproducible without the operator. |
| A05-C20 | 39, §10, Fig. 31 | Five-protein order parameter is monotone 6%<18%<21%<70%<73%; discrete signature fires on balanced KaiB; panel thresholds rigid<15%, hinge 15–50%, refold>50%. | Fig. 31; Appendix D Table 20. | [OBSERVED] / [UNVERIFIED] | unsupported | The values are tabulated but "contact turnover" is never defined anywhere in the paper or companions: no cutoff, atom type, alignment, pair denominator, or handling of missing residues. The thresholds are post hoc and the paper appropriately calls them a panel ordering, not a law, but the measure itself is not reproducible. |
| A05-C21 | 39, §10 | A single-structure predictor has no output on which such a ranking could be expressed. | Conceptual argument. | [INFERENCE] | partial | For pairwise contact turnover between two ensembles, yes; a predictor could be run on multiple sequences or report disorder/confidence, but it would not output this specific ranking. Wording should remain narrow. |
| A05-C22 | 39–40, §10 | "AlphaFold 2 can give is a point where the truth is a set"; the higher-order result attacks the representable function space. | Chakravarty & Porter [25] for fold-switch failure; no new AF comparison. | [OBSERVED] / [INFERENCE] | partial | [25] documents AF2 failure on fold switching; the paper does not run a side-by-side comparison. Table 13's "not an AlphaFold run" is appropriately honest. See A05-F09. |
| A05-C23 | 40, §10 | GB1 higher-order interaction structure is executed through governed quantum computation on QPU hardware; reproduced prediction scores quantify the advantage. | Assertion; companion chemistry anchor; no GB1 hardware row. | [UNVERIFIED] | unsupported | No per-workload GB1 QPU record appears in Table 12 or §5; Table 12 explicitly says GB1 is not itemized. The prediction R² is acknowledged to be a separate software evaluation. |
| A05-C24 | 40–41, §11, Def. 1 | q-ary ANOVA decomposition; orthogonal subspaces; V_k is the order-≤k class; Var_>k is the variance above order k. | Standard functional ANOVA theorem. | [OBSERVED] / [DERIVED] | supported | Standard and correctly stated. |
| A05-C25 | 40, §11 | "No two-at-a-time model can [capture three-or-more-way interactions], however large." | Plain-language statement of the bound. | [INFERENCE] | partial | True for the stated additive/polynomial class under the uniform measure; not for arbitrary neural networks or nonlinear transforms of pairwise scores. The paper later supplies that restriction (p. 41), so the plain-language sentence is overbroad in isolation. |
| A05-C26 | 41, §11, Thm. 1 & Cor. 1 | For every g ∈ V_k, R²(g)≤1−Var_>k/Var(f); equality iff g=P_{V_k}f; bound depends only on f and k, not model capacity or training. | Proof by orthogonal decomposition. | [DERIVED] | supported | The theorem and proof are correct under the stated uniform-measure inner product and V_k definition. |
| A05-C27 | 41, §11 | The theorem applies directly to DCA/Potts models, "whose predictors are order-two by construction"; nonlinear transformations are excluded. | Qualification in following paragraph. | [INFERENCE] | partial | Valid only if the predictor's final output is a linear/additive pairwise functional under the same distribution. DCA/Potts scores are frequently transformed (logistic, probability, rank, normalized energy), so the caveat is essential. |
| A05-C28 | 41, §11 | Full 20⁴ grid filled with mean at 10,639 missing entries; order 1–4 fractions 0.185603, 0.429308, 0.308366, 0.076723; order ≥3 share 0.385089; exact pairwise projection ceiling 0.614911≈0.615. | Wu et al. [35] dataset; orthogonal transform. | [DERIVED] | supported | I reproduced all four fractions exactly on the mean-completed grid (sum = 1); 10,639 missing entries confirmed. The bound is exact for the completed grid, not the unmeasured landscape. |
| A05-C29 | 41–42, §11, Table 9 | 80/20 held-out split: additive 0.1994, pairwise 0.6143, order-≤3 0.8835; gain 0.2692; residual-error reduction ~70%; −0.0007 vs ceiling 0.615. | Measured variants; unspecified fitting protocol. | [UNVERIFIED] / [DERIVED] | partial | Arithmetic is correct: 0.8835−0.6143=0.2692; (0.3857−0.1165)/0.3857≈69.8%. The split seed, feature basis, regularization and optimization are not published; exact scores are not independently reproducible. |
| A05-C30 | 42, §11 | Box–Cox analysis at λ*=−0.5: order ≥3 is 0.260687 of total variance and 0.494138 of non-additive variance. | Appendix C Table 17; unspecified transformation. | [OBSERVED] / [DERIVED] | unverified | Internal ratios are arithmetically consistent (0.116495+0.144191=0.260686; divided by 0.527558≈0.49414), but 29,477 of the 149,361 fitness values are exactly zero, where raw Box–Cox with λ=−0.5 is undefined. No offset/shift/filtering convention is stated. |
| A05-C31 | 42, §11.1 | Projection identity; optimal pairwise fit still omits higher-order variance; 0.6143 and 0.615 use different measures, so their difference is not an exact estimate of training error. | Logical explanation. | [OBSERVED] / [DERIVED] | supported | Correct and appropriately cautious. |
| A05-C32 | 42, §11.1 | Number of order-k terms is C(L,k)(q−1)ᵏ; increasing order changes both representable object and computational demand. | Counting argument. | [DERIVED] | supported | Correct for full-grid ANOVA; the displayed PDF text may typeset the binomial coefficient tightly. |
| A05-C33 | 42–43, Fig. 33 | Seven complete landscapes: higher-order share ranges 34–86%, median 66%, mean 63%; individual values 72.0, 53.1, 65.8, 59.4, 85.9, 68.4, 33.9%. | Fig. 33; cited landscapes [34, 28]. | [OBSERVED] / [UNVERIFIED] | partial | The seven displayed values have median 65.8% and mean ~62.6%, consistent with the text. Underlying raw landscapes were not independently re-decomposed in this slice. |
| A05-C34 | 42–43, §12 | Constructed fold determined by cooperative couplings up to fourth order; exact ground energy −7.0000000000 vs exact minimum −7.0000000000 (|ΔE|=0); unique basin gap +0.60; 100% vs 0% recovery of decisive 3-/4-body contacts. | Assertion; no model definition, lattice, alphabet, couplings or baseline implementation. | [UNVERIFIED] | unverified | The "0% vs 100%" comparison is partly definitional: an order-2 additive class cannot contain 3-/4-body couplings. The synthetic model is not publicly specified, so 100% recovery is not testable. |
| A05-C35 | 44, §12 | Relative full-order state vs pairwise representation grows as 2^N/N²: 2.6×10² at N=16, 4.5×10¹⁵ at N=64, 2.1×10³⁴ at N=128; "the gap is unbounded in system size." | Arithmetic; dimension argument. | [DERIVED] | overclaim | The arithmetic is correct for 2^N/N², but it counts full Boolean function-space size divided by quadratic parameter count, not an approximation gap or a performance difference. The same section's synthetic fold only has up to fourth-order couplings, whose count relative to pairwise terms scales as O(N²), not 2^N/N². See A05-F02. |
| A05-C36 | 44, §12 | "It inverts": target fold -> same construction synthesizes couplings and returns exact target as ground state; no separate model trained; same physical object run backward. | Assertion; proprietary construction. | [UNVERIFIED] | unverified | No public inversion algorithm, coupling model, or success criterion. |
| A05-C37 | 44, §12 | Summary: pairwise class captures none once order exceeds two; governed computation captures all exactly; deficit widens without bound. | Summary of §11/§12. | [INFERENCE] | overclaim | "Captures none" is true only for the constructed 3-/4-body terms and the restricted class; pairwise models can still approximate many functions with nonzero R². "Widens without bound" is not demonstrated for predictive error or energy. |
| A05-C38 | 44, §13, Fig. 34 | Inverse solution over committed order-≤3 GB1 landscape returns FWAA, measured 8.762× WT VDGV; pairwise fit does not identify it; retrospective test over measured variants. | Wu et al. [35] data. | [DERIVED] / [UNVERIFIED] | partial | FWAA is the measured global maximum (8.7619657; WT 1.0; next-best FYAA 8.0452), so 8.762× is correct. My independent pairwise OLS fit also fails to identify FWAA (predicted top WWCA), consistent with the paper. However the order-≤3 fit and optimization procedure are not specified, and it is not stated whether FWAA was excluded from fitting. |
| A05-C39 | 44, Fig. 34 | The "measured optimum" FWAA was returned by inverse design; connector is schematic, endpoints are measured fitness values. | Figure caption; assertion. | [OBSERVED] / [UNVERIFIED] | partial | The endpoint values are verified; the claim that the model returned FWAA, and whether this was out-of-sample, is not independently testable. See A05-F03. |
| A05-C40 | 45, Table 10 | Operation-by-operation capabilities: state organization, motion, interaction order, scientific continuation, design, numerical commitment, execution. | Table; qualitative comparison. | [INFERENCE] | partial | The table compares distinct tasks and inputs (its caption acknowledges this). Most entries restate results unverified elsewhere; the "Design" row and "Execution" row inherit the limitations of A05-F01/F03. |
| A05-C41 | 45–46, §14.1 | Seed IQ requires no pretrained neural network and no separate retraining cycle; purpose-specific agents update world models; quantum compute is used when the exact object exceeds classical reach. | Architectural and resource assertion. | [UNVERIFIED] | unverified | No implementation record; "no GPU fleet" and "classical cost negligible" are separately overstrong. |
| A05-C42 | 45–47, Table 11 | AlphaFold training schedule: 256 A100 GPUs × (10+3+5+2) days ≈ 122,880 A100 GPU-hours; AF3 inference 62–2,547 A100-seconds; AF2 A100 4.9–18,824 s; MSA/data adds hours; OpenFold ~50,000 A100h; AF2 33,792 TPUv3 core-hours. | Abramson et al. [5]; DeepMind docs [41–43]; Mirdita et al. [22]. | [OBSERVED] / [DERIVED] | partial | Training and inference numbers and arithmetic check out (256×20×24=122,880; 62 s=1.03 min; 2,547 s=42.45 min). The claim that MSA/feature preparation "commonly takes several hours" is selectively supported by [22]: that paper's own CASP14 comparison gives ColabFold/MMseqs2 MSA ≈18–20 min per target, while the older AlphaFold-Colab pipeline took ~17–68 h. It is not a general current-hour lower bound. |
| A05-C43 | 46–47, §14.1 | The cost of governed computation is QPU time; Seed IQ classical cost is negligible—no pretraining, no retraining, no GPU fleet—and QPU-time alone matters; energy negligible. | Assertion. | [INFERENCE] | overclaim | No measurements of Seed IQ's classical orchestration, compilation, agent inference, or energy are given. The comparison selects AlphaFold's recurring costs while eliding Seed IQ's own run-time compute and GB1 fitting costs. |
| A05-C44 | 47, Table 12 | Companion anchor: 21 QWC lanes, 68–84 QPU-seconds, 1,476 T injections; scaling each workload by lane count gives 1,587–1,960 QPU-seconds over six biological workloads; $2,539–$3,136 at $1.60/QPU-s; physical-QPU execution account on NISQ hardware; GB1 not itemized. | Companion [1] BeH2 anchor; linear scaling. | [DERIVED] / [UNVERIFIED] | overclaim | Scaling arithmetic reproduces Table 12 exactly (anchor 1,476/21≈70.29 T injections/lane; 68/21–84/21 QPU-s/lane). But no biological workload was metered; no shot counts, circuit depth, gate count, backend, calibration or run IDs are given. A linear lane-count scaling of T injections and QPU seconds is an assumption, not a measurement, and Table 12 itself calls the time scaled. No GB1 row/time. See A05-F01. |
| A05-C45 | 48, §15, Fig. 36, Table 13 | Every result is scored against withheld ground truth; each row a separate committed proof; every eigenpair internally exact; 26/26, 12/12, 6/6, 20/20 assignments. | Internal records; Appendices A/B. | [OBSERVED] / [UNVERIFIED] | partial | Label counts and appendices are internally consistent. "Every eigenpair internally exact" and "own committed proof" are self-certified, not public evidence. The table itself notes inverse design is retrospective, not an independent withheld label. |
| A05-C46 | 49, Table 14 | Committed objects and invariants: doublet 0.5003; E0 −13.991065; AdK single near-zero/1.000; severity monotone; GB1 0.385 exact. | Tables 15, 17, 20; Appendix. | [OBSERVED] / [DERIVED] | partial | GB1 0.385 exact for the mean-completed grid; E0 and spectra unverified. "Severity family internally exact" is not meaningful absent the order-parameter definition. |
| A05-C47a | 49, §16(1) | Structural inputs: KaiB 2QKE + 20 5JYT models; AdK 4AKE, 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK; severity adds 1D3Z, 2LCL, 1J9O, 2JP1. | PDB records. | [OBSERVED] | supported | Files and counts match. 1D3Z has 10 NMR models; 2LCL and 2JP1 have 20 each; 1J9O has no multi-model record. Exact chain/model selection for the operator is not specified. |
| A05-C47b | 49, §16(2) | Conformer labels were withheld during organization, then used for scoring; each KaiB fold was a one-basin control. | Procedure statement. | [UNVERIFIED] | unverified | Cannot verify blind-holdout timing from the publication. |
| A05-C47c | 49, §16(3) | Full 20⁴ GB1 grid uses observed mean at 10,639 unmeasured entries; orthogonal decomposition under uniform measure. | Data/method. | [DERIVED] | supported | Reproduced exactly on the stated completed grid. |
| A05-C47d | 49, §16(4) | Additive, pairwise, order-≤3 predictors use an 80/20 split; test R² distinct from full-grid projection bound. | Protocol statement. | [UNVERIFIED] | partial | Correct distinction; split seed/list and fitted-model specification are absent. |
| A05-C47e | 49, §16(5) | Independent ground-state oracle supplies 7.1×10⁻¹⁵ error; repeatability vs correctness distinction. | Assertion. | [UNVERIFIED] | unverified | No oracle implementation, identity, or verification record. |
| A05-C47f | 49, §16(6) | Original physical-QPU primitive/composition records cited in §5; GB1 executed on QPU hardware; public results/inputs/definitions permit independent numerical comparison. | §5; companion [1]; Tables 11–12. | [UNVERIFIED] | overclaim | §5's physical records are the BeH2 companion and primitive-level results, not the biological workloads; Table 12 is anchor-scaled. GB1 has no QPU row. The public inputs do not include the operators, splits or oracle, so "permit independent numerical comparison" holds only externally (PDB/GB1 arithmetic), not for the committed spectral values. |
| A05-C47g | 49, §17 opening | Seed IQ was handed 26 unlabelled conformers and returned "two" folds. | Duplicate of §8. | [UNVERIFIED] | unverified | Same evidence gap as A05-C09/C10. |

---

## 3. Candidate validated findings

### A05-F01 — **Major** — Biological QPU execution is asserted, but the resource account is a lane-scaled chemistry estimate, not per-workload execution evidence

**Location:** pp. 42, 47–49; §10, §14.1, Table 12, §15, §16(6); Table 8 (context).

**Exact claims:**
- "This computation is executed through governed quantum computation on QPU hardware." (p. 40/42)
- "The biological execution account uses a companion-campaign anchor of 21 QWC lanes, 68–84 aggregate QPU-seconds and 1,476 T injections, measured on superconducting NISQ hardware. Scaling that anchor by each compiled workload's lane count gives Table 12." (p. 47)
- Table 12 title: "Physical-QPU execution account for the six biological workloads, on superconducting NISQ hardware."
- "GB1 is executed through governed quantum computation on superconducting NISQ QPU hardware and is not itemised as a separate row here." (p. 47)
- "the scaling concerns resource accounting only — not whether the computation is quantum, which it is" (p. 47).

**Problem:** The only cited physical anchor is the companion BeH2 transition-state chemistry run on IBM Heron (21 QWC lanes, 1,474–1,478 T injections, 68–84 QPU-s, 21,504 shots, 6-qubit register). The paper does not report a single biological QPU execution record: no backend, calibration, shot count, circuit depth, qubit layout, lane term count, or run identifier for KaiB, AdK, lymphotactin, the severity panel, or GB1. Table 12's per-workload QPU seconds and T injections are *defined* by linear lane-count scaling, and Table 12 itself says it is "scaled from the measured anchor rather than metered separately per workload." A linear relation between QWC lane count and QPU time/T injections is not measured across these workloads; T-injection counts depend on non-Clifford content, not merely on number of QWC groups. The anchor workload is a 6-qubit chemistry register; the biological workloads have 3–6 compact qubits and different operators. Therefore the "physical-QPU execution account" label and the statements that these results were executed on QPU hardware are unsupported as public evidence. The GB1 decomposition and inverse-design test—headline results—have no QPU row or resource record at all.

**Evidence:**
- Main Table 12 and §14.1 explicitly say "scaled from the measured anchor" (p. 47).
- Companion BeH2 record: 6-qubit chemistry register, 21 QWC lanes, 21,504 shots, 1,474–1,478 T-injections, 68–84 s QPU on IBM Boston/Kingston Heron (companion [1], §12.8 and campaign summary).
- No main-paper or companion text found with a biological QPU run identifier; only repeated assertion.
- Table 12 arithmetic follows the anchor exactly: per lane, 68/21=3.238 QPU-s to 84/21=4.0 QPU-s, and 1,476/21=70.2857 T-injections; multiplying by 42, 70, 13, 308, 5, 52 gives the printed rows.

**Severity/confidence:** **Major**, high confidence in the evidence gap. This does not prove the calculations were not run on hardware, but it means the public record does not support the claim beyond assertion; at minimum, the tables overstate "measured" execution.

**Counterargument/uncertainty:** The authors openly say the resource scaling is not a hardware measurement and invoke the proprietary disclosure boundary. The companion does establish that the primitive engine ran on Heron for BeH2. But that does not evidence that these protein/GB1 operators were executed on a QPU, and the paper's stronger wording ("physical-QPU execution account", "which it is") goes beyond its own caveat.

---

### A05-F02 — **Major** — The "unbounded pairwise gap" 2^N/N² is a full-function-space counting ratio, not a measured prediction/energy gap, and is mismatched to the fourth-order synthetic fold

**Location:** p. 42–44, §12.

**Exact claim:**
- "The gap is unbounded in system size. The full-order state a governed register holds, relative to a pairwise (order-two) representation, grows as 2^N/N²: 2.6×10² at N=16, 4.5×10¹⁵ at N=64, 2.1×10³⁴ at N=128. At protein and genome scale the pairwise map is not behind by a constant factor—it is unboundedly behind."
- The same section constructs "a fold whose native state is determined by cooperative couplings up to fourth order."

**Problem:** The arithmetic is correct for 2^N/N², but the quantity is the ratio of the size of the full binary function space (2^N states) to a quadratic polynomial class (order N²), not a gap in approximation error, prediction, or energy. The constructed example contains only up to fourth-order cooperative couplings, so for that model the number of relevant interactions grows like N⁴ (or N⁴ relative to pairwise N², an O(N²) ratio)—not 2^N/N². A polynomial order-2 model can still correlate strongly with a function containing higher-order terms (as the GB1 R²=0.6143 shows for order≥3 variance 38.5%), so "captures none" is not a general property; it is true only for the specifically constructed pure 3-/4-body terms. No actual system-size scaling of an error gap, energy gap, or runtime is measured.

**Evidence:**
- The section explicitly constructs a fourth-order fold (p. 42) and then computes 2^N/N² (p. 44), which is the size of all Boolean functions, not the constructed family.
- For L sites with q=20, the number of order-k terms is C(L,k)(q−1)^k; for k≤2 this is O(L²), for k≤4 it is O(L⁴), and the full space is q^L. The paper's own counting formula (p. 42) demonstrates the distinction.
- GB1's measured order≥3 variance share 0.385 and the nonzero pairwise held-out R² 0.6143 contradict any general claim that pairwise representations recover "none" of higher-order landscapes; only the constructed pure high-order terms have zero pairwise content.

**Severity/confidence:** **Major**, high confidence. The bullet is a load-bearing part of the "unbounded gap" claim.

**Counterargument/uncertainty:** The authors may intend the ratio as an illustration of representational capacity, not a claim about predictive error. But the text says "the gap" and "unboundedly behind," and the GB1/synthetic results are offered as evidence for a scientific deficit. If reframed as "the space of arbitrary full-order landscapes grows exponentially while pairwise terms grow quadratically," the arithmetic would be fine but would not support a claim about the fourth-order constructed model or about practical approximation gaps.

---

### A05-F03 — **Medium** — The FWAA inverse-design result is a retrospective in-sample maximum with no demonstrated holdout, weakening "inverse design" and independence claims

**Location:** pp. 43–44 §13, Fig. 34; p. 48 Table 13.

**Exact claim:**
- "Solving the inverse problem over the committed order-≤ 3 GB1 landscape returns FWAA, whose measured binding fitness is 8.762× that of wild-type VDGV."
- "The reported pairwise fit does not identify this optimum."
- "The result is a retrospective design test over measured variants: the higher-order object locates the experimentally measured maximum, and the observed activity supplies its independent score."

**Problem:** FWAA is the global maximum in the public data (verified: 8.76196565571; WT=1.0; next-best FYAA 8.04515). The "design" is a maximization over an order-≤3 model fitted to a landscape in which 93.35% of all 160,000 variants are measured. The paper does not state which 80% training split was used for the inverse-design model, whether FWAA was excluded from that fit, or whether any prediction was made for an unmeasured sequence. If FWAA was in the training set—its 80% membership is unspecified—returning it is an in-sample training max, not an inverse-design success. Even if it was held out, a 4-site, 29,679-parameter order-≤3 model on 119k training points can be evaluated on all 160k sequences and its maximum is a routine retrospective exercise. The paper's caveat that no unmeasured activity is assigned is appropriate, but "returned by inverse design" and "locates the experimental maximum" should be qualified as an in-sample/retrospective fit outcome until a held-out protocol is specified.

**Evidence:**
- Public GS1 data check: 149,361 rows; FWAA fitness 8.76196565571; wild type VDGV = 1.0; global top ten have FWAA first.
- The paper's own §13 says "retrospective design test over measured variants"; it does not deny training use of FWAA, but it also does not say FWAA was held out.
- The claim "pairwise fit does not identify this optimum" is supported by my independent pairwise OLS check: full-data fit predicted top WWCA (predicted 3.632), FWAA rank ~143; four random 80/20 splits also predicted WWCA at the top, FWAA rank 140–209. So the *negative* pairwise claim is credible. The issue is the positive physical claim and the non-independence of the design demonstration.
- No model specification (features, regularization, optimization, split seed) is provided in §13 or Appendix C.

**Severity/confidence:** **Medium**, high confidence in the gap; not an accusation that FWAA is not the maximum.

**Counterargument/uncertainty:** The measured fitness is an independent endpoint, and if the order-≤3 model was fit on an 80% split excluding FWAA, the result could be a legitimate held-out design test. Because the authors explicitly call it "retrospective", a reader may not treat it as prospective. The finding is about missing methodological evidence, not a proven false result.

---

### A05-F04 — **Medium** — The "protein-agnostic" contact-turnover order parameter has no operational definition; the five-protein thresholds are post hoc and not independently reproducible

**Location:** p. 39 §10, Fig. 31; p. 48 Table 13; p. 49 §16(1); Appendix D Table 20.

**Exact claim:**
- "The same order parameter that reads approximately 0.5 on KaiB reads 1.000 here, and the underlying contact turnover separates the two regimes cleanly."
- "the order parameter is monotone across five proteins ... 6% < 18% < 21% < 70% < 73%."
- "Across this five-protein panel the order parameter separates the three regimes at approximately rigid below 15%, hinge between 15% and 50%, and refold above 50%."
- Table 14: "Severity family (five proteins) — monotone order parameter — internally exact."

**Problem:** "Contact turnover" is never defined anywhere in the main paper or companions: there is no contact cutoff (e.g., Cα/Cβ/8 Å), no alignment rule, no denominator (union or initial contacts), no treatment of missing residues/models, and no statement of which chains/models enter each value. Different reasonable definitions would produce different percentages. The monotone ordering 6<18<21<70<73 is therefore a table of unlabeled outputs, not an independently checked measurement. The 15%/50% thresholds are chosen after observing five values and are explicitly panel-specific; the paper acknowledges this, which is good, but the parameter name "contact turnover" still suggests a defined metric. Table 14's "internally exact" verification cannot substitute for a public definition. The five-protein panel also has only one open AdK structure family, and the control/ensemble choices are not described.

**Evidence:**
- Full-text search of the main paper and companion files found no definition of contact turnover outside the values in the text/tables.
- Difference in treatment of proteins: KiaB and lymphotactin use PDB NMA models, AdK uses six crystal structures × 2 chains, ubiquitin uses 1D3Z (10 NMR models), RfaH uses 2LCL (20 models), lymphotactin uses 1J9O/2JP1; the number of models/chains used is not stated in §16(1).
- Since the definition is absent, the reported values cannot be recomputed from the public PDBs.

**Severity/confidence:** **Medium**, high confidence in the definition gap. It weakens a secondary generalization claim but does not affect the KaiB broad structural result.

**Counterargument/uncertainty:** The metric may be defined in an inaccessible internal protocol, and the paper explicitly warns that its thresholds are not a general law. If "contact turnover" is standard terminology in structural biology, a reader might infer a contact-map Jaccard difference; however the term is ambiguous enough that the numerical values cannot be verified without the operator's definition.

---

### A05-F05 — **Medium** — Held-out GB1 scores and the Box–Cox analysis lack reproducible model/split specifications; the Box–Cox transform is undefined at zero fitness

**Location:** pp. 41–42 §11, Table 9; p. 49 §16(4); Appendix C Table 17.

**Exact claims:**
- "On its 80/20 split, the additive model reaches R²=0.1994, the pairwise model reaches 0.6143, and the order-≤3 model reaches 0.8835."
- "At λ*=−0.5, orders three and four carry 0.260687 of total variance, or 0.494138 of non-additive interaction variance."
- "The public results, inputs and definitions permit independent numerical comparison."

**Problem:** The GB1 source CSV is public, but the paper does not provide the actual 80/20 split instance, random seed, feature construction, regularization or optimizer for any of the three models. The dataset's bundled `sampled` column is not a full 80/20 split (only ~8,733 rows have labels), so a reader cannot recreate the paper's split. My independent OLS fits gave pairwise test R² 0.585–0.609 across random 80/20 seeds, versus the paper's 0.6143, showing that the exact score depends on the undisclosed split/model recipe. The qualitative gain is large and robust; the exact four-decimal numbers are not independently reproducible. Separately, the Box–Cox λ=−0.5 analysis cannot be applied to the raw fitness scale because 29,477/149,361 values are exactly 0; no additive shift, filtering rule, or alternative transformation is stated. The reported Box–Cox values are internally consistent as a variance ratio, but not reproducible from the public data as specified.

**Evidence:**
- CSV inspection: 149,361 rows; 29,477 Fitness values equal to 0.0; column `sampled` has nonempty entries for only 8,733 rows, not a full 80/20 train/test mask.
- GB1 ANOVA decomposition (mean-completed grid) reproduces exactly, so the underlying data are the same; the missing piece is the fitting protocol.
- `Box–Cox` with λ=−0.5 is undefined at x=0 (and would be −∞ under the naive formula), so an offset/filter convention is necessary.
- The paper's Table 19 shows a different 80% run with pairwise 0.6074 and order-≤3 0.8779, illustrating split-dependent variation.

**Severity/confidence:** **Medium**, high confidence. The core qualitative conclusion is likely robust; the exact numbers and Box–Cox result are not standards-compliant as reported.

**Counterargument/uncertainty:** Four-decimal R² reproducibility is usually not required for a paper; one could accept the headline result as an existence demonstration. But the paper explicitly claims public definitions permit independent numerical comparison, and the Box–Cox zero problem is a concrete undefined operation, not merely a missing seed. If the authors used a published offset Box–Cox convention, it is not disclosed.

---

### A05-F06 — **Medium** — "Exact" full-grid ANOVA is exact only for the mean-imputed grid; the appendix's "floor" claim about high-order variance is false in general

**Location:** pp. 41–42 §11; p. 49 §16(3); Appendix C (p. 59–61).

**Exact claims:**
- "mean completion of the 10,639 unmeasured entries supplies the full 20⁴ grid required by the orthogonal transform ... the exact pairwise projection ceiling for this completed grid is ... 0.614911."
- "The 6.65% of unmeasured cells are mean-filled and carry zero interaction variance, so they can only lower the measured higher-order share, never inflate it; the reported share is a floor." (appendix, p. 59)

**Problem:** The decomposition is mathematically exact for the completed 160,000-entry grid, but that grid is not the measured landscape. The unmeasured entries may carry arbitrary low- or high-order variance; mean filling cannot support a directional claim. The appendix's statement that mean-filled cells "can only lower" the higher-order share is false in general: missing entries can increase or decrease the fraction, and the ANOVA sums of squares are ratios in which both numerator and denominator depend on the imputation. Empirically, replacing the 10,639 missing cells in the public GB1 grid with random draws from the observed fitness distribution changed the order≥3 share from 0.3851 to ~0.4255, i.e., increased it; filling with constants 0.0 or 1.0 changed it to ~0.3838 and ~0.3611. Thus the reported 38.5% is not a universal floor; it is a value conditional on the mean-fill convention. The paper does transparently state the completion convention in the main text, which mitigates the overstated "exact" reading, but the appendix "floor" sentence goes beyond the evidence.

**Evidence:**
- Reproduced all four fractions exactly on mean-filled grid (0.185603, 0.429308, 0.308366, 0.076723).
- Sensitivity check: random imputation from observed values yields order≥3 share ≈0.425–0.426; constant fills yield 0.361–0.384. See scratch calculation (this audit).
- The missingness is 10,639/160,000 = 6.65%, so the imputation is not negligible even if modest.

**Severity/confidence:** **Medium**, high confidence in the logical flaw; the choice of mean fill is transparent in the main text and should not be treated as a hidden manipulation.

**Counterargument/uncertainty:** The main text already says "These fractions describe the completed dataset under a uniform measure; the completion convention is part of the reported result," so the main result is properly qualified. The finding is mainly against the appendix's floor claim and against calling the quantity "exact ... not estimated" without qualification.

---

### A05-F07 — **Medium** — The claim that "distance-based clustering yields none of this" is not demonstrated and is in tension with the described operator

**Location:** pp. 37, 39; §8/§10; p. 31 context.

**Exact claim:**
- "the contribution is that the number of required states is returned as the integer multiplicity of the near-zero spectrum, and that the ground state is shown to be multireference (|c0|²≈0.5) — neither of which a distance-based clustering of the coordinates yields."

**Problem:** The paper describes the operator as one "whose elements encode physical relatedness between conformers across interaction ranges" (p. 31). A distance/kernel matrix followed by its lowest eigenvectors is precisely spectral clustering / Laplacian eigenmap; the near-zero eigenvalue multiplicity returns the number of connected basins, and the second eigenvector gives the 6/20 split. This is an elementary property of spectral clustering, not a distinct output type. The *multireference weight* |c0|²=0.5 may go beyond ordinary clustering (although it is not visible outside the withheld operator), but the basin count itself is not evidence of a new capability. Without an explicit operator construction and comparison to a standard spectral clustering baseline, the contrast is unsupported. The paper itself acknowledges that "separating the conformers is not itself the contribution"; the criticism applies to the multiplicity claim as well.

**Evidence:**
- Page 31 characterizes the operator's elements as physical relatedness between conformers; a Laplacian/affinity matrix naturally has near-zero multiplicity equal to connected components and a Fiedler vector that sorts them.
- Appendix Table 16 shows that the partition is simply the sign/magnitude of a single eigenvector, exactly what spectral clustering outputs.
- No baseline comparison (e.g., distance-threshold clustering with similar resolution, Laplacian eigenmap, or kernel k-means) is provided.

**Severity/confidence:** **Medium**, moderate confidence. It is an interpretation/measurement-validity issue rather than a proven arithmetic error.

**Counterargument/uncertainty:** Standard clustering does not supply a Z2 multireference amplitude or the exact spectral gap; the paper may mean those additional quantities. If the operator is structurally not a Laplacian/graph kernel, the comparison could be fair; the public description is too sparse to tell. Keep the finding framed as "not demonstrated."

---

### A05-F08 — **Medium** — The efficiency/resource narrative overclaims negligible classical cost and compares non-matched lifecycles

**Location:** pp. 45–48 §14.1, Tables 11–12, Fig. 35.

**Exact claims:**
- "Seed IQ's classical execution cost is negligible — no pretraining, no retraining cycle, no GPU fleet — and a governed run draws negligible energy; the one cost that matters is QPU-time."
- "Its published AlphaFold 3 schedule uses 256 A100 GPUs ... ≈122,880 A100 GPU-hours."
- Table 11 lists "Seed IQ quantum execution (GFTQC) 1,587–1,960 QPU-seconds" without the "scaled" caveat in the table itself.
- "the MSA and feature-preparation stage alone commonly takes several hours per target [22]."

**Problem:** The paper has no measurements of Seed IQ's classical-side cost: compilation, precipitation of operators, agent inference, data handling, I/O, or energy. It estimates biological QPU time from a chemistry anchor (A05-F01) and omits GB1's fit/optimization cost. The comparison to AlphaFold's full training schedule is conceptually acknowledged as "not a matched speedup ratio," which is good, but the prose still argues a "two-level efficiency" and uses unverified "negligible" claims. The AlphaFold training/inference arithmetic and the external AF3 schedule are verified; the overstatement is in the framing and in the undefined MSA-time generalization. The cited ColabFold paper [22] reports its own MSA generation at ~18–20 min for the benchmark targets and explicitly contrasts it with the older hours-to-days AlphaFold pipeline; "commonly takes several hours" is not a safe current statement.

**Evidence:**
- Public AF3 schedule verification: 256 A100 GPUs × 20 days = 122,880 GPU-hours; per-inference timing 62–2,547 s verified.
- No classical cost data are given for Seed IQ; Table 11 contains only QPU seconds and AF training/inference costs.
- Table 12 is explicitly scaled from the BeH2 anchor; Table 11 omits that qualifier.
- Mirdita et al. [22] MSA timing evidence as summarized above; the main paper's citation does not establish "several hours" as the common baseline for current pipelines.

**Severity/confidence:** **Medium**, high confidence. This is not a claim that the resource estimates are false; they are model-based and transparent in §14.1, but the surrounding efficiency language outruns the evidence.

**Counterargument/uncertainty:** The paper's §14.1 explicitly states the workloads are distinct and not a matched speedup; "negligible classical cost" could be a qualitative impression from an internal system whose details are proprietary. The finding should be read as a request to narrow the public wording, not as a numerical refutation.

---

### A05-F09 — **Minor** — AlphaFold comparison is a literature-based capability contrast, not a new benchmark, and the prose overstates it in places

**Location:** p. 39 §10; p. 45 Table 10; p. 48 Table 13.

**Exact claim:**
- "The three results just reported defeat a closure of the output type: the answer AlphaFold 2 can give is a point where the truth is a set."

**Problem:** The only supporting citation is [25] (Chakravarty & Porter 2022) showing AlphaFold2 fails to predict protein fold switching. No new AlphaFold comparison is run, and Table 13 correctly says "not an AlphaFold run." The claim is true as a qualitative statement about single-structure predictors and supported for the specific fold-switch literature, but "defeats a closure" and Table 10's side-by-side capabilities can read as an empirical comparison of systems. The paper does not report AF2/AF3 predictions on KaiB, AdK, the severity panel or GB1. The claim should stay a capability classification anchored in the known failure literature, not a new result.

**Severity/confidence:** **Minor**, high confidence; this is a framing issue, not a false claim.

**Counterargument/uncertainty:** The paper's "not an AlphaFold run" note in Table 13 is an unusually clear disclaimer; the abstract-style rhetoric is not necessarily intended as a benchmark report. Also fold-switching failure of AF2 is well supported in the literature.

---

### A05-F10 — **Minor** — Internal numeric/typographic slips

**Location:** p. 38 Fig. 30; p. 47 Table 12; p. 38 Fig. 28 vs Appendix A Table 15; p. 42 Table 9.

1. **Ground-state gap rounding.** Displayed energies −3.141009 and −13.991065 imply a difference of 10.850056, while the text and figure use +10.850055. A 1×10⁻⁶ difference is likely hidden-value rounding but the displayed terminal numbers are inconsistent.
2. **KaiB residue count.** Fig. 28 says "98 aligned Cα residues" (correct for the 2QKE chain A/5JYT common 98), while Appendix A Table 15's caption says "KaiB: 94 residues." The PDB chain A is 98 residues; this is a typographic error.
3. **Table 12 row-total inconsistency.** The rounded lower-bound QPU values in the six rows sum to 1,586, while the total prints 1,587; the row "KaiB + KaiC" shows 227 s yet its cost $362.67 will not equal 227×$1.60=$363.20. The values are generated from unrounded lane scaling (70×68/21=226.67 s), so the table should either use unrounded values or explain the rounding. Not substantive.
4. **Table 9 ceiling difference.** The table says -0.0007 vs the *rounded* 0.615 ceiling; using the exact 0.614911 gives -0.000611. The footnote identifies the ceiling as rounded, so this is acceptable but can confuse readers.

**Severity/confidence:** **Minor**, high confidence; these are arithmetic/typography slips, not load-bearing errors.

---

## 4. Validated non-errors

These checks did not produce findings and should prevent later re-flagging:

1. **Theorem 1 and its proof are mathematically valid** in the stated class of additive ANOVA functions under the uniform measure. The proof's orthogonality and equality condition are correct. The explicit caveat about nonlinear transformations of pairwise scores is appropriate (though the plain-language sentence is loose).
2. **GB1 ANOVA fractions are exactly reproduced** from the public CSV with the stated mean completion:
   - order 1 = 0.185603096; order 2 = 0.429307555; order 3 = 0.308365997; order 4 = 0.076723352;
   - order≥3 = 0.38508935; pairwise projection ceiling = 1−0.38508935 = 0.61491065 ≈ 0.614911.
   - 149,361 measured + 10,639 missing = 160,000 = 20⁴; missing share = 6.6494%.
3. **GB1 held-out arithmetic** is correct: 0.8835−0.6143=0.2692; residual reduction (0.3857−0.1165)/0.3857≈69.8%; order≤3 vs pairwise gap headline is internally consistent.
4. **GB1 maxima and wild type:** FWAA = 8.76196565571; VDGV = 1.0; 8.762× WT is correct; FWAA is the unique global maximum in the measured data (next FYAA 8.04515).
5. **Pairwise comparator failure to identify FWAA is consistent with my independent check.** A full-data OLS pairwise model on the 20^4 grid predicts WWCA at the top (3.63) and ranks FWAA ~143; multiple random 80/20 splits behave similarly. Thus the paper's negative claim about the pairwise fit is plausible/supported, even though its exact fitted model is unspecified.
6. **KaiB PDB geometry:** 2QKE has six chains and 5JYT has 20 models; 98 common Cα atoms; sequence identity 93/98 = 94.9%; whole-chain Kabsch RMSD = 9.21045 Å, matching 9.21 Å.
7. **AdK PDB geometry:** 4AKE and 1AKE have 214-residue chains; whole-chain Cα RMSD = 7.1307 Å (matches 7.13 Å and the "7.1 Å excursion"); six structures × two chains = 12 conformers.
8. **AdK coordinate correlation:** Table 22's values give Pearson r = 0.98374, matching 0.984. Caveat: with only one open structure, the correlation is dominated by the open/closed separation; the five closed structures alone have r ≈ −0.55. This does not invalidate the reported "tracks" statement but limits its generality.
9. **Table 12 scaling arithmetic** is exactly consistent with the disclosed anchor (given the assumption that QWC lane count scales linearly): 490 lanes total, 34,440 T injections total, 1,586.67–1,960 QPU-seconds unrounded, $2,538.67–$3,136 at $1.60/QPU-s.
10. **AlphaFold resource numbers** verified against cited public sources: AF3 256×20×24=122,880 A100-hours; AF3 timing 62–2,547 A100s = 1.03–42.45 A100-min; AF2 128 TPUv3 cores × ~11 days = 33,792 TPUv3 core-hours. The AF3 inference figure is only GPU inference, as the paper appropriately notes; the MSA-hours generalization is the part that needs narrowing.
11. **Figure 33 summary statistics** match its seven displayed values: range 33.9–85.9%; median 65.8%; mean ≈62.6% (text says 63%).
12. **"No synthetic convergence trace"** in Fig. 30 is an accurate caption; the paper does not fabricate a convergence curve, though the terminal-oracle error remains unverified.

---

## 5. Uncertainties and access limits

- **Withheld Seed IQ operators and self-certification.** The KaiB/AdK spectra, |c0|² values, 9.01 Å operator separation, ground-state oracle error, synthetic-fold energy and exactness, and the contact-turnover operator cannot be independently reproduced from public material. These are marked `[UNVERIFIED]`; absence of the methods is not treated as falsity.
- **No biological QPU records.** The paper's own resource section confirms that the biological workloads' QPU seconds are scaled from a chemistry anchor; no independent hardware execution record, calibration, shot count, or run identifier is available. This is the largest evidence gap in the slice.
- **GB1 split details.** The public CSV does not contain the paper's 80/20 split labels for the full dataset; the `sampled` split column provided by the FLIP data covers only a subset. My OLS checks are independent robustness checks, not a reproduction of the authors' unspecified model. The Box–Cox zero-fitness issue could be resolved by an undisclosed offset or filtering rule.
- **Seven-landscape panel.** The underlying raw fitness landscapes for the five non-GB1 empirical panels were not supplied in the local source set, so their individual decomposition percentages remain unverified beyond internal arithmetic. The cited landscapes are appropriate literature references but not independently re-decomposed here.
- **"KaiB + KaiC complexes" workload.** Table 12 includes N=29, 5 qubits, 70 lanes, but no result corresponding to this workload appears in pages 36–49 or in the appendix text inspected; its existence and resource numbers cannot be linked to a described computation.
- **Proprietary relicensing.** The "severity family internally exact" claim in Table 14 and the 7.1×10⁻¹⁵ oracle error are self-certified and not independently auditable.

---

## 6. Bottom-line triage for this slice

The public, independently checkable parts are stronger than the rhetoric suggests: the GB1 variance decomposition is exact for its mean-completed grid, the pairwise theorem is mathematically sound within its stated class, the FWAA value is correct and is the global maximum, the PDB structural numbers (94.9% identity, 9.21 Å KaiB; 7.13 Å AdK; r=0.984) are reproducible, and the Table 12 lane scaling is arithmetically exact.

The main candidate findings are:
1. **Major** — No per-workload QPU evidence for the biological/GB1 claims; Table 12 is a chemistry-anchor scaling, not a physical execution account (A05-F01).
2. **Major** — The "unbounded gap" 2^N/N² is a dimension ratio, mismatched to the fourth-order synthetic model and not a measured approximation gap (A05-F02).
3. **Medium** — The FWAA inverse-design test lacks a demonstrated held-out protocol (A05-F03).
4. **Medium** — Contact-turnover/severity metric is undefined and unreproducible (A05-F04).
5. **Medium** — Held-out GB1 and Box–Cox analyses lack split/model/zero-handling definitions (A05-F05).
6. **Medium** — Mean-filled "exact" decomposition; the claimed floor effect is false in general (A05-F06).
7. **Medium** — "Distance-clustering yields none" is not established against standard spectral clustering (A05-F07).
8. **Medium** — Classical-cost/energy "negligible" and selective MSA-hours comparison overstate the resource account (A05-F08).
9. **Minor** — AlphaFold comparison is a literature-based capability contrast, not a new benchmark (A05-F09).
10. **Minor** — Several rounding/typographic slips and one residue-count typo (A05-F10).
