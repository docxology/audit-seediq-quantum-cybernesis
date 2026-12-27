# A09 — Companion-dependency audit of *Quantum Cybernesis*

**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, 65 pp.
**Slice:** Main-paper reliance on companion works [1], [2], [3], [4], [36], [38], [40].
**Report ID prefix:** `A09-`.

---

## 1. Scope, methods, and availability

### 1.1 Sources actually examined

| Ref | Companion / external work | DOI or locator | In scratch? | Used for |
|---|---|---|---|---|
| [1] | Holt & Ovseyenko, *Governed Fault-Tolerant Quantum Computing …*, version 106 (Jun 2026) | Zenodo 20585365 (main ref gives no DOI) | Yes: `zenodo-20585365.layout.txt` (103 pp) | 156/150/6 register, QEC, primitives, F_governed, 10-op composition, T-injection, resource anchor |
| [2] | Holt & Ovseyenko, *Demonstrating Quantum Value on the Hydrogen Chain* | 10.5281/zenodo.22134167 | Yes: `zenodo-22134167.layout.txt` (24 pp) | hydrogen-chain scale claim; Table 4 lineage check |
| [3] | Holt & Ovseyenko, *Demonstrating Quantum Value by Solving the Six Remaining Clay Millennium Problems* | 10.5281/zenodo.22179463 | Yes: `zenodo-22179463.layout.txt` (54 pp) | Yang–Mills sector/floor; Navier–Stokes companion argument; resource anchor derivation |
| [4] | Holt & Ovseyenko, *Demonstrating Exact Financial Risk Calculations on NISQ Quantum Hardware …* | 10.5281/zenodo.22236207 | Not in scratch; retrieved public PDF from Zenodo | only the “exact valuation and risk” dependency |
| [36] | Holt & Ovseyenko, *Seed IQ’s Quantum-Computed Clay Millennium Prize Results, Independently Validated by Frontier Classical AI Labs* | 10.5281/zenodo.22776953 | Yes: `zenodo-22776953.layout.txt` (23 pp) | Navier–Stokes measured attribution values; “independent validation” title claim |
| [37] | OpenAI, *On the Navier–Stokes Millennium Prize Problem* (8 Sep 2026) | https://openai.com/index/navier-stokes-solution/ | Read directly | check against [36]’s “independent validation” title |
| [38] | Holt & Ovseyenko, *Demonstrating Quantum Value on FeMoCo* | No DOI/URL in main refs | **No**; not located via search | FeMoCo 0.000 µHa claim |
| [40] | AIX Global, *Seed IQ ARC-AGI-3 implementation and timing records: SK48* | No DOI/URL in main refs | **No**; not located | SK48 timings/stall-recovery claim |

Additional public context used only to assess the “independent validation” claim: OpenAI announcement page and T. Y. Hou, “OpenAI’s Navier–Stokes Construction: What C∞ Forcing Changes,” *SIAM News* (2 Nov 2026). These are not part of the supplied companion set but are directly relevant to [36]’s title/claim.

### 1.2 Methods

