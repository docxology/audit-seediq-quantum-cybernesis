# Wave-11 independent validation and discovery — audit-seediq-quantum-cybernesis

**Date:** 2026-12-28
**Target:** D. Holt and D. Ovseyenko, *Quantum Cybernesis: Seed IQ-Enabled Higher-Order Intelligence* (AIX Global, 22 Sep 2026), Zenodo 22901503, DOI 10.5281/zenodo.22901503, 65 pp.
**Scope:** eleventh-wave revalidation of all 145 prior issue files (001–145) plus fresh discovery across the main paper, companions [1], [2], [3], [4], [36], the public supplement and Lean package, and prior audit material. Repository was public (version 0.10.0) during this pass.
**Boundary:** proprietary Seed IQ methods, operators, governance, certificates, internal splits, and private QPU records were not requested or reconstructed (Issue 001). Sources and addenda were checked against the frozen wave-9/10 corpus.

## 1. Bottom line

- **All 145 prior issues were revalidated against primary sources.** No retractions, downgrades, upgrades, or new merges of existing issues. All wave-9/10 corrections and Issues 141–145 were confirmed.
- **Four new validated issues** were promoted: **146** (**Medium**) and **147–149** (all **Minor**):
  - **146** — Companion [1] uses two incompatible CCSD(T) “gold band” thresholds (0.4 mHa vs 0.02 mHa), inflating reported precision.
  - **147** — Companion [1] credits Ross–Selinger with the older Selinger 2015 worst-case `K+4log₂(1/ε)` T-count and calls it “optimal”.
  - **148** — Companion [36] Figure 4 caption enumerates three items for a four-panel figure, leaving panel (a) undescribed.
  - **149** — Companion [3]’s “grep-verifiable” negative-space claim and `PROOF_CERTIFICATE`’s `sorry 0 (grep: none)` are false as stated: the strings occur in comments/`#print axioms` (calibrated Minor; no live axiom declaration or `sorry` term, kernel verification unaffected).
- **12 discovery candidate headings** were triaged: 4 promoted (146–149), 8 merged as addenda (005 ×2, 021, 068, 074, 089, 101, 109); an additional Table 15/Fig. 28 duplicate was already covered by 008; false positives rejected.
- **Overall public-evidence verdict unchanged: no-go** on treating the deposit as established validation of its headline claims.
- **Version:** 0.11.0. **Register:** 149 total issue files, 148 active files including 001, **147 severity-counted active issues** (4 Critical, 13 Major, 58 Medium, 72 Minor), 1 merged duplicate (036), 22 detailed reports.

## 2. Method

Read-only wave-11 slices ran in parallel: validation of 001–050, 051–100, and 101–145; discovery across the main paper, companions [1], [2], [4], [36], companion [3]/Lean/supplements, figures, and citations; plus red-team and calibration passes. Every candidate was duplicate-checked against `issues/` and the wave-9/10 reports, then the orchestrator verified the load-bearing primary quotes/arithmetic directly. False-positive leads were rejected after primary inspection: a notebook-output-absence claim (actual JSON has 75 cells with 37 outputs, and the wave-11 scout caveat was rejected), the extracted-text binomial glyph, Barker-11, a Figure 4 [36] quadrant lead, and several duplicate/context leads.

## 3. Validation of Issues 001–145

- **No retractions, upgrades, downgrades, or new merges.**
- 001–050: 49 confirmed plus Issue 036 (merged duplicate of 012) — 50 files accounted for.
- 051–100: 50 confirmed.
- 101–145: 45 confirmed, including all wave-9/10 corrections and Issues 141–145.
- **All 145 prior issues confirmed**; no severity changes. Any wording or arithmetic adjustments are scope-preserving addenda recorded on the affected issues (Section 5).

## 4. New issues 146–149

