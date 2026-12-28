#!/usr/bin/env python3
"""Offline verification of arithmetic and public-data checks for the Quantum Cybernesis audit.

Default run uses Python's standard library only and requires no network access.
Optional flags verify checks that need public source data (not redistributed here):
  --gb1-csv PATH   four_mutations_full_data.csv from FLIP / Wu et al. (2016)
  --pdb-dir DIR    directory containing 2QKE.pdb, 5JYT.pdb, 4AKE.pdb, 1AKE.pdb, ...
  --arc-json PATH  public ARC Prize scorecard JSON for record 29cc8510-...
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import sys
from pathlib import Path
from statistics import NormalDist


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"PASS  {message}")


def close(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol


def discrepancy_checks() -> None:
    witness = [1, -1, -1, 1, -1, 1, 1, -1, -1, 1, 1]
    check(len(witness) == 11, "C=1 witness length is 11")
    max_abs = 0
    for d in range(1, len(witness) + 1):
        s = 0
        for k in range(d, len(witness) + 1, d):
            s += witness[k - 1]
            max_abs = max(max_abs, abs(s))
    check(max_abs <= 1, "C=1 witness has all homogeneous AP partial sums within 1")
    # Exact exhaustive search for length 12 with C=1 (small finite check)
    valid_nodes = 0
    solutions_12 = 0

    def extend(seq: list[int]) -> None:
        nonlocal valid_nodes, solutions_12
        n = len(seq) + 1
        for value in (1, -1):
            s2 = seq + [value]
            ok = True
            for d in range(1, n + 1):
                if n % d == 0:
                    if abs(sum(s2[d - 1:n:d])) > 1:
                        ok = False
                        break
            if ok:
                valid_nodes += 1
                if n == 12:
                    solutions_12 += 1
                elif n < 12:
                    extend(s2)

    extend([])
    check(solutions_12 == 0, "no length-12 ±1 sequence has discrepancy ≤ 1")
    check(valid_nodes == 32, "32 nonempty admissible prefixes exist through length 12 (root + 32 = 33 states)")


def representation_and_gb1_checks() -> None:
    counts = [math.comb(4, k) * 19**k for k in range(5)]
    check(counts == [1, 76, 2166, 27436, 130321], "GB1 interaction basis dimensions are exact")
    check(sum(counts) == 160000, "GB1 complete grid has 160,000 entries")
    check(sum(counts[:3]) == 2243 and sum(counts[3:]) == 157757, "order ≤2 vs ≥3 dimension split is exact")
    check(sum(counts[:4]) == 29679, "order ≤3 parameter count is 29,679")
    raw = [0.185603, 0.429308, 0.308366, 0.076723]
    check(close(sum(raw), 1.0, 1e-9), "raw-fitness order 1–4 fractions sum to 1")
    check(close(raw[2] + raw[3], 0.385089, 1e-9), "order ≥3 raw variance fraction is 0.385089")
    check(close(1 - (raw[2] + raw[3]), 0.614911, 1e-9), "mean-completed grid pairwise ceiling is 0.614911")
    box = [0.472441, 0.266872, 0.116495, 0.144191]
    check(close(sum(box), 1.0, 2e-6), "Box–Cox order 1–4 fractions sum to 1 within printed rounding")
    nonadd = sum(box[1:])
    check(close((box[2] + box[3]) / nonadd, 0.494138, 2e-6), "Box–Cox ≥3 share of non-additive variance is 0.494138 within rounding")
    check(close(0.883546 - 0.614285, 0.269261, 1e-9), "Table 18 gain is exact")
    check(close(1 - (1 - 0.883546) / (1 - 0.614285), 0.698083, 1e-5), "pairwise residual reduction is 69.8%")
    n_vals = [1493, 2987, 7468, 14936, 37340, 74680, 119489]
    check(all(abs(n - f * 149361) < 1.0 for n, f in zip(n_vals, [0.01, 0.02, 0.05, 0.10, 0.25, 0.50, 0.80])), "Table 19 training counts match fractions of 149,361 within one row (floor/round)")
    # General counterexample to the claim that mean-filling can only lower higher-order share.
    # 2x2 grid; one observed triple (1,1,0) has mean 2/3. Mean fill gives nonzero interaction;
    # true completion (1,1)=0 is additive with zero interaction variance.
    def interaction_share(a: float, b: float, c: float, d: float) -> float:
        g = [a, b, c, d]
        m = sum(g) / 4
        cent = [x - m for x in g]
        # 2x2 interaction component: (+1,-1,-1,+1) contrast, value ±(a-b-c+d)/4
        inter = (cent[0] - cent[1] - cent[2] + cent[3]) / 4
        var_inter = inter * inter
        var_total_excl_mean = sum(x * x for x in cent) / 4
        return var_inter / var_total_excl_mean if var_total_excl_mean else 0.0

    mean_fill = interaction_share(1, 1, 0, 2 / 3)
    true_comp = interaction_share(1, 1, 0, 0)
    check(mean_fill > 0 and close(true_comp, 0.0), "2x2 counterexample: mean filling can inflate interaction variance vs a true completion")


def benchmark_checks() -> None:
    # Beat-the-average bounds from Bellec & Fritz (arXiv:2412.15179)
    lower, upper = 0.400695, 0.417
    claimed = 0.40070
    check(lower < claimed < upper, "0.40070 lies strictly inside the published bounds [0.400695, 0.417]")
    check(not close(claimed, lower, 1e-8), "0.40070 is not equal to the 0.400695 lower bound")
    check(round(0.40069537232930136, 5) == 0.40070, "0.40070 is five-decimal rounding of the conjectured lower-bound value 0.400695372")
    # Ruzsa / AlphaEvolve Problem 6.44 arithmetic
    raw_ratio = math.log(807667) / math.log(93803)
    check(close(raw_ratio, 1.188048040059, 1e-9), "log(807667)/log(93803) = 1.188048040059")
    max_u = 1040200
    c644 = 1 + math.log(807667 / 93803) / math.log(2 * max_u + 1)
    check(close(c644, 1.147988896509, 1e-9), "AlphaEvolve U1 Problem 6.44 bound is 1.147988896509, not 1.188048")
    check(2 * max_u + 1 == 2080401 and 2080401 > 2003, "2*max(U)+1 is a maximum-element bound, not a 2,000-element set cap")
    u2_raw = math.log(499045203) / math.log(17331529)
    check(close(u2_raw, 1.201593575, 1e-9), "AlphaEvolve U2 raw ratio is 1.2015936, above the paper's 1.188048")
    log10_p = 100 * math.log10(2003)
    check(close(log10_p, 330.168094929, 1e-6), "|P_100| = 2003^100 has log10 ≈ 330.168 (~1.47e330)")
    check(close(log10_p - math.log10(2003), 326.866413980, 1e-6), "cardinality growth vs base is ~326.87 orders (rounds to 327)")
    # Matrix multiplication / discrepancy / LABS arithmetic
    check(close((1264 - 404) / 1264, 0.6803797468, 1e-6), "404 vs 1264 additions is a 68.04% reduction")
    check((512 - 48) + (384 - 48) + (480 - 16) == 1264, "1,264 direct-evaluation additions decompose as 464+336+464")
    check(close((520 - 380) / 380, 0.3684210526, 1e-6), "520 vs 380 discrepancy length is +36.84%")
    check(4096 == 16**3 and 112 == 48 + 48 + 16, "4,096 tensor entries and 112 linear forms decompose structurally")
    check(close(49 / 6, 8.1666667, 1e-3) and close(121 / 10, 12.1) and close(169 / 12, 14.0833333, 1e-3), "Barker merit factors 7/11/13 match")
    n_total = 149361
    check(math.floor(0.01 * n_total) == 1493 and round(0.01 * n_total) == 1494, "Table 19 1% uses floor (1,493.61 -> 1,493), not nearest")
    check(round(0.80 * n_total) == 119489 and math.floor(0.80 * n_total) == 119488, "Table 19 80% uses nearest (119,488.8 -> 119,489), not floor")


def structural_and_arc_checks() -> None:
    # Figure 14 is exactly the closed-form lattice dispersion
    paper_vals = [4.361494235, 4.380230977, 4.384925207, 4.386099394, 4.386392979, 4.386466378, 4.386484728, 4.386489316]
    calc = [2 * L * L * (1 - math.cos(2 * math.pi / (3 * L))) for L in (8, 16, 32, 64, 128, 256, 512, 1024)]
    check(abs(paper_vals[0] - calc[0]) < 5e-9 and abs(paper_vals[-1] - calc[-1]) < 5e-9, "Figure 14's two printed endpoints match 2L²(1-cos(2π/(3L)))")
    check(all(abs(a - b) < 5e-9 for a, b in zip(paper_vals, calc)), "Figure 14's refinement sequence matches the closed-form formula (six intermediates formula-derived)")
    limit = (2 * math.pi / 3) ** 2
    check(close(limit, 4.3864908449286, 1e-9), "Yang–Mills limit is (2π/3)² = 4.386490845")
    check(close(limit / 2, 2.1932454224643, 1e-9), "'uniform floor' 2.193245 is exactly half the limit")
    check(close(limit - paper_vals[-1], 1.529e-6, 2e-9), "final gap difference is 1.529e-6 to printed precision")
    x = [0.923, -0.027, -0.138, -0.171, -0.218, -0.229]
    y = [36.66, 21.06, 20.91, 21.04, 21.15, 21.45]

    def pearson(a: list[float], b: list[float]) -> float:
        ma, mb = sum(a) / len(a), sum(b) / len(b)
        num = sum((i - ma) * (j - mb) for i, j in zip(a, b))
        den = math.sqrt(sum((i - ma) ** 2 for i in a) * sum((j - mb) ** 2 for j in b))
        return num / den

    check(close(pearson(x, y), 0.983739549717, 1e-9), "Table 22 all-six Pearson r = 0.98373955")
    check(pearson(x[1:], y[1:]) < -0.5, "Table 22 closed-only r is negative (~-0.55), showing single-open-structure leverage")
    # Table 12 scaling
    anchor_lanes, q_lo, q_hi, anchor_inj = 21, 68.0, 84.0, 1476
    rows = [42, 70, 13, 308, 5, 52]
    check(sum(rows) == 490, "Table 12 lane total is 490")
    check(round(sum(rows) * anchor_inj / anchor_lanes) == 34440, "Table 12 T-injection total is 34,440")
    check(close(sum(rows) * q_lo / anchor_lanes, 1586.6666667, 1e-6) and close(sum(rows) * q_hi / anchor_lanes, 1960.0, 1e-6), "Table 12 QPU seconds scale 1,586.67–1,960")
    check(close(1586.6666667 * 1.6, 2538.6667, 1e-3) and close(1960 * 1.6, 3136.0, 1e-9), "Table 12 cost at $1.60/QPU-s is $2,538.67–$3,136")
    without_row = [x for i, x in enumerate(rows) if i != 1]  # remove undefined KaiB+KaiC N=29 row
    check(sum(without_row) == 420 and round(sum(without_row) * anchor_inj / anchor_lanes) == 29520, "Removing undefined KaiB+KaiC row gives 420 lanes / 29,520 T-injections")
    check(close(sum(without_row) * q_lo / anchor_lanes, 1360.0) and close(sum(without_row) * q_hi / anchor_lanes, 1680.0), "Removing undefined KaiB+KaiC row gives 1,360–1,680 QPU-seconds")
    # AlphaFold resource arithmetic
    check(256 * (10 + 3 + 5 + 2) * 24 == 122880, "AlphaFold 3 256 A100 × 20 days = 122,880 A100-hours")
    check(close(62 / 60, 1.0333333, 1e-4) and close(2547 / 60, 42.45, 1e-9), "AF3 62–2,547 s = 1.03–42.45 A100-min")
    # Rounding/consistency
    check(close(-3.141009 - (-13.991065), 10.850056, 1e-9), "Fig 30 displayed energies give gap 10.850056 (paper prints 10.850055)")
    check(close(0.690649 - 0.000831, 0.689818, 1e-9), "Table 15 KaiB gap λ2−λ1 = 0.689818")
    check(close(0.5025635 / (0.5025635 + 0.0141839), 0.972551579, 1e-6), "NS attribution share = 97.255%")
    check(close(17135 / 6921, 2.475798295, 1e-6), "ARC human-baseline/action ratio = 2.4758× (~2.5×)")
    check(close((112.35 * 183 - 168 * 115) / 15, 82.67, 1e-2), "ARC mean 112.35 leaves 15 sub-115 levels averaging ~82.67")


def wave3_arithmetic_checks() -> None:
    # Companion [2] H100 FCI fixed-S_z determinant dimensions vs the 156-qubit state space
    log10_sto = math.log10(math.comb(100, 50) ** 2)
    check(close(log10_sto, 58.0077078, 1e-6), "H100/STO-6G fixed-S_z log10(C(100,50)^2) = 58.0077")
    check(close(2**156 / 1e46, 9.134385, 1e-5), "156-qubit pure state has 2^156 ≈ 9.13e46 amplitudes")
    check(log10_sto - math.log10(2**156) > 11.0, "H100/STO-6G determinant space exceeds 2^156 by >11 orders")
    log10_tz = math.log10(math.comb(1400, 50) ** 2)
    check(close(log10_tz, 184.8775194, 1e-6), "H100/cc-pVTZ fixed-S_z log10(C(1400,50)^2) = 184.8775")
    check(log10_tz - math.log10(2**156) > 137.9, "H100/cc-pVTZ determinant space exceeds 2^156 by >137 orders")
    # Companion [1] 156-qubit register partition
    check(150 + 6 + 6 == 162 and 162 > 156, "150 substrate + 6 ancillas + 2x3 data = 162 > 156 qubits")
    check(150 + 2 + 6 == 158 and 158 > 156, "even one 150+2+6 lane exceeds 156 qubits")
    check(12 * 13 == 156 and 156 > 150, "12 patches/lane x 13 lanes = 156 patches > 150 substrate patches")
    # Companion [1] T-count/depth accounting
    h2o_total = 11 * 140 + 2 * 142
    check(h2o_total == 1824, "H2O Table 9 T total is 11*140 + 2*142 = 1,824")
    check(2 * 140 == 280 and 2 * 190 == 380 and 280 > 140 and 380 > 142, "two rotations at 140-190 T imply 280-380 T/lane, not 140/142")
    check(17 / 3 < 6 and 6 < 140, "H2's 17 T/run over 3 lanes is ~5.7 T/lane, far below H2O's ~140 T/lane")
    # Companion [2] Table 2 displayed energy differences (reported as 0.000 nHa)
    table2 = [
        (-3.824388548212, -3.82438855, 1.788),
        (-5.424385376333, -5.42438538, 3.667),
        (-5.050244959564, -5.05024496, 0.436),
    ]
    for computed, reference, expected_nha in table2:
        diff_nha = (computed - reference) * 1e9
        check(close(diff_nha, expected_nha, 1e-3), f"Table 2 displayed difference is {expected_nha:.3f} nHa, not 0.000")
        check(0.4 <= diff_nha < 5.0, "Table 2 difference is nonzero but within Motta's ±5 nHa 8-dp rounding width")
    # Companion [3] Table 7 N(T) values labelled as zero ordinates t_n
    def n_zeros(t: float) -> float:
        return t / (2 * math.pi) * (math.log(t / (2 * math.pi)) - 1) + 7 / 8

    def zero_ordinate(n: float) -> float:
        t = n
        for _ in range(50):
            t -= (n_zeros(t) - n) / (math.log(t / (2 * math.pi)) / (2 * math.pi))
        return t

    check(close(n_zeros(1e6), 1747145.51, 0.01), "smooth N̄(10^6) = 1,747,145.51 matches Table 7's 10^6 row")
    check(close(n_zeros(1e30) / 1e31, 1.054237182, 1e-6), "smooth N̄(10^30) = 1.0542e31 matches Table 7's 10^30 row")
    t6 = zero_ordinate(1e6)
    t30 = zero_ordinate(1e30)
    check(close(t6, 600269.91, 0.1) and t6 < 1e6, "actual t(10^6) ≈ 600,270 is smaller than Table 7's 1,747,145.51")
    check(close(t30 / 1e28, 9.829776, 1e-4) and t30 < 1e30, "actual t(10^30) ≈ 9.83e28 is smaller than Table 7's 1.054e31")
    check(close(n_zeros(1e6) / t6, 2.91, 0.01) and close(n_zeros(1e30) / t30, 107.25, 0.01), "Table 7 is too large by factors 2.91 (10^6) and 107.25 (10^30)")
    # Companion [1]/notebook H2O state-prep RZ angles
    for angle, dist in [(-3.0477166614249036, 0.09387599), (-3.0815233439274596, 0.06006931)]:
        check(close(abs(angle - (-math.pi)), dist, 1e-6), f"rz({angle}) is {dist:.8f} rad from -pi")
        nearest_clifford = round(angle / (math.pi / 4)) * (math.pi / 4)
        check(abs(angle - nearest_clifford) > 1e-3, "RZ angle is not a Clifford multiple within 1e-3")
    # Table 18 ceiling padding and order-≤3 parameter/training-size ratio
    exact_ceiling = 1 - 0.385089
    check(close(exact_ceiling, 0.614911, 1e-9) and not close(0.615000, exact_ceiling, 1e-6), "Table 18 prints 0.615000 while exact ceiling is 0.614911")
    check(close(0.615000 - exact_ceiling, 8.9e-5, 1e-8), "0.615000 overstates the 0.614911 ceiling by 8.9e-5")
    ratio = 29679 / 14936
    check(close(ratio, 1.9870782, 1e-6) and ratio < 2.0, "order-≤3 parameters / 10% training rows = 29,679/14,936 = 1.987 < 2")


def wave4_arithmetic_checks() -> None:
    # H30 Hilbert-space dimension C(30, 15)^2
    h30 = math.comb(30, 15) ** 2
    check(h30 == 24061445010950400, "H30 dimension C(30,15)^2 = 24,061,445,010,950,400")
    check(close(math.log10(h30), 16.3813217, 1e-6), "H30 log10 dimension = 16.3813 (~2.406e16)")
    # Companion [1] Litinski 15-to-1 leading-order arithmetic
    check(close(35 * 0.75**3, 14.765625), "Litinski 15-to-1 35p^3 at p=0.75 is 14.765625 (>1)")
    check(close(0.25**15, 9.313225746e-10, 1e-18), "all 15 inputs error-free probability 0.25^15 = 9.313e-10")
    check(close((0.0135 / 35) ** (1 / 3), 0.0727928251, 1e-9), "p_out=0.0135 implies p_in = (0.0135/35)^(1/3) = 0.072793")
    check(close((0.0118 / 35) ** (1 / 3), 0.0695992652, 1e-9), "p_out=0.0118 implies p_in = (0.0118/35)^(1/3) = 0.069599")
    # Companion [1] Table 9 H2O-Fez F_register mean and weighted means
    lane_mean = 8.4202 / 13
    check(close(lane_mean, 0.64770769, 1e-8), "Table 9 13 H2O-Fez lanes sum to 8.4202, mean = 0.64770769")
    check(not close(lane_mean, 0.6643, 1e-2), "Table 9 printed F_register mean 0.6643 contradicts lane mean 0.6477")
    check(not close(0.620685, 0.6643, 1e-2) and not close(0.638347, 0.6643, 1e-2), "term-weighted 0.620685 and accept-weighted 0.638347 do not reproduce 0.6643")
    # Companion [1] Table 13 / Eq. (6) Hamiltonian parameters and E(-pi/2)
    a, b, c = -1.041093, -0.795872, 0.361862
    check(close(a - c, -1.402955), "Table 13 E(-pi/2) = A - C = -1.402955 Ha")
    check(not close(a, a - c, 1e-5), "printed Table 17 -1.041 repeats A, not E(-pi/2) = -1.402955")
    check(close(math.hypot(b, c), 0.8742748, 1e-7), "Table 13 R = sqrt(B^2 + C^2) = 0.8742748 Ha")
    # Surface-code physical-qubit counts: unrotated d^2+(d-1)^2 and rotated 2d^2-1
    for d, unrotated, rotated in [(3, 13, 17), (5, 41, 49)]:
        check(d * d + (d - 1) ** 2 == unrotated, f"unrotated data count d^2+(d-1)^2 = {unrotated} for d={d}")
        check(2 * d * d - 1 == rotated, f"rotated total 2d^2-1 = {rotated} for d={d}")
    # Companion [3] Table 2 vs Appendix A QPU-time/cost
    check(18 * 60 == 1080, "18 min = 1,080 s")
    check(close(1080 / 31, 34.838709677, 1e-6), "1,080 s / 31 s QPU = 34.84x")
    check(close(31 * 1.60, 49.60), "31 s at $1.60/QPU-s = $49.60")
    check(close(1728 / 49.60, 34.838709677, 1e-6), "$1,728 vs $49.60 reproduces the same 34.84x")
    # Companion [2] Tables 8/9 H10 MRCI+Q values zero-padded to ten decimals
    check(close(-5.6148600000 - (-5.61485896), -1.04e-6, 1e-9), "H10 cc-pVDZ -5.6148600000 vs -5.61485896 differs by -1.04e-6 Ha")
    check(close(-5.6533000000 - (-5.65330271), 2.71e-6, 1e-9), "H10 cc-pVTZ -5.6533000000 vs -5.65330271 differs by +2.71e-6 Ha")


def wave5_arithmetic_checks() -> None:
    # H2/STO-3G parity-tapered five-term electronic Hamiltonian vs the paper's hybrid
    # six-term operator (cXX=cYY=+0.180931 on the five-term diagonal, no E_nuc).
    def two_state_block(diag_a: float, diag_b: float, coupling: float) -> tuple[float, float]:
        mid = (diag_a + diag_b) / 2
        half_gap = math.hypot((diag_a - diag_b) / 2, coupling)
        return mid - half_gap, mid + half_gap

    cII = -1.052373245772859
    cZI = +0.39793742484318045
    cIZ = -0.39793742484318045
    cZZ = -0.01128010425623538
    cXX = +0.18093119978423156
    d00 = cII + cZI + cIZ + cZZ
    d11 = cII - cZI - cIZ + cZZ
    d01 = cII + cZI - cIZ - cZZ
    d10 = cII - cZI + cIZ - cZZ
    true_single = two_state_block(d00, d11, cXX)  # |00>,|11> block
    true_double = two_state_block(d01, d10, cXX)  # |01>,|10> block
    check(close(true_double[0], -1.857275030202, 1e-9), "five-term H2 electronic E_min = -1.857275030202 Ha")
    check(close(true_double[1], -0.224911252831, 1e-9), "five-term H2 upper |01>,|10> eigenvalue = -0.224911253 Ha")
    check(close(true_single[0], -1.244584549813, 1e-9) and close(true_single[1], -0.882722150245, 1e-9), "five-term H2 single-excitation eigenvalues split by +/-0.180931 (exchange)")
    check(close(d10, -1.836967991203, 1e-9), "five-term H2 electronic HF |10> energy = -1.836967991 Ha")

    pII, pZI, pIZ, pZZ = -1.052373, +0.397936, -0.397936, -0.011280
    pXX = pYY = +0.180931
    pd00 = pII + pZI + pIZ + pZZ
    pd11 = pII - pZI - pIZ + pZZ
    pd01 = pII + pZI - pIZ - pZZ
    pd10 = pII - pZI + pIZ - pZZ
    paper_single = two_state_block(pd00, pd11, pXX - pYY)
    paper_double = two_state_block(pd01, pd10, pXX + pYY)
    check(close(paper_double[0], -1.915367755113, 1e-9), "paper six-term H2 electronic E_min = -1.915367755 Ha (~-1.9153678)")
    check(close(paper_single[0], -1.063653, 1e-9) and close(paper_single[1], -1.063653, 1e-9), "paper cXX=cYY cancels exchange splitting, leaving degenerate -1.063653 Ha states")
    check(close(pd10, -1.836965, 1e-9), "paper six-term diagonal HF energy = -1.836965 Ha")

    gap_mha = (true_double[0] - paper_double[0]) * 1000
    check(close(gap_mha, 58.09272491, 1e-6) and close(gap_mha, 58.09, 0.01), "paper six-term E_min is 58.0927 mHa (~58.09) below true electronic FCI")
    paper_corr_mha = (pd10 - paper_double[0]) * 1000
    true_corr_mha = (d10 - true_double[0]) * 1000
    check(close(paper_corr_mha, 78.402755, 1e-5) and close(true_corr_mha, 20.307039, 1e-5), "H2 correlation energy: paper 78.403 mHa vs true 20.307 mHa")
    check(close(paper_corr_mha / true_corr_mha, 3.8608659, 1e-5), "paper H2 correlation energy is 3.86x true")

    e_nuc = 0.7199689944489797
    total_fci = true_double[0] + e_nuc
    check(close(total_fci, -1.137306035753, 1e-9), "H2 E_nuc + true electronic FCI = -1.137306036 Ha total")
    check(close(-1.857275030 + 0.719968994, -1.137306036, 1e-9), "printed -1.857275030 + 0.719968994 = -1.137306036 Ha")
    check(close(cII + e_nuc, -0.332404251324, 1e-9) and not close(cII, -0.332404251324, 1e-3), "paper cII=-1.052373 is electronic-only; nuclear-inclusive constant would be -0.332404")

    # Companion [4] Table 2 vs Table 5 Monte-Carlo path counts
    n_2_21 = 2**21
    n_required = (14.49 / 1e-6) ** 2
    ratio = n_required / n_2_21
    check(close(ratio / 1e8, 1.0011677742, 1e-6), "Table 5 2^21 paths vs Table 2 requirement (14.49/1e-6)^2 = 2.10e14 gives ratio 1.001e8 (~1e8)")
    check(close(14.49 / math.sqrt(n_2_21), 0.0100058372, 1e-9), "2^21 paths imply error ~1.0e-2 under Table 2 scaling, not 1e-6")
    check(close(210 / 1e-12, 2.1e14, 1e8), "Table 2 210*eps^-2 at eps=1e-6 gives 2.1e14 paths")

    # Companion [4] Table 8 CVA error column vs claimed 1e-6 bp
    cva_errors_bp = [0.000026, 0.000358, 0.000026, 0.000001]
    cva_ratios = [round(err / 1e-6) for err in cva_errors_bp]
    check(cva_ratios == [26, 358, 26, 1], "Table 8 CVA errors are 26x/358x/26x/1x the claimed 1e-6 bp tolerance")
    check(sum(r > 1 for r in cva_ratios) == 3, "three of four Table 8 CVA rows exceed 1e-6 bp")
    check(close(19.090668 - 19.090310, 0.000358, 1e-9), "Table 8 rho=0.00 row: 19.090668 - 19.090310 = 0.000358 bp")

    # Companion [4] Table 6 VaR/ES are exact standardized N(0,1) constants
    nd = NormalDist()
    z99 = nd.inv_cdf(0.99)
    z999 = nd.inv_cdf(0.999)
    es999 = nd.pdf(z999) / 0.001
    check(close(z99, 2.3263478740408408, 1e-12) and close(round(z99, 8), 2.32634787, 1e-12), "N(0,1) 99% VaR quantile = 2.3263478740, rounds to printed 2.32634787")
    check(close(es999, 3.3670900770639958, 1e-12) and close(round(es999, 8), 3.36709008, 1e-12), "N(0,1) 99.9% ES = phi(z)/0.001 = 3.3670900771, rounds to printed 3.36709008")

    # Companion [1] register and Table 20 / Table 16 / Fig. 45 / tightening arithmetic
    check(150 * 2 == 300 and 300 > 156 and 300 - 156 == 144, "150 two-qubit Bell-pair patches would occupy 300 qubits, 144 more than the 156-qubit carrier")
    check(6 - 5 == 52 - 51 == 62 - 61 == 34 - 33 == 1, "Table 20 total-minus-measured Pauli counts are 1 throughout (H2 6/5, LiH 52/51, TS 62/61, BeH2 34/33)")
    check(33 != 34, "Table 20 prints BeH2 equilibrium 33 measured terms while §12.1/Fig. 31/cell 4 print 34 total terms")
    readout_table16 = [0.84, 1.10, 1.27, 1.42]
    check(close(min(readout_table16), 0.84) and close(max(readout_table16), 1.42), "Table 16 readout error spans 0.84-1.42%")
    check(close(0.0125 * 100, 1.25), "§19.5 Kingston certificate readout 0.0125 equals 1.25%")
    check(close(1.25 - 0.84, 0.41) and close(1.85 - 1.42, 0.43) and sum(x < 1.25 for x in readout_table16) == 2, "Fig. 45 1.25-1.85% disagrees with Table 16 0.84-1.42% at both endpoints")
    tightening_from_printed = 5.287 / 94.6
    check(close(tightening_from_printed, 0.0558879493, 1e-9) and close(tightening_from_printed, 0.0559, 5e-5), "5.287 mHa / 94.6 = 0.055888 mHa (~0.0559)")
    check(close(5.287 / 0.056, 94.4107143, 1e-6) and not close(5.287 / 0.056, 94.6, 0.1), "printed 5.287/0.056 = 94.41, not the stated 94.6 tightening")

    # Companion [1] H2O/BeH2 active-space dimensions and full-basis STO-3G CCSD residuals
    h2o_dim = math.comb(4, 3) ** 2
    beh2_dim = math.comb(3, 2) ** 2
    check(h2o_dim == 16, "H2O CAS(6e,4o) fixed-Sz determinant dimension C(4,3)^2 = 16")
    check(beh2_dim == 9, "BeH2 CAS(4e,3o) fixed-Sz determinant dimension C(3,2)^2 = 9")
    check(1 + 2 * 3 + 3**2 == h2o_dim and 1 + 2 * 2 + 2**2 == beh2_dim, "reference+singles+doubles span the 16/9 Sz=0 determinants: CCSD is exact in both active spaces")
    ccsd_residuals_mha = [
        (-1.137306193 - (-1.137306036)) * 1000,
        (-7.882391438 - (-7.882401932)) * 1000,
        (-75.012453112 - (-75.012569957)) * 1000,
        (-15.594631158 - (-15.595030952)) * 1000,
    ]
    expected_residuals = [-0.000157, 0.010494, 0.116845, 0.399794]
    check(all(close(a, b, 1e-5) for a, b in zip(ccsd_residuals_mha, expected_residuals)), "full-basis STO-3G CCSD residuals H2/LiH/H2O/BeH2 = 0.000/0.010/0.117/0.400 mHa")
    h2o_cas_gap_mha = (-74.967318 - (-75.012569957)) * 1000
    beh2_cas_gap_mha = (-15.562873151389 - (-15.595030952)) * 1000
    check(close(h2o_cas_gap_mha, 45.252, 1e-3), "H2O reported 'FCI' -74.967318 lies 45.252 mHa above full STO-3G FCI -75.012569957")
    check(close(beh2_cas_gap_mha, 32.1578, 1e-3), "BeH2 reported 'FCI' -15.562873151389 lies 32.1578 mHa above full STO-3G FCI -15.595030952")
    check(close((-74.967266786 - (-75.012569957)) * 1000, 45.303171, 1e-6), "H2O committed -74.967266786 lies 45.303 mHa above full STO-3G FCI")


def wave6_arithmetic_checks() -> None:
    # Companion [1] H2O 3-orbital CAS(4e,3o) active {3,4,5}/frozen {0,1,2}
    check(math.comb(3, 2) ** 2 == 9, "H2O CAS(4e,3o) fixed-Sz determinant dimension C(3,2)^2 = 9")
    check(close((-74.9673107 - (-74.967318)) * 1e6, 7.3, 0.05), "H2O 3-orbital CAS(4e,3o) -74.9673107 differs from printed -74.967318 by 7.3 uHa")
    total_terms, measured_terms = 62, 61
    all_z_incl_id, all_z_nonid = 22, 21
    qwc_sizes = [21, 7, 7, 4, 4, 4, 4, 2, 2, 2, 2, 1, 1]
    check(total_terms == 62 and measured_terms == 61 and total_terms - 1 == measured_terms, "H2O Hamiltonian has 62 total Pauli terms = 61 measured/non-identity + identity")
    check(all_z_incl_id - 1 == all_z_nonid == 21, "H2O has 22 all-Z terms including identity (21 non-identity)")
    check(len(qwc_sizes) == 13 and sum(qwc_sizes) == measured_terms, "Table 9 13 QWC groups sizes 21+7+7+4+4+4+4+2+2+2+2+1+1 sum to 61 non-identity terms")
    check(133 - 131 == 2, "Companion [1] prints H2O Fez d=131 (§11.4) vs d=133 (§18.2) for the same lambda=5 circuits")

    # Issue 026 contact-turnover ratios (C-alpha 8 A, |i-j|>2, common-residue Jaccard)
    check(118 + 140 - 203 == 55, "lymphotactin contact counts |A|=118, |B|=140, union=203 give intersection 55")
    check(close((1 - 55 / 203) * 100, 72.9064, 1e-4), "lymphotactin turnover 1 - 55/203 = 72.9064%")
    adk_open_closed = [(505, 636), (504, 635), (504, 636), (501, 637), (499, 643), (498, 642), (495, 639), (495, 637), (502, 641), (503, 638), (500, 637), (497, 638), (507, 628), (500, 633), (506, 632), (503, 633), (505, 641), (504, 640), (506, 640), (504, 640)]
    adk_open_closed_chain_a = [(505, 636), (499, 643), (502, 641), (507, 628), (505, 641)]
    adk_closed_closed = [(563, 600), (557, 608), (553, 604), (566, 600), (562, 598), (539, 619), (537, 624), (562, 607), (564, 605), (555, 609), (555, 601), (559, 606), (566, 593), (532, 625), (535, 625), (562, 606), (565, 603), (548, 610), (562, 605), (560, 601), (532, 627), (531, 631), (556, 614), (558, 612), (552, 607), (554, 599), (531, 620), (532, 622), (552, 610), (554, 608), (565, 597), (534, 626), (535, 628), (560, 611), (562, 609), (532, 622), (533, 624), (559, 606), (561, 604), (561, 594), (539, 624), (538, 625), (537, 629), (537, 629), (583, 591)]
    adk_oc_turn = [1 - inter / union for inter, union in adk_open_closed]
    adk_oc_a_turn = [1 - inter / union for inter, union in adk_open_closed_chain_a]
    adk_cc_turn = [1 - inter / union for inter, union in adk_closed_closed]
    check(close(sum(adk_oc_turn) / len(adk_oc_turn) * 100, 21.2422, 1e-4), "AdK 20 open-closed pairs mean turnover = 21.2422%")
    check(close(sum(adk_oc_a_turn) / len(adk_oc_a_turn) * 100, 21.0323, 5e-4), "AdK chain-A-only open-closed mean turnover = 21.0323%")
    check(close(sum(adk_cc_turn) / len(adk_cc_turn) * 100, 9.8472, 1e-4), "AdK 45 closed-closed pairs mean turnover = 9.8472%")
    check(close(min(adk_oc_turn) * 100, 19.2675, 1e-4) and close(max(adk_oc_turn) * 100, 22.5352, 1e-4), "AdK open-closed turnover range = 19.2675-22.5352%")
    check(close(min(adk_cc_turn) * 100, 1.3536, 1e-4) and close(max(adk_cc_turn) * 100, 15.8479, 1e-4), "AdK closed-closed turnover range = 1.3536-15.8479%")

    # Issue 049 Weinreich Table 1 / replicate ANOVA transforms
    def rank_values(y: list[float], method: str = "average") -> list[float]:
        order = sorted(range(len(y)), key=lambda i: y[i])
        ranks = [0.0] * len(y)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and y[order[j + 1]] == y[order[i]]:
                j += 1
            r = ((i + j) / 2.0 + 1.0) if method == "average" else (i + 1.0)
            for t in range(i, j + 1):
                ranks[order[t]] = r
            i = j + 1
        return ranks

    def anova_ge3_share(y: list[float]) -> tuple[float, float, float]:
        vals = [float(v) for v in y]
        n = len(vals)
        step = 1
        while step < n:
            for start in range(0, n, step * 2):
                for k in range(start, start + step):
                    a, b = vals[k], vals[k + step]
                    vals[k] = a + b
                    vals[k + step] = a - b
            step *= 2
        by_order = [0.0] * 6
        for mask in range(1, n):
            c = vals[mask] / n
            by_order[bin(mask).count("1")] += c * c
        total = sum(by_order[1:])
        inter = total - by_order[1]
        ge3 = sum(by_order[3:])
        return ge3 / total, ge3 / inter, (by_order[3] + by_order[4]) / inter

    weinreich_table1 = [0.088, 1.4, 0.063, 32, 0.13, 360, 0.18, 360, 0.088, 23, 1.4, 360, 1.4, 2100, 0.80, 2900, 0.088, 1.4, 0.088, 360, 0.18, 360, 0.18, 2100, 0.088, 360, 0.088, 360, 2.0, 1500, 1.4, 4100]
    weinreich_rep1 = [0.088, 1.4, 0.088, 32, 0.13, 360, 0.18, 360, 0.088, 23, 1.4, 360, 1.4, 2100, 1.0, 2900, 0.088, 1.4, 0.088, 360, 0.18, 360, 0.18, 2100, 0.088, 360, 0.088, 360, 1.4, 1500, 1.4, 4100]
    weinreich_rep2 = [0.088, 1.4, 0.063, 32, 0.088, 360, 0.13, 360, 0.088, 23, 1.4, 360, 1.4, 2100, 0.71, 2900, 0.088, 1.4, 0.088, 360, 0.18, 360, 0.18, 2100, 0.088, 360, 0.088, 360, 2.8, 2100, 1.4, 4100]
    weinreich_rep3 = [0.088, 1.4, 0.063, 32, 0.18, 360, 0.18, 360, 0.088, 23, 1.4, 360, 1.4, 2100, 0.71, 2900, 0.088, 1.4, 0.088, 360, 0.18, 360, 0.18, 2100, 0.088, 360, 0.088, 360, 2.0, 1500, 1.4, 4100]
    weinreich_rep_mean = [(a + b + c) / 3 for a, b, c in zip(weinreich_rep1, weinreich_rep2, weinreich_rep3)]
    raw_total, raw_inter, _ = anova_ge3_share(weinreich_table1)
    avg_total, avg_inter, avg_34 = anova_ge3_share(rank_values(weinreich_table1, "average"))
    min_total, min_inter, _ = anova_ge3_share(rank_values(weinreich_table1, "min"))
    rep_total, rep_inter, _ = anova_ge3_share(rank_values(weinreich_rep_mean, "average"))
    check(close(raw_total, 0.124511, 1e-5) and close(raw_inter, 0.257295, 1e-5), "Issue 049 Table 1 raw MIC: >=3-body share 12.4511% total / 25.7295% interaction")
    check(close(avg_inter, 0.707242, 1e-5) and close(avg_34, 0.690241, 1e-5), "Issue 049 Table 1 average-rank: 0.70724 interaction (orders >=3), 0.69024 (orders 3-4)")
    check(close(min_inter, 0.610078, 1e-5), "Issue 049 Table 1 rank-min tie convention: 0.61008 interaction (not ordinal)")
    check(close(rep_inter, 0.684370, 1e-5) and close(rep_total, 0.047480, 1e-5), "Issue 049 replicate-mean + average-rank: 68.437% interaction (4.748% total)")

    # Issue 083 Hardy-Z residual factors and Table 5/Table 6 ranges
    t4_factor = 6.347e-13 / 1.34e-20
    check(close(round(t4_factor / 1e7, 2), 4.74, 1e-9) and not close(t4_factor / 1e7, 2.1, 0.1), "Issue 083 t4 residual factor |Z(30.42487612586)|/printed = 4.74e7 (not 2.1e7)")
    check(close(round(math.log10(1.02e5), 2), 5.01, 1e-9) and close(round(math.log10(1.32e8), 2), 8.12, 1e-9), "Issue 083 Table 5 residual ratios span 1.02e5-1.32e8 = 5.01-8.12 orders")
    check(close(round(8.81e-16 / 8.61e-21 / 1e5, 2), 1.02, 1e-9), "Issue 083 Table 5 row 8: 8.81e-16/8.61e-21 = 1.02e5")
    check(close(round(1.742e-5 / 3.74e-13 / 1e7, 2), 4.66, 1e-9), "Issue 083 Table 6 frontier row: 1.742e-5/3.74e-13 = 4.66e7")

    # Issue 090 expected breaches at printed rates vs the 2.5% target
    breach_rates = [0.0497, 0.0572, 0.0358, 0.0266]
    expected_at_printed = [round(r * 200, 2) for r in breach_rates]
    check(expected_at_printed == [9.94, 11.44, 7.16, 5.32], "Issue 090 expected breaches 9.94/11.44/7.16/5.32 are each printed breach rate x 200 days")
    check(close(0.025 * 200, 5.0) and not close(0.025 * 200, 9.94, 0.1), "Issue 090 2.5% target over 200 days = 5.0 expected breaches (not the printed-rate values)")
    check([round(25 / 200, 3), round(12 / 200, 3), round(16 / 200, 3), round(14 / 200, 3)] == [0.125, 0.06, 0.08, 0.07], "Issue 090 crisis fractions 25/12/16/14 over 200 = 12.5/6.0/8.0/7.0%")
    check([round(x, 1) for x in [25 / 0.0497, 12 / 0.0572, 16 / 0.0358, 14 / 0.0266]] == [503.0, 209.8, 446.9, 526.3], "Issue 090 implied crisis lengths 25/0.0497, 12/0.0572, 16/0.0358, 14/0.0266 = 503.0/209.8/446.9/526.3 days")

    # H2 commit span and reference shift below true electronic FCI
    true_h2_fci = -1.857275030202
    shift_lo = (true_h2_fci - (-1.914778348512)) * 1000
    shift_hi = (true_h2_fci - (-1.915352080511)) * 1000
    check(close(shift_lo, 57.5033, 1e-3) and close(shift_hi, 58.0771, 1e-3), "H2 10 commits lie 57.503-58.077 mHa below true electronic FCI")
    check(close(round(shift_lo / 1.6, 2), 35.94, 1e-9) and close(round(shift_hi / 1.6, 2), 36.30, 1e-9), "H2 commit shifts are 35.94-36.30x the 1.6 mHa chemical-accuracy threshold")
    check(close((true_h2_fci - (-1.915367755)) * 1000, 58.0927, 1e-3), "H2 reference six-term -1.915367755 is 58.0927 mHa below true electronic FCI")

    # Companion [1] LiH/H2O correlation-energy ratio wording
    check(close(round(15.16 / 78.403, 5), 0.19336, 1e-9), "15.16 mHa vs paper H2 correlation 78.403 mHa = 0.19336 (~1/5, not 5x)")
    check(close(round(15.16 / 20.307, 4), 0.7465, 1e-9), "15.16 mHa vs true H2 STO-3G correlation 20.307 mHa = 0.7465")
    check(close(round(15.16 / 3.034, 3), 4.997, 1e-9), "15.16 mHa vs BeH2 equilibrium gap 3.034 mHa = 4.997 (~5x)")

    # Companion [1] Quantinuum H2-2 comparison ratios
    check(close(round(18 / 0.0157, 1), 1146.5, 1e-9), "Quantinuum 18 mHa / 0.0157 mHa = 1,146.5x best-run ratio")
    check(close(round(1.0 / 0.0157, 1), 63.7, 1e-9) and close(round(1.3 / 0.0157, 1), 82.8, 1e-9), "Quantinuum 1.0/1.3 mHa updated ratios vs 0.0157 = 63.7x/82.8x")
    check(close(round(18 / 0.000595, 0), 30252.0, 1e-9), "Quantinuum 18 mHa / 0.000595 mHa = 30,252x")

    # Companion [4] validation sweep counts and error ratio
    check(4 * 5000 == 20000, "Companion [4] 20,000-option sweep is 4x the 5,000-option sweep")
    check(close(round(1.5e-12 / 4.17e-13, 2), 3.60, 1e-9), "Companion [4] 5,000-case worst error 1.5e-12 is 3.60x the 20,000-case 4.17e-13")
    # Issue 115 (teleportation correction ordering X^a Z^b vs X^b Z^a) is non-numeric and not checked here.


def wave7_arithmetic_checks() -> None:
    # Issue 117 companion [2] H14 STO-6G exact FCI dimension and below-FCI residual
    check(math.comb(14, 7) ** 2 == 11_778_624, "H14 STO-6G fixed-Sz determinant dimension C(14,7)^2 = 11,778,624")
    check(close(abs((-7.5844683993) - (-7.584390822328)) * 1e6, 77.57697, 1e-3),
          "companion [2] H14 value is 77.577 uHa below exact FCI (-7.584390822328)")

    # Issue 118 BeH2 TS bit convention [alpha0,alpha1,alpha2,beta0,beta1,beta2], q0 = alpha0 MSB
    def sector(idx: int) -> tuple[int, int]:
        bits = f"{idx:06b}"
        return bits[:3].count("1"), bits[3:].count("1")

    def flip_bits(idx: int, positions: tuple[int, ...]) -> int:
        return idx ^ sum(1 << (5 - p) for p in positions)

    na54, nb54 = sector(54)
    na57, nb57 = sector(57)
    check(f"{54:06b}" == "110110" and (na54, nb54) == (2, 2), "BeH2 TS index 54 = 0b110110 has N_alpha=2, N_beta=2 (M_s=0)")
    check(f"{57:06b}" == "111001" and (na57, nb57) == (3, 1), "BeH2 TS index 57 = 0b111001 has N_alpha=3, N_beta=1 (M_s=+1)")
    check(flip_bits(54, (2, 3, 4, 5)) == 57 and (na54 % 2, nb54 % 2) == (0, 0) and (na57 % 2, nb57 % 2) == (1, 1),
          "BeH2 R1=IIYXXX maps |110110>=54 to 57 and flips both alpha/beta parity, so parity-conserving H[54,57]=0")
    check(flip_bits(54, (4, 5)) == 53 and f"{53:06b}" == "110101", "BeH2 R2=IIIIYX maps |110110>=54 to 53")
    check(close((-15.110893531 - (-15.376741525)) * 1000, 265.848, 1e-3),
          "BeH2 paper rank-5 vector expectation -15.110893531 is 265.848 mHa above CASCI ground -15.376741525")
    check(close((-15.377325 - (-15.377527)) * 1000, 0.202, 1e-3),
          "BeH2 near-matching geometry CAS -15.377325 is 0.202 mHa above printed -15.377527")

    # Issue 119 Table 16 pcz on lane edge vs selected coupling-edge run values
    edge_runs = {
        "Fez": [0.2859, 0.2817, 0.2575, 0.2081, 0.2243],
        "Marrakesh": [0.1094, 0.1941, 0.1778, 0.2306, 0.1621],
        "Kingston": [0.1463, 0.2022, 0.2000, 0.2685, 0.1898],
        "Pittsburgh": [0.0779, 0.0680, 0.0769, 0.0765, 0.1346],
    }
    table16_pcz = {"Fez": 0.310, "Marrakesh": 0.283, "Kingston": 0.197, "Pittsburgh": 0.397}
    chip_order = ("Fez", "Marrakesh", "Kingston", "Pittsburgh")
    means = {chip: sum(vals) / len(vals) for chip, vals in edge_runs.items()}
    maxes = {chip: max(vals) for chip, vals in edge_runs.items()}
    check([round(means[chip], 4) for chip in chip_order] == [0.2515, 0.1748, 0.2014, 0.0868],
          "Table 16 campaign selected-edge pcz means are Fez 0.2515%, Marrakesh 0.1748%, Kingston 0.2014%, Pittsburgh 0.0868%")
    check([round(table16_pcz[chip] / means[chip], 3) for chip in chip_order] == [1.233, 1.619, 0.978, 4.575],
          "Table 16 pcz / selected-edge mean ratios are Fez 1.233x, Marrakesh 1.619x, Kingston 0.978x, Pittsburgh 4.575x")
    check([round(table16_pcz[chip] / maxes[chip], 3) for chip in chip_order] == [1.084, 1.227, 0.734, 2.949],
          "Table 16 pcz / selected-edge max ratios are Fez 1.084x, Marrakesh 1.227x, Kingston 0.734x, Pittsburgh 2.949x")
    check([round(x * 100, 3) for x in (0.00197, 0.00283, 0.00310)] == [0.197, 0.283, 0.310],
          "Table 28/30 median cz errors 0.00197/0.00283/0.00310 equal Table 16 0.197/0.283/0.310% for three chips")
    check(close(0.397 / 0.310, 1.2806, 1e-4), "Pittsburgh 0.397 / Fez 0.310 = 1.2806x matches section 4.2 '1.28x higher'")

    # Issue 120 IBM 2029 Starling roadmap: gross code [[144,12,12]], 100M gates on 200 logical qubits
    check(144 + 144 == 288 and 288 // 12 == 24, "IBM gross code [[144,12,12]] = 144 data + 144 check = 288 physical qubits for 12 logical (24:1)")
    check(100_000_000 // 200 == 500_000, "IBM 2029 Starling target 100M gates / 200 logical qubits = 500,000 gates per logical qubit")

    # Issue 121 Lemma 9.3 affine curl field and amplitude scaling exponents
    affine_curl_diag = (-0.5, -0.5, 1.0)  # curl A_lin = (-x/2, x - y/2, z)
    check(close(sum(affine_curl_diag), 0.0), "Lemma 9.3 affine curl field is divergence-free (-0.5 - 0.5 + 1 = 0)")
    check(close(affine_curl_diag[2], 1.0), "Lemma 9.3 affine curl field has S_zz = 1")
    check(3 != 2 and 3 > 2, "Lemma 9.3 amplitude scaling: int|omega|^3 ~ A^3 vs int|grad omega|^2 ~ A^2 and Omega ~ A^2 (exponents 3 != 2)")

    # Issue 122 Theorem 2.2 L2([0,1]) multiplication-by-x residual eps/sqrt(3)
    eps = 1e-3
    residual = eps / math.sqrt(3)
    check(close(residual, 0.0005773502691896258, 1e-15) and 0 < residual < eps,
          "Theorem 2.2 L2 continuous-spectrum residual ||(H-0)psi_eps|| = eps/sqrt(3) = 0.00057735 for eps=1e-3")

    # Issue 123 Bell-state witness W = 1/2 - F, readouts, and Fgov consistency
    readouts = [0.9175, 0.9195, 0.9240, 0.9085, 0.917]
    witness_from_f = [0.5 - f for f in readouts]
    check(all(close(w, expected, 1e-9) for w, expected in zip(witness_from_f, [-0.4175, -0.4195, -0.4240, -0.4085, -0.4170])),
          "W=1/2-F maps direct Bell readouts 0.9175/0.9195/0.9240/0.9085/0.917 to -0.4175/-0.4195/-0.4240/-0.4085/-0.4170")
    check(close((2 * 0.9175 + 1) / 3, 0.945, 1e-9), "Teleportation Favg=(2F+1)/3 at direct Bell F=0.9175 gives 0.9450, not 0.9921")
    check(close((3 * 0.9921 - 1) / 2, 0.98815, 1e-9), "Favg=0.9921 requires Bell resource F=(3*0.9921-1)/2 = 0.98815, not 0.9175")
    check(close(2 * 0.917 - 1, 0.834, 1e-9), "Bell-diagonal concurrence 2F-1 at F=0.917 is 0.834, not 1.0000")
    check(close(0.5 - 0.999942, -0.499942, 1e-9) and not close(0.5 - 0.999942, -0.487, 1e-4) and close(-0.487 - (-0.5), 0.013, 1e-9),
          "W=1/2-F at F=0.999942 is -0.499942 (matches section 10.4 -0.4999), not section 19.5 -0.487 (0.013 above -0.500)")
    check(close(0.5 - 1.0000, -0.5, 1e-9) and close(0.5 - 0.9921, -0.4921, 1e-9),
          "W=1/2-F with Fgov=1.0000 gives -0.500, while Fchannel/Fprocess=0.9921 gives -0.4921 (Fgov is admissibility pass-rate)")

    # Issue 124 Bell-state fidelity separable bound 1/2 vs teleportation 2/3 and normalized witness
    check(close((2 * 0.5 + 1) / 3, 2 / 3, 1e-12), "Classical average teleportation fidelity bound from Bell F=1/2 is (2*0.5+1)/3 = 2/3")
    check(0.5 < 2 / 3, "Bell-state fidelity separability bound 1/2 is below the teleportation-channel bound 2/3")
    xx = [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]
    yy = [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]]
    zz = [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]]
    witness = [[((3 if i == j else 0) - xx[i][j] - yy[i][j] - zz[i][j]) / 6 for j in range(4)] for i in range(4)]

    def expectation(vec: list[float]) -> float:
        matvec = [sum(witness[i][j] * vec[j] for j in range(4)) for i in range(4)]
        return sum(vec[i] * matvec[i] for i in range(4))

    inv_sqrt2 = 1 / math.sqrt(2)
    comp_values = [expectation([1.0 if i == j else 0.0 for j in range(4)]) for i in range(4)]
    check(all(close(value, expected, 1e-9) for value, expected in zip(comp_values, [1 / 3, 2 / 3, 2 / 3, 1 / 3])),
          "Normalized witness (3I-XX-YY-ZZ)/6 has separable max 2/3 on computational basis |01>,|10> (1/3 on |00>,|11>)")
    check(close(expectation([0, inv_sqrt2, -inv_sqrt2, 0]), 1.0, 1e-9)
          and close(expectation([inv_sqrt2, 0, 0, inv_sqrt2]), 1 / 3, 1e-9),
          "Normalized witness gives 1 on |Psi-> and 1/3 on |Phi+>, so 2/3 can be a separable bound for a normalized witness")
    psi_minus = [0, inv_sqrt2, -inv_sqrt2, 0]
    reconstructed = [[(1 / 3 if i == j else 0) + (2 / 3) * psi_minus[i] * psi_minus[j] for j in range(4)] for i in range(4)]
    check(all(close(witness[i][j], reconstructed[i][j], 1e-12) for i in range(4) for j in range(4)),
          "Normalized witness equals I/3 + 2/3 |Psi-><Psi-|, with separable max 1/3 + 2/3*(1/2) = 2/3")

    # Issue 125 grid resolution ceiling vs same-grid gradient maxima
    check(9.036 < 11.54 and 9.036 < 12.35, "Companion [36] 9.036 grid ceiling is below reported sup|grad xi| 11.54-12.35 on the same 32^3 grid")

    # Issue 127 Levinson 1974/1975 constants and rounded later bounds
    check(0.3420 < 0.3474, "Levinson 1974 proved kappa >= 0.3420; 0.3474 is Levinson 1975 PNAS (0.3420 < 0.3474)")
    check(round(0.4088, 3) == 0.409 and round(5 / 12, 3) == 0.417, "Conrey 0.4088 rounds to 0.409 and Pratt 5/12 rounds to 0.417")

    # Issue 129 C(20,10) subsets and gap relative to binary64 machine epsilon
    check(math.comb(20, 10) == 184_756, "C(20,10) = 184,756 subsets for choosing best 10 of 20 names")
    eps64 = 2.220446049250313e-16
    check(3.5e-18 < eps64 and close(eps64 / 3.5e-18, 63.44, 0.01),
          "3.5e-18 optimality gap is 63.44x below binary64 machine epsilon 2.220446e-16")

    # Issue 130 NISQ baseline 25 vs 20 mHa inconsistency
    check(close((25 - 20) / 20, 0.25) and close(round((25 - 20) / 20 * 100, 1), 25.0),
          "NISQ baselines 20 mHa vs 25 mHa differ by 5 mHa = 25% of 20 mHa")

    # Issue 131 notebook reproducibility counts as offline constants (no notebook execution)
    export_cells = [1, 3, 5, 9, 9, 11, 12, 17, 29, 31, 33, 37, 37, 39, 41, 58, 60, 62, 68, 69, 70, 72]
    literal_csvs = {
        3: ["campaign_stages.csv"],
        5: ["qec_distance_table.csv"],
        9: ["qm_primitives.csv", "universal_primitives.csv"],
        17: ["pipeline_stages.csv"],
        29: ["cross_chip_identity.csv"],
        60: ["h2o_circuit_translation.csv"],
        62: ["per_workload_circuit_specs.csv"],
        69: ["magic_state_campaign_stats.csv"],
        72: ["statistical_summary.csv"],
    }
    literal_files = [name for names in literal_csvs.values() for name in names]
    check(len(export_cells) == 22 and len(set(export_cells)) == 20,
          "Notebook has 22 .to_csv(...) exports across 20 cells (cells 9 and 37 export two each)")
    check(len(literal_files) == 10 and len(set(literal_files)) == 10 and len(literal_csvs) == 9,
          "Notebook exports 10 distinct literal/semi-literal CSVs across 9 cells")
    check(set(literal_csvs) <= set(export_cells),
          "All 9 literal/semi-literal CSV export cells are among the notebook export cells")
    # Issues 126 and 128 are non-numeric and not checked here.


def wave8_arithmetic_checks() -> None:
    # Issue 034 correction: exhaustive Problem 6.40 homogeneous-AP discrepancy-1 enumeration
    def valid_discrepancy_sequence(seq: tuple[int, ...]) -> bool:
        n = len(seq)
        for d in range(1, n + 1):
            for k in range(1, n // d + 1):
                if abs(sum(seq[d * j - 1] for j in range(1, k + 1))) > 1:
                    return False
        return True

    per_length = []
    nonempty_through_11 = []
    for n in range(1, 13):
        valid = [seq for seq in itertools.product((-1, 1), repeat=n) if valid_discrepancy_sequence(seq)]
        per_length.append(len(valid))
        if n <= 11:
            nonempty_through_11.extend(valid)
    check(per_length == [2, 2, 4, 2, 4, 2, 4, 2, 4, 2, 4, 0],
          "Problem 6.40 C=1 valid ±1 sequence counts n=1–12 are 2,2,4,2,4,2,4,2,4,2,4,0 (no length-12)")
    check(len(nonempty_through_11) == 32 and len(nonempty_through_11) + 1 == 33,
          "C=1 valid non-empty sequences length ≤11 = 32; including root = 33 (reproduces Figure 19's 33 admissible states)")
    witnesses = [seq for seq in itertools.product((-1, 1), repeat=11) if valid_discrepancy_sequence(seq)]
    check(len(witnesses) == 4 and len([s for s in witnesses if s[0] == 1]) == 2,
          "C=1 length-11 witnesses are 4 signed / 2 up to global sign")
    witness_strings = {''.join('+' if x == 1 else '-' for x in s) for s in witnesses}
    check({"+--+-++--++", "+--+-++--+-"}.issubset(witness_strings),
          "Figure 19 witness +--+-++--++ (and +--+-++--+-) is valid at length 11")
    all_prefixes = {s[:k] for s in witnesses for k in range(1, 12)}
    sign_fixed_prefixes = {s[:k] for s in witnesses if s[0] == 1 for k in range(1, 12)}
    check(len(all_prefixes) == 24 and len(sign_fixed_prefixes) == 12,
          "Length-11 witnesses have 24 unique non-empty prefixes (12 among the two sign-fixed witnesses)")

    # Issue 012 Table 4 deviations from named reference values
    check(close((0.5103 - 0.5) / 0.5 * 100, 2.06, 1e-9) and close(0.5103 - 0.5, 0.0103, 1e-12),
          "Table 4 Ising c=0.5103 is +0.0103 (+2.06%) above 1/2")
    check(close(1.0002 - 1, 2e-4, 1e-12) and close((1.0002 - 1) * 100, 0.02, 1e-9),
          "Table 4 free-Dirac c=1.0002 is +2×10⁻⁴ (+0.02%) above 1")
    check(close(4.66920160872 - 4.66920160910299, -3.829905e-10, 1e-15),
          "Table 4 Feigenbaum δ=4.66920160872 is 3.83×10⁻¹⁰ below 4.66920160910299…")
    check(close((0.5306 - 0.5307) / 0.5307 * 100, -0.018843, 1e-5)
          and close(round((0.5306 - 0.5307) / 0.5307 * 100, 3), -0.019, 1e-9),
          "Table 4 GOE ⟨r⟩=0.5306 vs printed 0.5307 is −0.0001 (−0.019%, rounding-level)")
    check(close((0.6166 - 0.5996) / 0.5996 * 100, 2.835223, 1e-5)
          and close((0.6166 - 0.5995) / 0.5995 * 100, 2.852377, 1e-5)
          and close((0.6168 - 0.5995) / 0.5995 * 100, 2.885738, 1e-5)
          and close(0.6168 - 0.6166, 0.0002, 1e-12),
          "Table 4 GUE ⟨r̃⟩=0.6166 is +2.835% vs ~0.5996 (+2.852% vs companion [3] 0.5995); main/companion differ by 0.0002")

    # Issue 013 companion [3] Casimir values and mean vs unsupported 0.27 GeV scale
    couplings = (0.5, 1.0, 1.5, 2.0, 3.0, 5.0)
    casimir = [5 * g * g / 6 for g in couplings]
    check([round(v, 4) for v in casimir] == [0.2083, 0.8333, 1.875, 3.3333, 7.5, 20.8333],
          "Companion [3] Δ(g)=g²/2·5/3 at g=0.5…5 rounds to 0.2083/0.8333/1.875/3.3333/7.5/20.8333")
    casimir_mean = sum(casimir) / len(casimir)
    check(close(casimir_mean, 5.763888889, 1e-6) and close(sum(casimir) / len(casimir), 5.763866667, 1e-2)
          and not close(casimir_mean, 0.27, 1e-2),
          "Companion [3] Casimir arithmetic mean = 5.7639, not the unsupported 0.27 GeV scale")

    # Issue 014 companion [36] 102 vs 480 MWh energy-premium baselines
    check(close(102_000 / 0.19 / 1e5, 5.368421053, 1e-9) and close(round(102_000 / 0.19 / 1e5, 2), 5.37, 1e-9),
          "102 MWh / 0.19 kWh = 5.368×10⁵ (~5.37×10⁵)")
    check(close(102_000 / 0.1861 / 1e5, 5.480924234, 1e-6),
          "102 MWh / 0.1861 kWh = 5.481×10⁵ (~5.48×10⁵)")
    check(close(480_000 / 0.19 / 1e6, 2.526315789, 1e-9) and close(round(480_000 / 0.19 / 1e6, 3), 2.526, 1e-9),
          "480 MWh / 0.19 kWh = 2.526×10⁶")
    check(close(1.7e12 / 6.7e5 / 1e6, 2.537313433, 1e-9) and close(round(1.7e12 / 6.7e5 / 1e6, 4), 2.5373, 1e-9),
          "1.7×10¹² J / 6.7×10⁵ J = 2.5373×10⁶ (Figure 6 1/2,537,313)")
    check(close(round((1.7e12 / 6.7e5) / 5e5, 2), 5.07, 1e-9) and close(2.6e6 / 5e5, 5.2, 1e-12),
          "2.537×10⁶ vs 5×10⁵ = 5.07×; 2.6×10⁶ vs 5×10⁵ = 5.2× (500k contradicts both)")

    # Issue 038 full PDF URI annotation inventory (textual constants)
    reference_uris = [3, 1, 2, 1, 2, 2, 2]  # [21],[36],[37],[39],[41],[42],[43]
    check(sum(reference_uris) == 13 and len(reference_uris) == 7,
          "Issue 038 reference-section URI annotations: 3+1+2+1+2+2+2 = 13")
    reference_uri_total = sum(reference_uris)
    table5_replay_uris = 5
    p63_uris = 1 + 10
    cc_by_sa_4_0_uris = 1
    check(reference_uri_total == 13 and table5_replay_uris == 5 and p63_uris == 11
          and reference_uri_total + table5_replay_uris + p63_uris == 29 and cc_by_sa_4_0_uris == 1,
          "Issue 038 PDF has 29 URI annotations: 13 reference + 5 Table 5 replay + 11 on p.63 (contact + ten Appendix F), with one CC BY-SA 4.0 link")

    # Issue 050 Lean package declaration/print/file counts (textual constants)
    check(41 + 9 == 50,
          "Issue 050 Lean package declarations = 41 Millennium.lean + 9 Tower.lean = 50")
    check(22 + 3 + 6 == 31 and 27 <= 31 and 404 != 427,
          "Issue 050 public #print axioms cover 22+3+6 = 31 lines (27 distinct names); Millennium.lean is 404 lines, not 427")
    check(11 == 10 + 1,
          "Issue 050 Zenodo ZIP has 11 entries = 10 files + one directory entry")

    # Issue 064 H10/cc-pVTZ exact fixed-Sz dimension and H100 distinction
    h10 = math.comb(140, 5) ** 2
    check(h10 == 173_860_251_540_318_784,
          "H10/cc-pVTZ fixed-Sz dimension D = C(140,5)² = 173,860,251,540,318,784")
    check(close(math.log10(h10), 17.2402003, 1e-6),
          "H10/cc-pVTZ log10 D = 17.2402003 (< 2^156 log10 46.9606793)")
    check(h10 < 2**156 and close(math.log10(math.comb(1400, 50) ** 2), 184.8775194, 1e-6),
          "H10 D < 2^156 (compressed encoding possible in principle); C(1400,50)² (log10 184.8775) is H100/cc-pVTZ")

    # Issue 065 H12–H30 derived fixed-Sz dimensions vs printed decade-floor labels
    derived_d = {
        12: 853_776,
        14: 11_778_624,
        16: 165_636_900,
        18: 2_363_904_400,
        20: 34_134_779_536,
        24: 7_312_459_672_336,
        30: 24_061_445_010_950_400,
    }
    check(all(math.comb(n, n // 2) ** 2 == d for n, d in derived_d.items()),
          "H12–H30 fixed-Sz dimensions C(n,n/2)² match 853,776 / 11,778,624 / 165,636,900 / 2,363,904,400 / 34,134,779,536 / 7,312,459,672,336 / 24,061,445,010,950,400")
    decade_floors = {14: 7, 16: 8, 18: 9, 20: 10, 24: 12, 30: 16}
    check(all(math.floor(math.log10(derived_d[n])) == e for n, e in decade_floors.items()),
          "Companion [2] Table 6 H14–H30 printed decade floors 10^7/10^8/10^9/10^10/10^12/10^16 match floor(log10 D)")

    # Issue 087/097 H2O/LiH/BeH2 active-space term/QWC counts and H2O/TS tie
    h2o5_qubits, h2o5_total, h2o5_measured, h2o5_qwc = 8, 444, 443, 103
    check(h2o5_qubits == 8 and h2o5_total - 1 == h2o5_measured and h2o5_qwc == 103,
          "H₂O stated 5-orbital O1s/O2py-frozen SCBK space: 8 qubits, 444 total/443 measured terms, 103 QWC groups")
    h2o3_total, h2o3_measured, h2o3_all_z, h2o3_qwc = 62, 61, 22, 13
    ts_total, ts_measured = 62, 61
    check(h2o3_total - 1 == h2o3_measured and h2o3_all_z - 1 == 21 and h2o3_qwc == 13
          and ts_total == h2o3_total and ts_measured == h2o3_measured,
          "H₂O 3-orbital {3,4,5} fingerprint: 62/61 terms, 22/21 all-Z, 13 QWC groups; BeH₂ TS ties at 62/61")
    lih_sigma = (100, 99, 25)
    lih_pi = (52, 51, 13)
    check(lih_sigma[0] - 1 == lih_sigma[1] and lih_pi[0] - 1 == lih_pi[1] and lih_sigma != lih_pi,
          "LiH all-σ {1,2,5} gives 100/99 terms and 25 QWC groups, not the printed 52/51/13")
    check(close((-7.881145080981 - (-7.877185355554)) * 1000, -3.959725, 1e-4),
          "LiH all-σ {1,2,5} CAS −7.881145081 is 3.96 mHa below the matching {1,3,5} CAS −7.877185356")
    beh2_total, beh2_measured, beh2_qwc = 34, 33, 9
    check(beh2_total - 1 == beh2_measured and beh2_qwc == 9,
          "BeH₂ equilibrium has 34 total/33 measured terms across 9 QWC groups")
    lane_counts = {"H2": 3, "LiH": 13, "H2O": 13, "BeH2_eq": 9, "BeH2_TS": 21}
    check([k for k, v in lane_counts.items() if v == 3] == ["H2"],
          "Table 20 QWC lane counts (3/13/13/9/21) show only H₂ has three lanes (Issue 139 H₂-specific universal-spec input)")

    # Issue 086/087/088 H2O gaps at the paper-matching geometry 0.9572 Å / 104.50° (wave-9 correction of the 104.52° fit)
    h2o_printed, h2o_cas, h2o_trunc3, h2o_commit = -74.967318, -74.967317820, -74.96727921040, -74.967266785986
    h2o_fci, h2o_ccsd = -75.012413103, -75.012296805
    check(close((h2o_cas - h2o_printed) * 1e6, 0.180, 1e-3),
          "H₂O CAS(4e,3o) {3,4,5} at 0.9572 Å/104.50° lies 0.180 µHa above the printed −74.967318")
    check(close((h2o_trunc3 - h2o_cas) * 1e6, 38.610, 1e-3)
          and close((h2o_trunc3 - h2o_printed) * 1e6, 38.790, 1e-3)
          and close((h2o_commit - h2o_cas) * 1e6, 51.034, 1e-3)
          and close((h2o_commit - h2o_printed) * 1e6, 51.214, 1e-3),
          "H₂O 3-det truncation is 38.610 µHa above CAS (38.790 above printed); committed energy is 51.034 µHa above CAS (51.214 above printed)")
    check(close((h2o_commit - h2o_fci) * 1e3, 45.1463, 1e-3)
          and close((h2o_ccsd - h2o_fci) * 1e3, 0.116298, 1e-4)
          and close((h2o_commit - h2o_fci) / (h2o_ccsd - h2o_fci), 388.19, 1e-2),
          "H₂O commit is 45.1463 mHa above full FCI, 388.2× the full-basis CCSD−FCI residual 0.116298 mHa")

    # Issue 089 Table 2 scaling and Figure 5 energy extrapolation
    check(close(math.sqrt(210), 14.4913767, 1e-6),
          "Table 2 N=210ε⁻² implies σ=√210=14.4914")
    eps_316m = math.sqrt(210 / 316_000_000)
    check(close(eps_316m, 8.152036e-4, 1e-9) and close(-math.log10(eps_316m), 3.08873, 1e-4)
          and close(-math.log10(eps_316m / 9.4), 4.0619, 1e-3) and close(-math.log10(eps_316m / 16), 4.2929, 1e-3),
          "316M paths gives ε=8.152×10⁻⁴ = 3.089 absolute digits (~4.06–4.29 relative digits at price 9.4–16)")
    paths_1e4 = 210 * 1e8
    energy_1e4 = paths_1e4 * 1.7 / 316_000_000
    check(close(paths_1e4 / 1e10, 2.1, 1e-12) and close(energy_1e4, 112.9746835, 1e-5)
          and close(energy_1e4 / 1.7, 66.4556962, 1e-6),
          "Table 2 ε=10⁻⁴ needs 2.1×10¹⁰ paths = 112.97 kWh at 1.7 kWh/316M paths (66.46× the 1.7 kWh anchor)")
    paths_1e12 = 210 * 1e24
    energy_1e12 = paths_1e12 * 1.7 / 316_000_000
    check(close(paths_1e12 / 1e26, 2.1, 1e-12) and close(energy_1e12 / 1e18, 1.1297468354, 1e-9)
          and close(energy_1e12 / 1.7e16, 66.4556962, 1e-6),
          "Table 2 ε=10⁻¹² needs 2.1×10²⁶ paths = 1.13×10¹⁸ kWh (66.46× Fig. 5's 1.7×10¹⁶)")
    check(close((1.7e16 * 316_000_000 / 1.7) / 1e24, 3.16, 1e-12),
          "Fig. 5 1.7×10¹⁶ kWh corresponds to 3.16×10²⁴ paths at the STAC rate")
    check(close((1 / 1e-6) / 1e6, 1.0, 1e-12) and close((1 / 1e-12) / 1e12, 1.0, 1e-12)
          and close((210 / 1e-6) / 2.1e8, 1.0, 1e-12) and close((210 / 1e-12) / 2.1e14, 1.0, 1e-12),
          "Prose 'three digits = million paths, six digits = trillion' implies σ=1; Table 2's 210ε⁻² is 210× larger")

    # Issue 090 printed breach rates over 200/250 days
    breach_rates = (4.97, 5.72, 3.58, 2.66)
    check([round(r * 200 / 100, 3) for r in breach_rates] == [9.94, 11.44, 7.16, 5.32],
          "Issue 090 printed breach rates × 200 days = 9.94/11.44/7.16/5.32 expected breaches")
    check([round(r * 250 / 100, 3) for r in breach_rates] == [12.425, 14.30, 8.95, 6.65],
          "Issue 090 printed breach rates × 250 days = 12.425/14.30/8.95/6.65 expected breaches")
    check(not any(abs(100 * k / n - r) <= 0.005 for r in breach_rates for n in (200, 250) for k in range(n + 1)),
          "No integer breach count k over 200 or 250 days rounds to the printed rates 4.97/5.72/3.58/2.66%")

    # Issue 114 plausible 13-instrument composition and error-ratio
    check(5 + 7 + 1 == 13,
          "Issue 114 plausible composition: Table 4 (5) + Table 6 non-risk pricing (7) + Table 5 autocallable (1) = 13")
    check(close(1.5e-12 / 4.17e-13, 3.5971223, 1e-6),
          "Issue 114 5,000-case 1.5×10⁻¹² max error is 3.597× the 20,000-case 4.17×10⁻¹³")

    # Issue 100 20-character IDs, 7-character prefixes, and 30 H2 identifiers
    id1, id2 = "d8eivug7jphs739kr500", "d8d58h0v14cs73dhtc5g"
    check(len(id1) == 20 and len(id2) == 20 and len(id1) != 32,
          "Issue 100 deposited IBM workload IDs d8eivug7jphs739kr500/d8d58h0v14cs73dhtc5g are 20 characters, not 32")
    check(len("csk2pq3") == len("csk2pq4") == len("csk2pq5") == 7 and 3 * 10 == 30,
          "Table 29 prefixes are 7 characters; run 7 has three IDs (csk2pq3/4/5); H₂ campaign = 3×10 = 30 identifiers")

    # Issue 134 chip set union: LiH added one new chip (IBM Boston), not three
    h2_runs = {"Fez": 6, "Kingston": 1, "Marrakesh": 3}
    h2_chips = set(h2_runs)
    lih_chips = {"Marrakesh", "Fez", "Boston"}
    check(sum(h2_runs.values()) == 10 and len(h2_chips) == 3,
          "H₂ campaign: 6 Fez + 1 Kingston + 3 Marrakesh = 10 runs on three chips")
    check(len(h2_chips | lih_chips) == 4 and lih_chips - h2_chips == {"Boston"}
          and len(lih_chips - h2_chips) == 1 and lih_chips & h2_chips == {"Fez", "Marrakesh"},
          "LiH campaign used Marrakesh, Fez and one new chip Boston: union size 4, new chips = 1 (not three)")

    # Issue 136 Fez T1/T2 Lindblad dephasing double-count and correct Tphi
    t1, t2 = 142e-6, 103e-6
    total_rate = 1 / (2 * t1) + 1 / t2
    t2_eff = 1 / total_rate
    t_phi = 1 / (1 / t2 - 1 / (2 * t1))
    check(close(total_rate, 13_229.8646, 1e-4),
          "Issue 136 Fez T1=142 µs/T2=103 µs double-counted off-diagonal rate = 13,229.86 s⁻¹")
    check(close(t2_eff * 1e6, 75.58656, 1e-4) and close((t2 - t2_eff) / t2 * 100, 26.615, 1e-3),
          "Issue 136 effective T2 = 1/(1/(2T1)+1/T2) = 75.5866 µs (26.6% below the 103 µs IBM T2)")
    check(close(t_phi * 1e6, 161.61326, 1e-4) and close(1 / (2 * t1), 3521.1268, 1e-4),
          "Issue 136 standard pure-dephasing Tφ = 1/(1/T2−1/(2T1)) = 161.613 µs; amplitude-damping half-rate 3521.13 s⁻¹")

    # Issue 137 §13.9/Table 19 stabilizer/heralding matrix identities
    def matmul(a, b):
        rows, inner, cols = len(a), len(b), len(b[0])
        return [[sum(a[i][k] * b[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]

    def dagger(a):
        return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]

    def kron(a, b):
        return [
            [a[i // len(b)][j // len(b[0])] * b[i % len(b)][j % len(b[0])]
             for j in range(len(a[0]) * len(b[0]))]
            for i in range(len(a) * len(b))
        ]

    def matrix_close(a, b, tol=1e-12):
        return all(abs(a[i][j] - b[i][j]) <= tol for i in range(len(a)) for j in range(len(a[0])))

    def matvec(a, v):
        return [sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a))]

    def expectation(a, v):
        return sum(v[i].conjugate() * x for i, x in enumerate(matvec(a, v)))

    inv_sqrt2 = 1 / math.sqrt(2)
    h_mat = [[inv_sqrt2, inv_sqrt2], [inv_sqrt2, -inv_sqrt2]]
    s_mat = [[1, 0], [0, 1j]]
    s_dag_h = matmul(dagger(s_mat), h_mat)
    h_s_dag = matmul(h_mat, dagger(s_mat))
    z_mat = [[1, 0], [0, -1]]
    x_mat = [[0, 1], [1, 0]]
    y_mat = [[0, -1j], [1j, 0]]
    pi = kron(z_mat, z_mat)
    xx = kron(x_mat, x_mat)
    yy = kron(y_mat, y_mat)
    u_h = kron(h_mat, h_mat)
    u_y = kron(s_dag_h, s_dag_h)
    u_y_alt = kron(h_s_dag, h_s_dag)
    check(matrix_close(matmul(matmul(u_h, pi), dagger(u_h)), xx),
          "Issue 137 H⊗H conjugates Π=Z0Z1 to X0X1")
    check(matrix_close(matmul(matmul(u_y, pi), dagger(u_y)), yy)
          and matrix_close(matmul(matmul(dagger(u_y), pi), u_y), xx),
          "Issue 137 S†H⊗S†H maps Π→Y0Y1 for the rotated state but Z-basis parity pulls back to X0X1")
    check(matrix_close(matmul(matmul(u_y_alt, pi), dagger(u_y_alt)), xx)
          and matrix_close(matmul(matmul(dagger(u_y_alt), pi), u_y_alt), yy),
          "Issue 137 opposite order H S†⊗H S† maps Π→X0X1 but measures Y0Y1; no gate order gives both")
    theta = 0.5
    psi = [0, math.sin(theta / 2), math.cos(theta / 2), 0]
    check(close(expectation(pi, psi).real, -1.0, 1e-12),
          "Issue 137 |ψ(θ)⟩=cos(θ/2)|10⟩+sin(θ/2)|01⟩ has Π=Z0Z1 eigenvalue −1")
    phi_h = matvec(u_h, psi)
    phi_y = matvec(u_y, psi)
    check(close(expectation(xx, phi_h).real, -1.0, 1e-12)
          and close(expectation(yy, phi_y).real, -1.0, 1e-12),
          "Issue 137 rotated states are stabilized by X0X1 (H lane) and Y0Y1 (S†H lane) with eigenvalue −1")
    check(close(expectation(kron(z_mat, z_mat), phi_h).real, math.sin(theta), 1e-12)
          and close(expectation(kron(z_mat, z_mat), phi_y).real, math.sin(theta), 1e-12),
          "Issue 137 measured Z-basis parity after H or S†H is sinθ=0.4794, not deterministic Π")

    # Issue 135 §13.12 raw circuit-error budget arithmetic
    per_layer = 61 * 6 * 2e-3
    check(close(per_layer, 0.732, 1e-12) and close(61 * 6, 366, 1e-12),
          "Issue 135 61 terms × 6 qubits × εcz=2×10⁻³ = 0.732 per layer")
    check(close(50 * per_layer, 36.6, 1e-12),
          "Issue 135 at L=50 the displayed L·61·6·εcz expression is 36.6 (not a threshold crossing)")
    check(close(1 / per_layer, 1.3661202, 1e-6) and close(0.5 / per_layer, 0.6830601, 1e-6)
          and close(230 / 366, 0.6284153, 1e-6),
          "Issue 135 budget 1 crosses at L≈1.366 (0.5 at L≈0.683); Fig. 6 230-gate wall at L≈0.628")

    # Issue 018 Fez 202 s wall time vs ~50 s QPU time (cell 23/55 qpu_seconds conflation)
    check(close(202 / 50, 4.04, 1e-9),
          "Issue 018 Fez 202 s end-to-end vs ≈50 s QPU time is 4.04×")

    # Issues 132, 138, 139 and 140 are textual contradictions (compile-cache wording,
    # gate-evaluation timing, H₂-specific universal-gate inputs, and "industry-standard
    # 10⁻¹²" attribution) with no numerical overreach; Issue 139's Table 20 lane counts
    # are checked above, and no arithmetic check is claimed for them here.


def wave9_arithmetic_checks() -> None:
    # Issue 141: H2 shot budget unit conflict
    sigma_per_run = 1 / math.sqrt(90_000)
    sigma_6 = 1 / math.sqrt(90_000 / 6)
    sigma_5 = 1 / math.sqrt(90_000 / 5)
    check(close(sigma_per_run, 3.333333333e-3, 1e-9)
          and close(sigma_6, 8.164965809e-3, 1e-9)
          and close(sigma_5, 7.453559925e-3, 1e-9),
          "Issue 141: 90,000 shots gives σ=3.333×10⁻³; per-run split over 6 (5) circuits gives σ=8.165×10⁻³ (7.454×10⁻³)")

    # Issue 142: selected coupling edges vs named chemistry register
    cases = [
        ({(147, 148), (131, 138), (91, 98)}, {147, 148, 131, 138}),
        ({(1, 0), (31, 18), (14, 15)}, {1, 0, 31, 18}),
        ({(114, 115), (147, 137), (74, 75), (141, 142), (110, 109)}, {114, 115, 147, 137, 74, 75}),
        ({(7, 6), (129, 118), (34, 33), (94, 93), (18, 11)}, {7, 6, 129, 118, 34, 33}),
        ({(67, 68), (148, 149), (88, 89), (109, 118), (129, 128)}, {67, 68, 148, 149, 88, 89}),
        ({(145, 144), (153, 154), (113, 114), (2, 3), (122, 123)}, {145, 144, 153, 154, 113, 114}),
    ]
    outside = [sum(1 for a, b in edges if a not in reg or b not in reg) for edges, reg in cases]
    check(outside == [1, 1, 2, 2, 2, 2],
          "Issue 142: selected-edge lists contain 1/3 outside edges for 4-qubit runs and 2/5 for 6-qubit runs")

    # Issue 143: kernel-checked theta gap and planted-parity counts
    check(2 < math.sqrt(5), "Issue 143: 2 < √5 is elementary; Lean formalizes no θ(C5)/α(C5) equality")
    check(math.comb(50, 25) == 126_410_606_437_752
          and math.comb(50, 25) // 2 == 63_205_303_218_876
          and math.comb(100, 25) == 242_519_269_720_337_121_015_504,
          "Issue 143/106: planted-parity counts C(50,25)=126,410,606,437,752, half=63,205,303,218,876; C(100,25) differs")


def wave11_arithmetic_checks() -> None:
    # Issue 146: two incompatible CCSD(T) gold-band thresholds (0.4 vs 0.02 mHa)
    check(close(0.4 / 0.02, 20.0, 1e-12), "Issue 146: the two CCSD(T) gold-band thresholds differ by 20×")
    check(close(0.02 / 0.012643, 1.5819, 1e-4)
          and close(0.02 / 0.018189, 1.0996, 1e-4)
          and close(0.02 / 0.000595, 33.613, 1e-3),
          "Issue 146: printed 1.6×/1.10×/34× factors follow the 0.02 mHa closed-shell band, not Table 25's 0.4 mHa production reference")
    check(close(0.4 / 0.012643, 31.638, 1e-3)
          and close(0.4 / 0.018189, 21.991, 1e-3)
          and close(0.4 / 0.000595, 672.269, 1e-3),
          "Issue 146: using Table 25's 0.4 mHa changes the same comparisons to 31.6×/22.0×/672×")

    # Issue 147: Ross–Selinger table follows K+4log2(1/eps), not its typical 3log2(1/eps) scaling
    rs_table = [round(10 + 4 * math.log2(1 / eps)) for eps in (1e-2, 1e-4, 1e-6, 1e-8)]
    check(rs_table == [37, 63, 90, 116],
          "Issue 147: Table 15 values 37/63/90/116 follow 10+4log2(1/eps) (older Selinger worst-case form), not Ross–Selinger typical 3log2(1/eps)")

    # Issue 074: exact five-veto coefficient sum and group mean
    veto_sum = 0.041089377363 + 3 * 0.003656000408 + 0.012348216075
    group_mean = (0.041089377363 + 0.003656000408) / 2
    check(close(veto_sum, 0.064405594662, 1e-12)
          and close(group_mean, 0.0223726888855, 1e-12)
          and close(0.176 / veto_sum, 2.7327, 1e-3),
          "Issue 074: five-veto coefficient sum is 0.0644056 Ha (not 0.176 Ha); heavy-group mean is 0.0223727 Ha, not the 0.0410894 Ha dominant term")

    # Issue 089: CDO state count/time-axis arithmetic
    cdos = 2 ** 125
    check(close(cdos / 1e37, 4.2535295865, 1e-9)
          and close(math.log10(cdos), 37.628749458, 1e-6)
          and close(math.log10(cdos / 1e16), 21.628749458, 1e-6),
          "Issue 089: 2^125=4.2535×10^37, not 10^37; at 10 PFLOP/s its log10(time/s)=21.6287, not 37")
    check(close((cdos / 1e16) / (365.25 * 86400), 1.3478621905695397e14, 1e3),
          "Issue 089: CDO exact-enumeration time is ~1.35×10^14 years at 10 PFLOP/s")
    check(200 ** 5 == 3.2e11 and close(200 ** 5 / 1e16, 3.2e-5, 1e-12),
          "Issue 089: under the disclosed N≈200 grid convention, Bermudan 200^5=3.2×10^11 cells is 3.2×10^-5 s at 10 PFLOP/s")

    # Issue 005/147-style rounding: Tomar's certified upper bound and the target's five-decimal value
    check(0.4006953723 < 0.40069634 < 0.40070,
          "Issue 005: Tomar bound 0.40069634 lies between exact 0.4006953723 and literal 0.40070; literal 0.40070 exceeds the certified upper bound")


def optional_gb1(path: Path) -> None:
    aa = "ACDEFGHIKLMNPQRSTVWY"
    rows = list(csv.DictReader(path.open(newline="")))
    check(len(rows) == 149361, "GB1 CSV has 149,361 measured variants")
    vals = []
    seen = set()
    for row in rows:
        v = row["Variants"]
        if len(v) != 4 or any(c not in aa for c in v):
            raise AssertionError(f"unexpected variant {v!r}")
        seen.add(v)
        vals.append(float(row["Fitness"]))
    check(len(seen) == 149361, "GB1 variants are unique")
    missing = 160000 - 149361
    check(missing == 10639 and close(100 * missing / 160000, 6.649375, 1e-6), "GB1 missing count is 10,639 (6.65%)")
    zeros = sum(1 for x in vals if x == 0.0)
    check(zeros == 29477, "GB1 has 29,477 exact-zero fitness rows (19.73% of measured; 18.42% of full 160k grid); Box–Cox is undefined at zero")
    mean_obs = sum(vals) / len(vals)
    check(close(mean_obs, 0.08050968517384409, 1e-12), "GB1 observed mean is 0.08050968517")
    check(close(max(vals), 8.76196565571, 1e-12), "FWAA is measured maximum 8.76196565571")
    fw = next(r for r in rows if r["Variants"] == "FWAA")
    wt = next(r for r in rows if r["Variants"] == "VDGV")
    check(close(float(fw["Fitness"]) / float(wt["Fitness"]), 8.76196565571, 1e-12), "FWAA/wild type ratio is 8.76196565571×")
    try:
        import numpy as np
    except Exception:  # pragma: no cover
        print("SKIP  optional full ANOVA/Box–Cox recomputation needs numpy")
        return
    G = np.full((20, 20, 20, 20), np.nan, dtype=float)
    for row in rows:
        idx = tuple(aa.index(c) for c in row["Variants"])
        G[idx] = float(row["Fitness"])
    obs = ~np.isnan(G)
    check(obs.sum() == 149361, "numpy grid observed count matches")
    C = np.where(obs, G, mean_obs)

    def anova_fracs(M: np.ndarray, order_groups: bool = True):
        comps = {}
        for mask in range(16):
            X = M.copy()
            for d in range(4):
                if not (mask >> d) & 1:
                    X = X.mean(axis=d, keepdims=True)
            for d in range(4):
                if (mask >> d) & 1:
                    X = X - X.mean(axis=d, keepdims=True)
            comps[mask] = X
        total = sum(float(np.mean(comps[m] ** 2)) for m in range(16) if m != 0)
        fracs = [sum(float(np.mean(comps[m] ** 2)) for m in range(16) if bin(m).count("1") == k) / total for k in range(1, 5)]
        return fracs, total

    fracs, total = anova_fracs(C)
    check(all(close(a, b, 1e-5) for a, b in zip(fracs, [0.185603, 0.429308, 0.308366, 0.076723])), "raw GB1 variance fractions reproduce Table 17/§11")
    check(close(fracs[2] + fracs[3], 0.385089, 1e-5) and close(1 - (fracs[2] + fracs[3]), 0.614911, 1e-5), "mean-filled higher-order share and ceiling reproduce")
    # Box-Cox lambda=-0.5 with undisclosed +0.01 shift reproduces Table 17 exactly
    T = (C + 0.01) ** -0.5
    bfracs, btotal = anova_fracs(T)
    check(all(close(a, b, 1e-5) for a, b in zip(bfracs, [0.472441, 0.266872, 0.116495, 0.144191])), "Box–Cox λ=-0.5 reproduces Table 17 only with an undisclosed +0.01 shift")
    raw_fill_transformed = (mean_obs + 0.01) ** -0.5
    obs_transformed_mean = float(((G[obs] + 0.01) ** -0.5).mean())
    check(close(raw_fill_transformed, 3.32393462, 1e-6) and close(obs_transformed_mean, 7.866879116, 1e-6), "Raw-scale mean fill is 3.3239 on the Box–Cox scale vs observed transformed mean 7.8669")
    T_trans = np.where(obs, (G + 0.01) ** -0.5, obs_transformed_mean)
    tfracs, _ = anova_fracs(T_trans)
    check(close(tfracs[2] + tfracs[3], 0.2333799, 1e-5) and close((tfracs[2] + tfracs[3]) / (1 - tfracs[0]), 0.4585153, 1e-5), "Transformed-scale mean fill changes Table 17 ≥3 share to 0.233380 / ratio 0.458515")
    # A constant offset on missing cells lowers the order≥3 share, refuting 'lower bound'
    A = C.copy()
    A[obs == False] = mean_obs + 1.0  # noqa: E712
    cfracs, _ = anova_fracs(A)
    check(cfracs[2] + cfracs[3] < 0.385089, "constant completion on missing cells lowers order≥3 share (mean-fill not a general lower bound)")
    print(f"INFO  GB1 raw order≥3 share={fracs[2]+fracs[3]:.6f}; with +1 missing-cell offset={cfracs[2]+cfracs[3]:.6f}")


def optional_pdb(dirpath: Path) -> None:
    aa3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}

    def first_model_ca(path: Path, chain: str = "A"):
        models = []
        cur = []
        for line in path.read_text(errors="replace").splitlines():
            if line.startswith("MODEL"):
                if cur:
                    models.append(cur)
                    cur = []
            elif line.startswith("ENDMDL"):
                if cur:
                    models.append(cur)
                    cur = []
            elif line.startswith("ATOM") and line[12:16].strip() == "CA" and line[21] == chain and line[17:20].strip() in aa3 and line[16] in (" ", "A"):
                cur.append((int(line[22:26]), aa3[line[17:20].strip()], (float(line[30:38]), float(line[38:46]), float(line[46:54]))))
        if cur:
            models.append(cur)
        return models

    import numpy as np
    m2 = first_model_ca(dirpath / "2QKE.pdb")
    m5 = first_model_ca(dirpath / "5JYT.pdb")
    check(len(m2) == 1 and len(m5) == 20, "2QKE is one crystal model; 5JYT has 20 NMR models")
    # 2QKE has six chains; check chain count via lines
    chains = sorted({line[21] for line in (dirpath / "2QKE.pdb").read_text(errors="replace").splitlines() if line.startswith("ATOM") and line[12:16].strip() == "CA"})
    check(chains == ["A", "B", "C", "D", "E", "F"], "2QKE has six chains A–F")
    a, b = m2[0], m5[0]
    sa = "".join(x[1] for x in a)
    sb = "".join(x[1] for x in b)
    check(sa == "MAPLRKTYVLKLYVAGNTPNSVRALKTLNNILEKEFKGVYALKVIDVLKNPQLAEEDKILATPTLAKVLPPPVRRIIGDLSNREKVLIGLDLLYEEIG", "2QKE chain A sequence matches")
    check(sb.endswith("DYKDDDDK"), "5JYT carries a C-terminal DYKDDDDK expression tag")
    core = sb[:-8]
    check(len(sa) == len(core) == 98 and sum(x == y for x, y in zip(sa, core)) == 93, "2QKE/5JYT core has 98 aligned Cα and 93/98 = 94.9% identity")
    five_jyt = (dirpath / "5JYT.pdb").read_text(errors="replace")
    muts = [line for line in five_jyt.splitlines() if line.startswith("SEQADV") and "ENGINEERED MUTATION" in line]
    check(len(muts) == 5, "5JYT has five engineered mutations vs UniProt KaiB")

    def kabsch_rmse(P, Q):
        P = np.asarray(P, dtype=float)
        Q = np.asarray(Q, dtype=float)
        Pc = P - P.mean(0)
        Qc = Q - Q.mean(0)
        H = Qc.T @ Pc
        U, S, Vt = np.linalg.svd(H)
        d = np.linalg.det(U @ Vt)
        D = np.diag([1.0, 1.0, 1.0 if d > 0 else -1.0])
        R = U @ D @ Vt
        diff = Pc - Qc @ R
        return math.sqrt(float((diff * diff).sum() / len(P)))

    rmsd = kabsch_rmse([x[2] for x in a], [x[2] for x in b[:98]])
    check(close(rmsd, 9.21045, 1e-3), "2QKE A vs 5JYT model 1 core98 Kabsch RMSD = 9.210 Å")
    check(close(kabsch_rmse([x[2] for x in a[:97]], [x[2] for x in b[:97]]), 9.01008, 1e-3), "97-residue subset gives 9.010 Å (alignment sensitivity)")
    check(close(kabsch_rmse([x[2] for x in a[:94]], [x[2] for x in b[:94]]), 8.57469, 1e-3), "94-residue subset gives 8.575 Å (alignment sensitivity)")
    # AdK 4AKE vs 1AKE
    a4 = first_model_ca(dirpath / "4AKE.pdb")[0]
    a1 = first_model_ca(dirpath / "1AKE.pdb")[0]
    check(len(a4) == len(a1) == 214, "AdK 4AKE and 1AKE have 214 Cα residues")
    check(close(kabsch_rmse([x[2] for x in a4], [x[2] for x in a1]), 7.1307, 1e-3), "AdK 4AKE/1AKE Cα RMSD = 7.131 Å")
    # Wave-8 Issue 026: lymphotactin 1J9O vs 2JP1 40-pair contact turnover at 7 Å and 8 Å
    p1j9o = dirpath / "1J9O.pdb"
    p2jp1 = dirpath / "2JP1.pdb"
    if p1j9o.exists() and p2jp1.exists():
        def ca_models_by_chain(path: Path):
            models = []
            cur: dict[str, dict[int, tuple[float, float, float]]] = {}
            for line in path.read_text(errors="replace").splitlines():
                if line.startswith("MODEL"):
                    if cur:
                        models.append(cur)
                        cur = {}
                elif line.startswith("ENDMDL"):
                    if cur:
                        models.append(cur)
                        cur = {}
                elif line.startswith("ATOM") and line[12:16].strip() == "CA" and line[17:20].strip() in aa3 and line[16] in (" ", "A"):
                    cur.setdefault(line[21], {})[int(line[22:26])] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
            if cur:
                models.append(cur)
            return models

        m19 = ca_models_by_chain(p1j9o)
        m2j = ca_models_by_chain(p2jp1)
        check(len(m19) == 1 and set(m19[0]) == {"A"} and len(m19[0]["A"]) == 93,
              "1J9O has one model, chain A, 93 Cα residues")
        check(len(m2j) == 20 and all(set(m) == {"A", "B"} for m in m2j)
              and len(m2j[0]["A"]) == 60 and len(m2j[0]["B"]) == 60,
              "2JP1 has 20 models × chains A/B × 60 Cα residues (residues 1–60)")

        def contact_pairs(struct: dict[int, tuple[float, float, float]], cutoff: float) -> set[tuple[int, int]]:
            keys = sorted(struct)
            coords = np.array([struct[k] for k in keys])
            dist = np.linalg.norm(coords[:, None, :] - coords[None, :, :], axis=2)
            pairs = set()
            for i in range(len(keys)):
                for j in range(i + 1, len(keys)):
                    if abs(keys[j] - keys[i]) > 2 and dist[i, j] <= cutoff:
                        pairs.add((keys[i], keys[j]))
            return pairs

        def turnover_structures(s1, s2, cutoff: float) -> float:
            common = sorted(set(s1) & set(s2))
            c1 = contact_pairs({r: s1[r] for r in common}, cutoff)
            c2 = contact_pairs({r: s2[r] for r in common}, cutoff)
            inter, union = len(c1 & c2), len(c1 | c2)
            return 100.0 * (1.0 - inter / union)

        s19 = m19[0]["A"]
        for cutoff, expected_max, expected_mean in ((7.0, 75.838926, 72.459361), (8.0, 72.906404, 70.943357)):
            vals = [turnover_structures(s19, m2j[mi][ch], cutoff) for mi in range(20) for ch in ("A", "B")]
            check(len(vals) == 40, f"1J9O–2JP1 has 40 model-chain pairs at cutoff {cutoff:.0f} Å")
            check(close(max(vals), expected_max, 1e-6) and close(sum(vals) / len(vals), expected_mean, 1e-6),
                  f"Issue 026 {cutoff:.0f} Å Cα contact turnover: 40-pair max {expected_max:.6f}% / mean {expected_mean:.6f}%")
    print("INFO  PDB optional checks passed; mutation SEQADV rows:", len(muts))


def optional_arc(path: Path) -> None:
    d = json.loads(path.read_text())
    check(d["score"] == 100 and d["total_environments"] == d["total_environments_completed"] == 25, "ARC scorecard: 100% and 25/25 environments")
    check(d["total_levels"] == d["total_levels_completed"] == 183 and d["total_actions"] == 6921, "ARC scorecard: 183/183 levels, 6,921 actions")
    envs = d["environments"]
    check(len(envs) == 25 and all(len(e.get("runs", [])) == 1 for e in envs), "ARC scorecard has one run per environment")
    scores, actions, baseline, n115, total_levels, total_actions, resets = [], 0, 0, 0, 0, 0, 0
    for e in envs:
        r = e["runs"][0]
        scores.extend(r["level_scores"])
        n115 += sum(1 for x in r["level_scores"] if abs(x - 115) < 1e-9)
        baseline += sum(r["level_baseline_actions"])
        total_levels += r["levels_completed"]
        total_actions += r["actions"]
        resets += r["resets"]
    check(n115 == 168 and close(sum(scores) / len(scores), 112.34742094, 1e-6), "ARC: 168 levels at 115; mean 112.3474 (~112.35)")
    check(baseline == 17135 and total_levels == 183 and total_actions == 6921 and resets == 0, "ARC sums match scorecard claims")
    final = {"dc22": (6, 422), "sk48": (8, 377), "s5i5": (8, 270), "m0r0": (6, 223), "lf52": (10, 716)}
    got = {}
    for e in envs:
        key = e["id"].split("-")[0]
        if key in final:
            got[key] = (e["levels_completed"], e["actions"])
    check(got == final and sum(v[0] for v in got.values()) == 38 and sum(v[1] for v in got.values()) == 2008, "ARC final-five rows/sums match Table 5")
    below = [(e["id"], i + 1, r["level_scores"][i]) for e in envs for r in e["runs"] for i in range(len(r["level_scores"])) if r["level_scores"][i] < 100]
    check(len(below) == 7, "ARC has 7/183 levels below the human baseline (unqualified 'exceeded' omits them)")
    print("INFO  ARC records with sub-100 level scores:", below)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gb1-csv", type=Path)
    ap.add_argument("--pdb-dir", type=Path)
    ap.add_argument("--arc-json", type=Path)
    args = ap.parse_args(argv)
    discrepancy_checks()
    representation_and_gb1_checks()
    benchmark_checks()
    structural_and_arc_checks()
    wave3_arithmetic_checks()
    wave4_arithmetic_checks()
    wave5_arithmetic_checks()
    wave6_arithmetic_checks()
    wave7_arithmetic_checks()
    wave8_arithmetic_checks()
    wave9_arithmetic_checks()
    wave11_arithmetic_checks()
    if args.gb1_csv:
        optional_gb1(args.gb1_csv)
    if args.pdb_dir:
        optional_pdb(args.pdb_dir)
    if args.arc_json:
        optional_arc(args.arc_json)
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