- **citation-integrity** (claim-to-source comparison): extract each quantitative assertion, match it against the cited passage in the primary text, and check attribution, precision, qualification, and scope.
- **claim-provenance** (shared-origin tracing): separate (a) observations authored by AIX Global, (b) measurements in [1]/[36] that the same authors performed, and (c) genuinely independent material (the OpenAI construction [37], the public crystallographic/PDB context [39], official scorecard [21]).
- **Independent arithmetic recomputation** for Table 12 scaling, the 97.3% vorticity-budget share, the Yang–Mills continuum floor, and the stated final gap difference.
- **Evidence labels:** `[OBSERVED]` directly in the primary PDF/page; `[DERIVED]` independent calculation or direct logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` requires unavailable material or withheld disclosure.
- **Proprietary boundary:** withheld Seed IQ methods are not treated as defects, and no attempt is made to reconstruct them. Only public assertions, comparisons, and arithmetic are audited.

---

## 2. Claim-by-claim assessment

### 2.1 Dependencies on [1] — GFTQC campaign, primitives, composition, hardware

| ID | Main location | Claim (quote or tight paraphrase) | Evidence offered in main | Companion evidence | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|---|
| A09-C01 | §5.2, p.31; Fig. 22 | “156-qubit carrier, a persistent 150-qubit governed register, and six shared governance ancillas” | [1, §§3.2,13.7; Fig. 10] | [1] §1: “150-patch governed encoded register plus 6 ancillas (156 physical qubits at d=1)”; Fig. 10: “six governance ancillas” on the “156-qubit heavy-hex topology” | `[OBSERVED]` | **supported** | Main’s wording is slightly compressed (“carrier” vs patch/physical-qubit register) but the counts are directly from [1]. |
| A09-C02 | §5.2, Fig. 23, p.33 | Teleportation channel fidelity 0.9921; injection infidelity 0.0118 | [1, §§6.1,13.5; Fig. 37] | [1] Table 3: `Fchannel = 0.9921`; `infidelity 0.0118`; §6.1 and §6.3 explain the same values | `[OBSERVED]` | **supported** | Exact match. |
| A09-C03 | §5.3, p.33 | “CNOT process fidelity 0.9921” | [1, Tables 3–4] | [1] Table 3: CNOT (lattice surgery) `Fprocess = 0.9921`, labelled three-trial average | `[OBSERVED]` | **supported** | Exact match. Note the same four-decimal value is reported for two distinct primitives; [1] gives no per-trial dispersion. Not an error by itself. |
| A09-C04 | §5.3, p.33 | “the reported ten-operation composition record [1, Tables 3–4]” | [1, Tables 3–4] | [1] §7.1 and Table 4: 10 operations, 22,500 circuits per run; 2 replicated runs (45,000 total) | `[OBSERVED]` | **supported** | [1] Table 4 lists exactly 10 rows; Table 3 is the primitive table, not the composition table. |
| A09-C05 | §5.3, p.33 | “Fgoverned = 1.0000 names the runtime admissibility pass-rate … it is not a separate claim of unit physical-state fidelity.” | [1] (paragraph following Table 3–4) | [1] p.2: “Fgoverned = 1.0000 is the runtime admissibility pass-rate”; §7.3: “a statement about the encoded computation, not about the floating-point bit pattern of the encoded state… every one of the 22,500 composition circuits committed cleanly inside the FTQC admissibility envelope” | `[OBSERVED]` | **supported** | This is one of the main paper’s clearest, accurate qualifications; validated non-error. |
| A09-C06 | §5.3, p.33 | “the general claim that repeated governed primitives compose to arbitrary depth without accumulated error is established in that companion, not asserted anew here.” | [1] §7; [2] | [1] empirical evidence is a **10-operation** chain (22,500 circuits/run, two windows). [1] §13.12 explicitly says: “depth is not unbounded by iteration; it is bounded by the Clifford+T word length at the operating εSK”; word length “≈140–180 entangling-equivalent gates per lane”. [2] §3.6 repeats the 22,500 composition claim and reports H100 energies but no arbitrary-depth circuit experiment | `[OBSERVED]` + `[INFERENCE]` | **overclaim / contradicted** | Main carefully defers the general claim to [1], but [1] does not establish it and elsewhere says depth is bounded. See Finding A09-01. |
| A09-C07 | Fig. 24, p.34 | “W = −0.500 at every operation under governance and +0.250 without governance”; “22,500 circuits per run” | [1, Tables 3–4; §§6–7] | [1] Table 4 and §7.1: exact values; 22,500 per run, 45,000 total across two calibration windows | `[OBSERVED]` | **supported** | Exact match. |
| A09-C08 | Fig. 24, p.34 | Direct QPU Bell readouts: teleportation 0.9175, CNOT 0.9195, T injection 0.9240, memory round 100 0.9085 | [1, Tables 3–4; §§6–7] | [1] Table 3 QPU Bell column: 0.9175, 0.9195, 0.9240, 0.9085 | `[OBSERVED]` | **supported** | Exact match. |
| A09-C09 | p.4 (opening taxonomy) and FAQ p.58 | “fault tolerance from governance rather than a distillation factory”; “needs no distillation factory” | [1, 2] | [1] §5.4 and §13.5 say “no **offline** distillation factory”; but [1] §6.3 says “Seed IQ governed **distillation** reached 0.0118 … 63.5× improvement over the bare… slightly better than the theoretical Litinski 15-to-1 number”; Fig. 17: “15 noisy physical |T⟩ states … feed the 15-to-1 Litinski **distillation factory**”; §15.2: magic states “were produced and **distilled at compile time**… approximately 17 distilled magic states per Pauli term” | `[OBSERVED]` | **contradicted / overclaim** | Main drops the crucial qualifier “offline”. [1] itself reports 15-to-1 distillation-level magic-state quality. See Finding A09-02. |
| A09-C10 | §5.3 p.33; Fig. 24 | “composition used 22,500 circuits per run” | [1, Tables 3–4] | [1] §7.1: “22,500 circuits”; p.1: “replicated across two independent calibration windows for 45,000 circuits total” | `[OBSERVED]` | **supported** | Main says per run; consistent. |

### 2.2 Dependencies on [2], [3], and Table 4 — hydrogen chain, central charge, Yang–Mills, FeMoCo

| ID | Main location | Claim (quote or tight paraphrase) | Evidence offered in main | Companion evidence | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|---|
| A09-C11 | §3.7, p.21; p.30 | Companion [2] addresses “hydrogen-chain ground states” and “exact-computation reach at larger scale” | [2] | [2] title/abstract: exact hydrogen-chain energies “to H100”; Table 4 is an energy ladder across chain length and basis | `[OBSERVED]` | **supported** (as author assertion) | Scope statement matches [2]. Not an independent verification of [2]’s exactness claims. |
| A09-C12 | Table 4, p.18 | “exact energies of small hydrogen rings” → recovered `c = 1.0002` (free-Dirac CFT); “transverse-field Ising chain” → `c = 0.5103` (Ising CFT); caption: “each row is independently checkable” | No citation in Table 4 | None of [1], [2], [3], [36] contains `1.0002`, `0.5103`, or a central-charge computation. [2] studies **linear chains**, not rings, and has no CFT/central-charge content; its Table 4 is a ground-state-energy table | `[OBSERVED]` absence; `[UNVERIFIED]` for the values | **unsupported / unverified** | The only place these values appear in the supplied corpus is the main paper. The “Data given” column supplies no energies or data, so “independently checkable” is not met. See Finding A09-03. |
| A09-C13 | Table 4 caption, p.18 | “One system, four fields sharing no physics” | — | Table has five domains/rows: quantum chemistry, critical spin, nonlinear dynamics, spectral statistics, pure mathematics | `[OBSERVED]` | **minor error** | Count mismatch: four vs five. Included for completeness. |
| A09-C14 | §3.9, p.22 | [3] selects “the lowest eigenvalue in the center-flux operator sector and a lower bound independent of lattice spacing” | [3] | [3] §8: Z3-twisted continuum Laplacian; Lemma 8.1 gives `λn ≥ (2π/3ℓ)^2 > 0`, independent of `a` | `[OBSERVED]` | **supported** | Correct description of the companion argument. |
| A09-C15 | Fig. 14, p.23 | Limit `4.386490845` for the center-flux sector at fixed `ℓ = 1` | Companion identification [3] | `[3]` floor at `ℓ = 1`: `(2π/3)^2 = 4.3864908449…` | `[DERIVED]` | **supported** | Exact match to [3]’s floor constant. |
| A09-C16 | Fig. 14, p.23 | “uniform floor 2.193245” | Companion [3] | [3] floor is `(2π/3ℓ)^2 = 4.386490845` at `ℓ = 1`. `2.193245 = (2π/3)^2 / 2`. This half-value does not appear in [3] and is not defined in the main paper | `[DERIVED]` | **partial / unsupported** | Unexplained factor-of-2 discrepancy (possible convention or typo). Both values are positive, so the qualitative floor claim survives. See Finding A09-07. |
| A09-C17 | Fig. 14 / §3.9, p.23 | Refinement sequence `4.361494235 → 4.386489316`; final difference `1.529 × 10−6` | [3] for continuum identification only | Values are **not** in [3], [2], or [36]. Main gives only first and last values; no table of the eight values and no QPU records | `[DERIVED]` (1.529e-6 = difference) | **unverified** | The difference is arithmetically correct (`4.386490845 − 4.386489316 = 1.529e-6`). The computation’s data/provenance are absent from the supplied companion text. |
| A09-C18 | §3.10, Fig. 15, p.23–24 | “[38] reports agreement with DMRG at the displayed 0.000 µHa precision on its dinitrogen and Mo–Fe–S reactive-cluster checks” | [38] | [38] unavailable; no DOI/URL in main refs; not in scratch; not located publicly. [1] mentions FeMoCo only as future work | `[UNVERIFIED]` | **unverified** | No active space, basis, geometry, or DMRG bond dimension is given. [1] does not contain the claimed FeMoCo result. See Finding A09-06. |

### 2.3 Dependencies on [36], [3], [37], [4], [40] — Navier–Stokes, “independent validation”, finance, ARC

| ID | Main location | Claim (quote or tight paraphrase) | Evidence offered in main | Companion / external evidence | Evidence type | Verdict | Notes |
|---|---|---|---|---|---|---|---|
| A09-C19 | Fig. 13 / §3.8, p.22 | External forcing supplies `97.3%`; integrated positive-budget values `0.5025635` (external) and `0.0141839` (intrinsic); `r = 0.8065`; `11.543 → 11.230`; `12.348 → 9.930` | [36] | [36] §7 table: `0.5026` vs `0.0142`, `i.e. 97.3%`; `corr(sup|∇ξ|, 1/ℓ) = 0.8065`; `sup|∇ξ| 11.5427 → 11.2302`; `sup|ω| 12.348 → 9.930`. Arithmetic: `0.5026/(0.5026+0.0142) = 0.97252` (97.3%); the seven-digit main values give 97.255% | `[OBSERVED]`; `[DERIVED]` | **supported** (four-decimal values); **partial** for extra precision | The extra digits `0.5025635` / `0.0141839` are not in [36]’s text (which prints 0.5026/0.0142). Could be from underlying records; unavailable. Minor precision gap. |
| A09-C20 | §3.8, p.21–22 | “the frontier-confirmation paper applies its deciding quantities to the externally produced forced-flow construction [3, 36, 37]”; “the numerical attribution reported here is the authors’ experiment on that construction [36]” | [3, 36, 37] | [37] OpenAI page confirms external construction with smooth forcing and forced singularity; [36] reports the six AIX experiments against it. Main’s attribution of the experiments to the authors is accurate | `[OBSERVED]` | **supported** | Main body is appropriately cautious here. |
| A09-C21 | Reference [36], p.64; §3.8 p.21 | Title: “Independently Validated by Frontier Classical AI Labs”; described as “frontier-confirmation” paper | [36] title/abstract; [37] | [36] abstract: “OpenAI’s construction therefore independently and inadvertently validated the central mathematical mechanism…”; [37] OpenAI page: smooth force is applied; proof establishes statements “C” (and “D”) under forcing; “We do not intend to claim the Millennium Prize”; OpenAI says nothing about Seed IQ or AIX. SIAM News (Hou) states OpenAI’s forced construction “does not settle the unforced questions in (A) and (B)” and is “not an independent verification of the proof” | `[OBSERVED]` | **contradicted / overclaim** | A forced singularity is not an external validation of an unforced global-regularity proof, and OpenAI did not evaluate AIX’s computation. [36] is a same-author document. Main’s body is careful; its bibliography nevertheless carries the overclaim. See Finding A09-04. |
| A09-C22 | §3.8, p.22; [36] §7.1 | The NS attribution numbers are presented as measured via quantum computation | [36] | [36] §7.1 says six experiments were “performed under Seed IQ-enabled governed fault-tolerant quantum computation … on a QPU”, and §13/§16 mention “six committed lanes at eight verification shots each … 26.8 QPU-seconds”. But §7.1’s configuration is a 323³ spectral simulation with RK2, 2/3 dealiasing, ν = 0.01, Δt = 0.004; no IBM workload IDs or shot records appear in the supplied text | `[OBSERVED]` (assertion); `[UNVERIFIED]` (quantum→reported-value mapping) | **unverified** | Not contradicted, but the quantum provenance of the macroscopic solver outputs is not evidenced in the supplied text; it rests on same-author assertion. See Finding A09-08. |
| A09-C23 | §3.7 p.21; p.20 | Companion programs include “exact valuation and risk [4]” | [4] | [4] (Zenodo 22236207) title/abstract claims exact financial risk on IBM Heron QPUs; [4] is a same-author preprint | `[OBSERVED]` | **supported** (as author claim) | Main does not lean on specific [4] numbers in this slice. [4] repeats [1]’s “no distillation factory” phrasing. Main ref lacks the DOI, although the record is at 10.5281/zenodo.22236207. Minor metadata gap. |
| A09-C24 | Fig. 11, p.19; Table 5, p.20 | SK48 implementation profile: ≈70 ms/action; 1–3 s initial-level; 8/8 levels; 377 actions; sequence-state representation claim | [21, 40] | [40] unavailable; no DOI/URL. Official [21] scorecard is not in scratch. The outcome “8/8 levels, 377 actions” is consistent with main Figure 12/Table 5 but the timing/implementation claim is only [40] | `[UNVERIFIED]` | **unverified** | No independent way to check [40]’s timing profile. The outcome may be in [21], but that is not part of this slice. See Finding A09-10. |
| A09-C25 | References p.65 | [38] and [40] are cited without DOI/URL; [1] is cited with neither DOI nor repository locator | — | [1] is at Zenodo 20585365; [4] is at Zenodo 22236207; [38], [40] not located | `[OBSERVED]` | **citation metadata gap** | Minor citation-transparency issue; for [38]/[40] it prevents readers from checking the claims. |

---

## 3. Candidate validated findings

### A09-01 — “Arbitrary depth without accumulated error” is asserted, not established by [1]

**Suggested severity:** Major
**Confidence:** High

**Location:** Main §5.3, p.33; FAQ p.58; [1] §7 and §13.12; [2] §3.6.

**Exact claims:**

- Main §5.3: “the general claim that repeated governed primitives compose to arbitrary depth without accumulated error is established in that companion, not asserted anew here.”
- Main FAQ: “the logical channel is restored at every composition barrier, so it composes to arbitrary depth without accumulated error and needs no distillation factory. The companion GFTQC and hydrogen-chain papers [1, 2] … establish and demonstrate this on hardware.”

**Problem:** The entire depth evidence in [1] is a single **10-operation** heterogeneous chain, replicated over 22,500 circuits/run in two calibration windows. [1] reports no experiment at depth 11 or beyond. Furthermore, [1] §13.12 explicitly states the opposite in operational terms:

> “depth is not unbounded by iteration; it is bounded by the Clifford+T word length at the operating εSK”

with the per-lane word length around 140–180 entangling-equivalent gates. The “arbitrary depth” phrase in [1] appears as the general definition of FTQC, not as an experimentally established property. “Zero detected logical errors” at F_governed = 1.0000 is an admissibility pass-rate (main itself correctly says so in §5.3), not a measurement of physical-state fidelity or a proof that error cannot accumulate at arbitrary depth.

**Concrete evidence:**

- [1] Table 4 lists operations 1–10 only.
- [1] §7.2: “The governed witness held at W = −0.500 across the 10 composition operations … Zero logical errors were detected across all 22,500 composition circuits.”
- [1] §13.12: bounded-by-word-length statement.
- [2] §3.6 repeats the 22,500/1.0000 statement and claims H100 exactness; it contains no arbitrary-depth circuit experiment.

**Counterargument / uncertainty:** “Arbitrary depth” could mean iterating bounded per-lane compilations, with each primitive supplied by a new admissible compilation. The main paper’s §5.3 does defer the general claim rather than claiming it as new data. But the companion does not demonstrate such iteration beyond 10 operations, and its own bounded-depth statement directly conflicts with the main FAQ’s wording. The finding is about the evidence, not whether the proprietary mechanism might work.

---

### A09-02 — “No distillation factory” is contradicted by [1]’s reported 15-to-1 distillation

**Suggested severity:** Major
**Confidence:** High on contradiction; moderate on the correct interpretation

**Location:** Main p.4 (“fault tolerance from governance rather than a distillation factory”); FAQ p.58 (“needs no distillation factory”); [1] §6.3, §15.2, §5.4, §13.5; [4] p.4–5 (same phrasing).

**Exact claims:**

- Main FAQ: “… composes to arbitrary depth without accumulated error **and needs no distillation factory**.”
- Main p.4: “fault tolerance from governance rather than a distillation factory.”

**Problem:** [1] uses a 15-to-1 Litinski distillation framing for the very magic-state fidelity main quotes:

- [1] §6.3: “Seed IQ governed **distillation** reached 0.0118 on IBM Fez—a 63.5× improvement over the bare physical |T⟩ state and slightly better than the theoretical Litinski 15-to-1 number.”
- [1] Fig. 17: “15 noisy physical |T⟩ states (infidelity ≈0.75) feed the **15-to-1 Litinski distillation factory**, producing one high-fidelity |T⟩ (infidelity 0.0118).”
- [1] §15.2: “the magic states required by the compiled Clifford+T gate sequence were **produced and distilled at compile time**, then injected into the hardware execution via gate teleportation. Each run consumed approximately **17 distilled magic states per Pauli term**.”

The narrower statement in [1] §5.4/§13.5 is “no **offline** distillation factory” (i.e., no separate distance-encoded logical workspace). Main drops “offline” and presents the absence as categorical. Its 0.0118 infidelity is the same figure [1] explicitly compares with the Litinski 15-to-1 distillation target.

**Counterargument / uncertainty:** [1] may intend “factory” to mean an offline logical T-state factory adjacent to a large surface-code register; its inline magic-state preparation can be described as replacing that. However, the companion’s own figures use the words “15-to-1 Litinski distillation factory” and “distilled at compile time”, so main’s unqualified sentence is an overstatement relative to [1]. This affects a central “today vs 2030s roadmap” differentiator.

---

### A09-03 — Table 4 central-charge/CFT values have no companion support and are not checkable as claimed

**Suggested severity:** Medium
**Confidence:** High

**Location:** Main Table 4, p.18.

**Exact claim:**

- “Quantum chemistry — exact energies of small hydrogen rings — recovered c = 1.0002 — central charge c = 1, free-Dirac CFT”
- “Critical spin systems — transverse-field Ising chain — recovered c = 0.5103 — central charge c = 1/2, Ising CFT”
- Caption: “One system, four fields sharing no physics, each invariant derived from exact data with the governing law withheld. Values are as committed; the established reference is named alongside, so **each row is independently checkable**.”

**Problem:**

1. None of the supplied companions contains `1.0002`, `0.5103`, or any central-charge calculation. [2] is explicitly the **hydrogen-chain** paper, not a ring paper; it reports FCI energy ladders and has no CFT/central-charge material. [3] contains no such values either.
2. The “Data given” column states only the target system (e.g., “exact energies of small hydrogen rings”); it supplies no energies, sizes, fits, or numerical data. Therefore the caption’s “independently checkable” claim is not satisfied by the paper.
3. The caption says “four fields” while the table has five domain rows (quantum chemistry, critical spin, nonlinear dynamics, spectral statistics, pure mathematics).

**Counterargument / uncertainty:** These may be straightforward CFT fits from the authors’ own computations and may be reproducible if the underlying energies were released. The audit does not claim the values are false. The finding is that the paper presents them as checkable without providing the data or a supporting companion, and [2] cannot be the source because its system and reported quantities differ.

---

### A09-04 — [36]’s “Independently Validated by Frontier Classical AI Labs” title/claim is not supported by the OpenAI construction

**Suggested severity:** Medium
**Confidence:** High

**Location:** Main reference [36], p.64; main §3.8, pp.21–22; [36] title/abstract; OpenAI [37].

**Exact claims:**

- Main reference [36]: “Seed IQ’s Quantum-Computed Clay Millennium Prize Results, **Independently Validated by Frontier Classical AI Labs**”
- [36] abstract: “OpenAI’s construction therefore independently and inadvertently validated the central mathematical mechanism of the AIX Global Navier–Stokes result from the opposite direction… The OpenAI result therefore validates the Navier–Stokes proof attained by AIX Global with Seed IQ.”
- Main §3.8: “The frontier-confirmation paper interprets the OpenAI construction as an external test of the mechanism developed in the authors’ earlier work; the numerical attribution reported here is the authors’ experiment on that construction [36].”

**Problem:**

- The OpenAI [37] page announces a proof that “the dynamics of the Navier–Stokes equations … can develop a singularity in finite time” with “a smooth force applied”, and says this “resolves the Navier–Stokes Millennium Prize problem by establishing statement ‘C’ (and also ‘D’)”. It says: “We do not intend to claim the Millennium Prize for this result.” The external analysis (Hou, *SIAM News*) confirms that forced statement C/D does not settle the unforced questions A/B and states it is “not an independent verification of the proof.”
- A forced finite-time blowup is logically compatible with, but does not validate, an unforced global-regularity proof. OpenAI says nothing about Seed IQ or AIX Global’s computation or Lean proof.
- [36] is a same-author document, not an independent validation. Main’s body is careful and attributes the experiments to its authors, but the reference title and the “frontier-confirmation” label carry the overclaim; some readers will take them as external validation.

**Counterargument / uncertainty:** [36] is clear that OpenAI did not prove the unforced statement and explicitly frames its construction as an external object against which AIX tested its mechanism. The overstatement is concentrated in the title/abstract and in the main paper’s reference listing, not in the main §3.8 sentences. That limits the severity but does not remove the citation-attribution issue. See also A09-08 on the provenance of the actual six experiments.

---

### A09-05 — Table 12’s 1,476 T-injection anchor is a rounded summary, not a measured value; no direct citation

**Suggested severity:** Minor
**Confidence:** High

**Location:** Main p.46–47, Figure 35 and Table 12; [1] §12.8, p.7; [3] §2.1, p.11, and Table 2, p.12.

**Exact claim:**

> “The biological execution account uses a companion-campaign anchor of 21 QWC lanes, 68–84 aggregate QPU-seconds and **1,476 T injections, measured** on superconducting NISQ hardware.”

**Problem:**

- [1]’s actual BeH2 transition-state runs are:
  - IBM Boston: 1,478 T-injections, 80 s QPU;
  - IBM Kingston (2-D): 1,474 T-injections, 68 s QPU;
  - IBM Kingston (4-D): 1,474 T-injections, 84 s QPU.
- [1] itself never states “1,476”; its three run values are 1478, 1474, 1474 (mean 1475.33). The number appears in [3] §2.1 only as “**roughly** 1,476” and in its Table 2 caption as “~1,476”. Main drops “roughly” and labels it “measured”.
- The 21 QWC lanes and the 68–84 s range do come from [1]’s three runs.
- Table 12 does not cite [1] or [3] at the anchor sentence, so the reader cannot trace the rounding.

**Arithmetic check:** Scaling by QWC lane count is internally consistent: `490 × 1476/21 = 34,440` T-injections; `490 × 68/21 = 1,586.67 → 1,587`; `490 × 84/21 = 1,960`. Costs at $1.60/QPU-s match. One tiny presentation inconsistency: the six **displayed** lower-bound row values (136+227+42+997+16+168) sum to 1,586, while the printed total is 1,587; this comes from computing the total from the unrounded sum (1,586.67). Not material.

**Counterargument / uncertainty:** The main paper does disclose that the times are “scaled from the measured anchor rather than metered separately per workload”, so this is not a hidden extrapolation. The only issue is the “measured” label on a rounded summary and the missing explicit citation.

---

### A09-06 — FeMoCo 0.000 µHa depends on unavailable [38]; no DOI or public locator

**Suggested severity:** Medium
**Confidence:** High on availability

**Location:** Main §3.10 and Fig. 15, pp.23–24; reference [38], p.65; [1] future-work mentions only.

**Exact claim:**

> “[38] reports agreement with DMRG at the displayed 0.000 µHa precision on its dinitrogen and Mo–Fe–S reactive-cluster checks.”

**Problem:**

- [38] is not in the downloaded scratch and could not be reached through the AIX/Zenodo search; the main reference gives no DOI, URL, or repository.
- [1] mentions FeMoCo only as a future scaling target (e.g., [1] discusses the FeMoco active space [4,7] and says the same gates will admit or veto the FeMoco per-Pauli evaluation), not as a completed DMRG comparison.
- No active space, basis, geometry, DMRG bond dimension, or uncertainty is supplied. “0.000 µHa” is a displayed-precision statement; without the companion, it cannot be checked or even interpreted (0.000 µHa could mean a sub-nano-Ha difference or simply rounding at the displayed precision).
- The proprietary boundary legitimately withholds the method, but not the public result record; the issue is that the result record [38] is not publicly locatable.

**Suggested severity note:** Figure 15 is a headline public-outcome figure, but no further numerical claim in the main paper depends on it. Medium rather than Major.

**Counterargument / uncertainty:** The manuscript may exist at an unpublished AIX location. If supplied, the DMRG comparison could be verified. As of this audit, the claim is `[UNVERIFIED]`, not false.

---

### A09-07 — Yang–Mills “uniform floor 2.193245” is half of [3]’s floor; refinement values absent from the companion

**Suggested severity:** Minor (value-level); Medium for the missing data table if desired
**Confidence:** High on numerical relation

**Location:** Main Fig. 14 and §3.9, p.23; [3] Lemma 8.1, p.24.

**Exact claims:**

- Main: “Eight recorded values at fixed physical size ℓ = 1 remain above the uniform floor **2.193245**, approaching **4.386490845** as the spacing decreases. The final difference from this limit is **1.529 × 10−6**.”
- Main §3.9: “Across L = 8, 16, 32, 64, 128, 256, 512, 1024, with a = ℓ/L, the computed gap increases from **4.361494235** to **4.386489316**.”

**Problem:**

- [3] Lemma 8.1 and Theorem 8.4 use the floor `(2π/3ℓ)^2`, which at ℓ = 1 is 4.386490845. Main’s limit matches this exactly.
- Main’s “uniform floor 2.193245” is exactly half of 4.386490845 and does not appear in [3]. The main paper never defines why the floor is half its own stated limit. This is either a different operator normalization or a factor-of-2 error.
- The eight refinement values and the final difference are not in [3] (nor [2]/[36]); only first and last are shown. The final difference arithmetic is correct.
- The continuum identification in [3] is a statement about a Z3-twisted Laplacian on a torus; its identification with 4D SU(3) Yang–Mills is a further companion assertion. This report does not re-adjudicate the mathematical bridge (covered by the mathematics-verification slice).

**Counterargument:** The qualitative positivity claim survives under either floor convention. The factor of 2 might reflect the definition of “gap” vs “lowest eigenvalue” in the author's unpublished ledger; without a definition it remains unresolved.

---

### A09-08 — The Navier–Stokes attribution is same-author and its quantum provenance is not evidenced

**Suggested severity:** Medium
**Confidence:** Moderate–high

**Location:** Main §3.8 and Fig. 13, p.22; [36] §7.1 and §7.3, pp.7–9.

**Claim:** Main presents the `97.3% / 0.5026 / 0.0142 / r = 0.8065 / 11.5427→11.2302 / 12.348→9.930` numbers as “recorded attribution” from a governed quantum computation.

**Problem:**

- The numbers are present in [36], so the main paper accurately cites its own companion. However, [36] is a same-author document and the only source for these measured experiments. [3] (the Clay proof paper) does not contain the measured values.
- [36] says the six experiments were “performed under Seed IQ-enabled governed fault-tolerant quantum computation … on a QPU” and reports “six committed lanes at eight verification shots each … 26.8 QPU-seconds”. That is an assertion. The explicitly described computational configuration is an ordinary spectral solver: “323 spectral resolution, rotational form u × ω, 2/3 dealiasing, second-order time integration with linearly implicit viscosity, divergence-free projection at each step, ν = 0.01, Δt = 0.004.”
- The supplied [36] text does not provide the IBM Quantum workload IDs, shot records, or the steps mapping QPU outputs to the six macroscopic flow results. The main paper’s claim that “the contribution of quantum computation is the governed formation of the required objects” therefore rests on an unverified same-author assertion.
- Additionally, the main’s seven-digit values `0.5025635` and `0.0141839` are not in [36] (which prints 0.5026 and 0.0142); those extra digits are unsupported by the supplied text.

**Counterargument:** The companion says “Each run is recorded with its parameters and outputs,” and the audit does not have access to those records. The absence of records in the public preprint is not proof the computation was not done; it is a verification gap.

---

### A09-09 — [40] and [38] have no public locators; [40] underpins SK48 timing claims

**Suggested severity:** Minor
**Confidence:** High on unavailable

**Location:** Main Fig. 11 p.19, Table 5 p.20, refs p.65.

**Claim:** “SK48 implementation profile reports about 70 ms per action and 1–3 s for its initial-level runs”; “It incorporates the state of the sequence into the problem representation so that a useful later transition can influence the present choice [40].”

**Problem:**

- [40] is described as “authors’ technical campaign record (2026)” with no DOI/URL; it is not in scratch and could not be located. The timing profile and the specific architectural claim about representation are therefore unverified.
- The official ARC Prize scorecard [21] may support the outcome numbers (8/8 levels, 377 actions, 100%, 25/25 etc.), but [21] is not in this slice and cannot support the 70 ms/action timing.
- Minor: [38] and [40] also lack public identifiers in the reference list.

**Counterargument:** These are auxiliary timing/implementation claims, not headline scientific results. Minor severity.

---

## 4. Validated non-errors and correctly attributed claims

These are included so later audit passes do not re-flag them.

| ID | Claim | Validation |
|---|---|---|
| A09-V01 | 0.9921 teleportation channel fidelity; 0.9921 CNOT process fidelity; 0.0118 T-injection infidelity | Exact match to [1] Table 3; values are the authors’ own measurements. |
| A09-V02 | 22,500 composition circuits per run | Exact match to [1] §7.1; 45,000 total across two calibration windows. |
| A09-V03 | 156-qubit carrier / 150-qubit governed register / six shared ancillas | Exact match to [1] §1 and Fig. 10. |
| A09-V04 | F_governed = 1.0000 means runtime admissibility pass-rate, not unit physical-state fidelity | Main’s gloss matches [1] p.2 and §7.3 exactly. |
| A09-V05 | Ten-operation composition: W = −0.500 under governance, +0.250 without | Exact match to [1] Table 4. |
| A09-V06 | Direct QPU Bell readouts 0.9175 / 0.9195 / 0.9240 / 0.9085 | Exact match to [1] Table 3. |
| A09-V07 | 97.3% external vorticity-budget share from 0.5026 vs 0.0142 | Exact match to [36]; arithmetic gives 97.252%, rounding to 97.3%. |
| A09-V08 | r = 0.8065; 11.543→11.230; 12.348→9.930 | Present in [36] §7 (11.5427→11.2302; 12.348→9.930). Main rounds consistently. |
| A09-V09 | Yang–Mills limit 4.386490845 | Exact match to [3]’s `(2π/3)^2` floor at ℓ = 1. |
| A09-V10 | Yang–Mills final difference 1.529 × 10−6 | Correct subtraction from the two stated values. |
| A09-V11 | Table 12 scaling by QWC lanes | Arithmetic consistent with 1,476/21 per lane (`34,440` total T-injections; `1,586.67→1,587` lower QPU; `1,960` upper; costs at $1.60). |
| A09-V12 | [3] contains a companion Navier–Stokes depletion argument and a Z3-twisted Yang–Mills floor theorem | Present in [3] §8–§9; identified as companion mathematical support. |
| A09-V13 | [2] reports exact hydrogen-chain energies to H100 and Motta H10 reproduction | Present in [2] abstract/Table 4; same-author claim, not independently verified here. |
| A09-V14 | [4] supports the existence of a companion financial-risk program | [4] (Zenodo 22236207) title/abstract match the main paper’s description. |
| A09-V15 | OpenAI construction is external and forced | OpenAI page [37] confirms smooth external force and finite-time singularity, statements C/D. The main body’s “external test” description is accurate; only the “independently validated” framing in [36] is overclaimed. |

---

## 5. Uncertainties and access limits

1. **Withheld Seed IQ methods.** Per Issue 001, the proprietary execution-governance mechanism is not disclosed. We treat the mechanism as out-of-scope, not defective. This report audits only public claims, arithmetic, and cited records.
2. **[38] FeMoCo companion unavailable.** No DOI/URL in the main reference; not in scratch; no public search hit. The 0.000 µHa claim is `[UNVERIFIED]`, not false.
3. **[40] SK48 record unavailable.** Same: no locator, not in scratch. Timing/implementation claims are `[UNVERIFIED]`.
4. **[4] retrieved only from Zenodo**, not part of the supplied companion texts; its title/abstract were used only to check the main paper’s high-level “exact valuation and risk” description.
5. **No workload IDs / shot records** are present in the supplied [1] and [36] text to let us independently map QPU executions to the reported macroscopic aggregates. The two-author self-report is the primary record for those measurements.
6. **No raw data for Table 4** (central-charge values) or the Yang–Mills refinement sequence; the paper supplies only the recovered numbers (and, for Yang–Mills, only first/last values). The report does not assert these are false, only that they are unsupported by the supplied companions and not independently checkable as presented.
7. **[36]’s six experiments** are same-author. If the underlying records named in [36] (“Each run is recorded with its parameters and outputs”) were made public, the quantum-provenance question A09-08 could be resolved; no such records are in the supplied text.

---

## 6. Bottom line

The main paper’s concrete numerical borrowings from [1] — the 0.9921/0.0118 primitives, 22,500-circuit composition, 156/150/6 register, direct QPU Bell readouts, and the F_governed definition — are accurately reproduced from the companion. The NS and Yang–Mills numerical values likewise match the cited companions where those companions state them. The important problems are narrower but load-bearing:

1. **A09-01:** “Compose to arbitrary depth without accumulated error” is not established by the only 10-operation composition experiment in [1], and [1] §13.12 says circuit depth is bounded by the gridsynth word length.
2. **A09-02:** “No distillation factory” ignores [1]’s own 15-to-1 Litinski distillation framing and “17 distilled magic states per Pauli term, distilled at compile time.”
3. **A09-03/A09-04/A09-05/A09-06:** Table 4 has no checkable data or companion support; [36]’s “Independently Validated” title is not sustained by the OpenAI forced-singularity construction; the Table 12 anchor is a rounded summary; and the FeMoCo 0.000 µHa claim rests on an unavailable [38].