| Issue | Severity | Finding |
|---|---|---|
| [146](../issues/146.md) | Medium | Companion [1] uses two incompatible CCSD(T) “gold band” thresholds (0.4 mHa vs 0.02 mHa), inflating reported precision. Table 25 :3579–3591 says “CCSD(T) production reference ≈1 kJ/mol ≈ 0.4 mHa on atomization”; §12.8 :2402–2406 and §16.2 :3700–3701 use “closed-shell CCSD(T) gold band (0.02 mHa)” / “≈20 µHa typical for closed-shell minimal basis” and factors 1.6×, 1.10×, ≈34×. Arithmetic: 0.02/0.012643 = 1.582; 0.02/0.018189 = 1.100; 0.02/0.000595 = 33.61; using 0.4 mHa gives 31.6×/22.0×/672×; threshold ratio 20×. Applied to BeH₂ TS where CCSD reportedly breaks. Cross-ref 086/087/088; distinct from 086 (truncated FCI/reversed CCSD comparison). Resolve by defining one band or distinguishing atomization production reference from the narrow closed-shell band. |
| [147](../issues/147.md) | Minor | Companion [1] credits Ross–Selinger with the older Selinger 2015 worst-case `K+4log₂(1/ε)` T-count and calls it “optimal”. §13.4 :2665–2667; Table 15 :2701–2710; [27] :4755–4756. [1] claims “Ross–Selinger algorithm [27] achieves the optimal T-count K + 4 log₂(1/ε) with K≈10”; Table 15 values 37/63/90/116 = 10+4log₂(1/ε). Primary arXiv:1403.2975: the exact shortest-circuit version requires a factoring oracle; without the oracle the typical near-optimal T-count is 3log₂(1/ε)+O(log log(1/ε)); `K+4log₂(1/ε)` is earlier Selinger (2015, arXiv:1212.6253), not cited. Cross-ref 004/096; distinct from those (they use the cost formula without questioning attribution). Resolve by attributing the formula, stating the oracle condition, and relabeling the table. |
| [148](../issues/148.md) | Minor | Companion [36] Figure 4 caption enumerates three items for a four-panel figure, leaving panel (a) undescribed. `zenodo-22776953.layout.txt:653/:664/:671/:685–689` (PDF pp.12–13, §10.2). Panels: (a) log₁₀\|ζ(σ+it)\| critical strip; (b) all 649 zeros; (c) value at each zero; (d) count saturates. Caption items (a)/(b)/(c) describe panels (b)/(c)/(d), omitting panel (a); rendered p.13 confirms four panels. Cross-ref 091 (cites Fig. 4 threshold only), 127 (Fig. 5), 078 ([3] Fig. 4). Resolve by renumbering the caption to (a)–(d) or relabeling the panels and describing panel (a). |
| [149](../issues/149.md) | Minor | Companion [3]’s “grep-verifiable” negative-space claim and `PROOF_CERTIFICATE`’s `sorry 0 (grep: none)` are false as stated: the strings occur in comments/`#print axioms`. Locations: [3] §6 :909–914 (p.17); `PROOF_CERTIFICATE.md:22–23`; `Millennium.lean:11–12,47,69,87,383–404`; `Tower.lean:7–14,28–30`. Claims: “the keyword axiom does not occur at all”; “sorry 0 (grep: none)”. Actual raw grep: “axiom” occurs in comments and 25 `#print axioms` commands; “sorry” in comments. Calibrated Minor: no live axiom declaration/no `sorry` term is true and kernel verification is unaffected; one red-team pass proposed Medium, calibrated to Minor to avoid double-counting 050’s Medium package deficiency. Cross-ref 050/143. |

### 4.1 Merged/addendum candidates

