# Public data used in checks

Retrieved 2026-12-27. Raw third-party data are not redistributed in this repository; local copies were kept only in machine scratch. See [`PROVENANCE.md`](../PROVENANCE.md) for the complete source/rights inventory and [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md) for third-party notices.

## GB1 four-site fitness landscape

- Source: Wu et al., *Adaptation in protein fitness landscapes is facilitated by indirect paths*, eLife 5:e16965 (2016), DOI `10.7554/eLife.16965`.
- Used copy: FLIP's `splits/gb1/four_mutations_full_data.csv` from `https://raw.githubusercontent.com/J-SNACKKB/FLIP/main/splits/gb1/four_mutations_full_data.csv.zip`.
- `four_mutations_full_data.csv`: 149,361 rows; SHA-256 `14cfb23e04edcaf99daa106743782b9289c1c673fcb6193ed90f8f19d33755f3`, MD5 `3552548278d68cfbd529c854355bd003`; generates the 160,000-entry 20⁴ grid with 10,639 missing entries (6.65%).
- Observations: wild type VDGV fitness = 1.0; FWAA fitness = 8.76196565571 (unique observed maximum); 29,477 exact-zero fitness rows (19.73% of measured rows; 18.42% of full grid).
- Derived checks: raw mean-filled ANOVA fractions reproduce 0.185603/0.429308/0.308366/0.076723 and ≥3 share 0.385089; Box–Cox λ=−0.5 reproduces Table 17 only with an undocumented +0.01 shift; order≤3 OLS 80/20 test R² on a default NumPy seed-0 split is 0.8739 vs reported 0.8835; inverse-design argmax is WWLG, with FWAA rank 8.

## ARC-AGI-3 scorecard

- Record: `29cc8510-ad14-4966-919d-44b8b76d4e11`; published `2026-07-25T07:33:49Z`; API `https://arcprize.org/api/v3/scorecards/29cc8510-ad14-4966-919d-44b8b76d4e11`; JSON SHA-256 `1d367d8cf961530c5f80cc714b2204aef7d0f1a2d1fd47526848e9017f47cb1f`, MD5 `7ccd3bebf5575a4dd9a7b4643e38f7f9`.
- Verified: score 100; 25/25 environments; 183/183 levels; 6,921 actions; 17,135 baseline actions (2.4758×); 168/183 levels at cap 115; mean level score 112.3474; zero resets; one run per environment; final-five rows (DC22 6/422, SK48 8/377, S5I5 8/270, M0R0 6/223, LF52 10/716) sum to 38 levels and 2,008 actions.
- Limits: scorecard JSON contains outcomes/counts, not action traces, frame authenticity, per-run timestamps/order, or quantum-execution records. Seven of 183 levels score below 100 (bp35 L1 52.44, bp35 L2 92.16, ka59 L4 40.64, sc25 L6 79.72, sk48 L8 47.85, sp80 L3 20.66, su15 L7 64.00).

## PDB structures (RCSB)

Retrieved from `https://files.rcsb.org/download/<ID>.pdb`:

- KaiB: 2QKE (crystal, wild type, six chains A–F; chain A 98 observed Cα) and 5JYT (NMR, 20 models, fold-switch-stabilized mutant with five engineered substitutions Y8A/N29A/G89A/D91R/Y94A and C-terminal DYKDDDDK tag; core 98 Cα).
- Derived: 93/98 = 94.898% identity; 2QKE chain A vs 5JYT model 1 core-98 Kabsch RMSD = 9.21045 Å; 20-model mean 9.1745 Å (range 8.9936–9.3233 Å).
- Adenylate kinase: 4AKE, 1AKE, 1ANK, 1E4V, 1E4Y, 2ECK (two chains each = 12 chains); 4AKE–1AKE Cα RMSD = 7.1307 Å; Table 22 Pearson r = 0.98374, closed-only r = −0.5517, Spearman all-six = 0.029.
- FeMoCo context: 3U7Q; verified FeMo-co composition MoFe7S9C.

## Other public sources

- AlphaEvolve white paper: arXiv:2506.13131v1 (16 Jun 2025).
- AlphaEvolve mathematical exploration: Georgiev et al., arXiv:2511.02864v3 (2025); problem repository `google-deepmind/alphaevolve_repository_of_problems`; `sums_differences_problems.ipynb` U1 length 2003, max 1,040,200, |U−U|=807,667, |U+U|=93,803, raw log ratio 1.1880480401, Problem 6.44 bound 1.1479889.
- Bellec and Fritz, arXiv:2412.15179v5; bounds 0.400695 ≤ C ≤ 0.417 and conjecture that lower bound is exact. Post-publication Zaytsev–Bellec, arXiv:2611.29223 (22 Nov 2026), claim proof of the conjecture and Lean 4 formalization (abstract checked; proof not independently verified).
- Dream-RSI: arXiv:2609.14858v2; up to 162× fewer agent calls for Lasso vs SimpleTES, different-backbone caveat.
- Companion preprints: [1] Zenodo 20585365; [2] 22134167; [3] 22179463; [4] 22236207; [36] 22776953; retrieved texts used only in local scratch. All are `license: null`/all-rights-reserved and not redistributed; checksums and dates are in `PROVENANCE.md`.
- Public supplements: notebook Zenodo 20680917 / byte-identical superseded 20681133 (CC BY 4.0); MillenniumLean v1 22225697 and v2 22226553 (CC BY 4.0; cited package is 22226553); prior public audit 22243473 (MIT; context only); same-author follow-up *Game Over* 25309463 (all rights reserved; context only). See `PROVENANCE.md`.
- OpenAI, *On the Navier–Stokes Millennium Prize Problem* (8 Sep 2026), `https://openai.com/index/navier-stokes-solution/`.
- DeepMind docs: AlphaFold 3 `performance.md`; AlphaFold `README.md` speed table; AlphaFold-Multimer v2.3 technical note.