- **005** — Tomar Zenodo v8 (2026-12-26, DOI 10.5281/zenodo.25675587; supplement 10.5281/zenodo.23716000, code tag v6) states certified upper bound C ≤ 0.40069634 with rational-arithmetic certificates and Lean kernel checks; together with the Zaytsev–Bellec exactness proof it retrospectively confirms the numerical neighborhood but not the Seed IQ attainment construction. Also Figure 16C annotation “Dashed: Bellec–Fritz limit 0.400695” (6 dp) vs caption/annotation achieved 0.40070 (5 dp) reads as above the limit; mixed-precision label. Recommendation: match precision/annotate. Medium unchanged.
- **021** — Companion [4] Figure 10 (p.15) plots flat-σ market-misspecification errors 1.82/0.64/0.21/0.83/1.61 against governed 10⁻¹² bars with no asset/date/spot/rate/smile/payoff provenance; governed bars are residual against a smile-consistent model while flat-σ bars are versus market, so mixed references share one “absolute price error” axis. Label illustrative/deposit data/separate axes. Medium unchanged.
- **068** — Eq. (2) writes `H_phys = H_data ⊕ H_anc ⊕ H_subst` after `(C²)^⊗156`; subsystems combine by tensor product (dims multiply), not direct sum (dims add); prose uses ⊗ correctly elsewhere; notation defect only. Minor unchanged.
- **074** — Replace the mean-based `4(0.041)+0.012 ≈ 0.176 Ha` estimate with the exact five-veto coefficient sum **0.0644056 Ha** (dominant 0.041089377363 + 3× partner 0.003656000408 + single lane 0.012348216075; derived from wave-9 spin-blocked JW coefficients). Per-group mean is **0.0223726889 Ha**, not 0.0410894 (which is the dominant term); keep `69.957 mHa` distinct as E_arith−E_HF. Core contradiction/Medium unchanged.
- **089** — Table 7 writes `2^125 = 10^37` (2^125 = 4.2535295865×10^37 ≠ 10^37; nearest decade 10^38); Fig. 12 plots CDO annotation “10^37 states” on a `log10(time in seconds)` axis while the bar is at log10 t ≈ 21.63 (1.35×10^14 yr), not 37; Table 7 lacks a Bermudan classical entry and the Fig. 12 coral bar is absent; “grid dead at d≈5” is unquantified (N≈200 convention gives 200^5 = 3.2×10^11 cells → 3.2×10^-5 s at 10 PFLOP/s). Medium unchanged.
- **101** — Fig. 7 caption calls it “the same 97.5% CVA computation” while CVA is an expected-XVA adjustment, not a quantile; 97.5% elsewhere is VaR/ES/FRTB ES; the plotted governed level ~39.82 bp matches Table 8 ρ=+0.50 CVA 39.816447/39.816421, not a 97.5% tail statistic. Cross-ref 095. Minor unchanged.
- **109** — FAQ :4127–4131 says “every published quantum chemistry hardware result has an H2 entry,” contradicted by the companion’s own §16/Fig. 48 mixed list (BeH₂, N₂/[Fe-S], catalyst active space, H1 device) and Figure 48 caveat; add FAQ locator/universality wording. Minor unchanged.
- **143** — `WHY_THIS_IS_PROOF.md:56–59` says only “Lovász/contextuality integrality gap is strict (2<√5)”, not the literal `ϑ(C5)=√5>2=α(C5)` formula (that formula appears in companion [3] :2304–2307/:2524–2525 and the Lean docstring); the wave-10 addendum paraphrased. Substance/Minor unchanged.
- **144** — §2.2 heading :429, H2-2 QPE description :440–447; §2.3 list :451–453; prior “§2.2 :455–461” was off by section/lines. Substance/Minor unchanged.
- **008** — no edit needed (Table 15 94 vs Fig. 28 98 already covered; wave-11 duplicate).

## 5. Addenda/corrections to existing issues

The nine addenda/corrections in Section 4.1 (Issues 005, 021, 068, 074, 089, 101, 109, 143, 144) were appended as dated wave-11 sections; Issue 008 required no edit. No severity changed and no issue was merged or retracted. The Issue 149 finding arose from the same package as 050/143 and is calibrated Minor to avoid double-counting 050’s Medium package deficiency.

## 6. Limits

- Seed IQ internals, private QPU records, complete hardware circuits, full 300/10⁸-prior Riemann data, Lean toolchain builds, exact BeH₂ TS geometry, and [38]/[40] locators remain `[UNVERIFIED]` or outside the frozen corpus.
- Companion PDFs and extracted layout text were used as frozen; rendered-page checks were used where glyph/panel questions arose. Some heavy computations were not re-run in wave 11; verification relied on primary text and prior direct runs.
- The public repository remains public; wave-11 scratch cleanup follows the reviewed vault route.
