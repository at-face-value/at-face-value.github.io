"""At Face Value AFV-2026-037 v2, 21 December 2026.

Run with python reproduce.py (standard library, Python 3.10+).
No files are read or written. Integer comparisons and rational arithmetic.
This is an independent check in Python. It has not been formalized in Lean.

Source: Bangladesh NextGen Primary Education Program feasibility study, April
2025, Table 11 (pp. 110-111), repeated in Annex 7, and pp. 150-152.
https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-mopme/2026/3/76ba57a0-9d41-468a-9171-25a17d16860d.pdf
SHA256 48461eb809c8e6b95572dc2e9efa61342477c79fb0b89657d39639abe6f03d5e
See edition 1 for the previous benefit-discounting audit.
The report's 12% sensitivity row need not use these fixed cash flows.

Two separate calculations
1. Reconstruct the fixed annual gross streams at the stated discount rates.
2. Withhold all annual amounts. Give the reviewer the horizon, timing, zero
   initial balance and only the signs of the net flows (weakly negative for
   the first 3 years, weakly positive thereafter). Which subset of cumulative
   cash balances, at their displayed values +/- 50 cents, forces strict
   passage at 6%, or both passage at 6% and failure at 12%? All other net
   amounts are free subject to these restrictions. No IRR, workbook, annual
   totals or timing-specific caps enter this second question. The selected
   values are known to the packet designer. This is ex post sufficiency.
"""
from fractions import Fraction as F
from itertools import combinations

# Year, undiscounted cost, undiscounted benefit, undiscounted running net USD
ROWS = [
    (2025, 5200286, 883885, -4316401),
    (2026, 5200286, 1171950, -8344737),
    (2027, 4979591, 1345073, -11979255),
    (2028, 140394, 1552529, -10567121),
    (2029, 140394, 1498583, -9208931),
    (2030, 140394, 1449049, -7900276),
    (2031, 140394, 1403527, -6637143),
    (2032, 140394, 1361657, -5415879),
    (2033, 140394, 1323115, -4233158),
    (2034, 140394, 1287606, -3085946),
    (2035, 140394, 2423004, -803336),
    (2036, 140394, 2326670, 1382940),
    (2037, 140394, 2236390, 3478936),
    (2038, 140394, 2151754, 5490296),
    (2039, 140394, 2072385, 7422286),
    (2040, 140394, 1997931, 9279824),
    (2041, 140394, 1928069, 11067499),
    (2042, 140394, 1862497, 12789602),
    (2043, 140394, 1800934, 14450142),
    (2044, 140394, 1743122, 16052871),
    (2045, 140394, 1688819, 17601296),
    (2046, 140394, 1637800, 19098703),
    (2047, 140394, 1589856, 20548165),
    (2048, 140394, 1544793, 21952564),
    (2049, 268577, 1573418, 23257405),
]
N = len(ROWS)
PIVOT = 3
BASE = 2024
S = [0] + [row[3] for row in ROWS]
assert N == 25 and [row[0] for row in ROWS] == list(range(2025, 2050))
assert all((b - c < -1 if i <= PIVOT else b - c > 1)
           for i, (_, c, b, _) in enumerate(ROWS, 1))
assert all((S[i] < S[i-1] if i <= PIVOT else S[i] > S[i-1])
           for i in range(1, N+1))


def conventional(rate):
    q = F(100, 100 + rate)
    cost, benefit = (sum(row[j] * q**i for i, row in enumerate(ROWS, 1))
                     for j in (1, 2))
    # Gross benefit and cost each reported to nearest dollar.
    error = sum(q**i for i in range(1, N+1))
    return benefit - cost, benefit / cost, error


def extreme(chosen, lower):
    """Sharp path in half-dollars. With nonincreasing present-value weights,
    summation by parts makes NPV nondecreasing in every running balance.
    On falling segments the smallest intervening balance is the next
    observed lower bound. On rising segments it is the previous lower
    bound. Reverse these choices for the largest path. The resulting
    monotone segments are themselves feasible, so extrema are attained.
    """
    assert PIVOT in chosen and (lower or N in chosen)
    anchors = (0,) + chosen
    edges = {i: 2 * S[i] + (-1 if lower else 1) for i in chosen}
    edges[0] = 0
    path = [0]
    for i, j in zip(anchors, anchors[1:]):
        interior = edges[j] if (j <= PIVOT) == lower else edges[i]
        path.extend([interior] * (j - i - 1) + [edges[j]])
    path.extend([path[-1]] * (N + 1 - len(path)))
    assert all(abs(path[t] - 2 * S[t]) <= 1 for t in chosen)
    assert all((path[t] <= path[t-1] if t <= PIVOT else path[t] >= path[t-1])
               for t in range(1, N+1))
    return path


def direct(chosen, lower, rate):
    """PV of annual differences, cross-checked by summation by parts."""
    q = F(100, 100 + rate)
    path = extreme(chosen, lower)
    pv = sum((path[t]-path[t-1])*q**t for t in range(1, N+1)) / 2
    assert pv == (path[N]*q**N + sum(path[t]*(q**t-q**(t+1))
                                     for t in range(1, N))) / 2
    return pv


def search(k, lower, rate):
    """Enumerate subsets with necessary anchors, using scaled integer PVs.
    Without S3, S3 can fall arbitrarily far and recover in year 4, making
    PV arbitrarily negative. Without S25, the final receipt is unbounded
    above. Hence S3 is necessary for 6% passage and both for the joint test.
    For the joint minimum, bound the 12% upper PV among packets including
    both anchors, then check 6% passage for an attaining packet.
    """
    must = (PIVOT,) if lower else (PIVOT, N)
    others = [i for i in range(1, N+1) if i not in must]
    q = F(100, 100 + rate)
    weights = [q.numerator**i * q.denominator**(N-i) for i in range(N+1)]
    den = 2*q.denominator**N
    best, selected, tested, passes = None, None, 0, 0
    for more in combinations(others, k - len(must)):
        chosen = tuple(sorted(more + must))
        tested += 1
        pv = prev = last = 0
        for t in chosen:
            end = 2*S[t] + (-1 if lower else 1)
            # To minimize PV, realize losses first and gains last in a gap.
            # To maximize, reverse. After the final anchor the minimum
            # has no additional gains.
            date = last + 1 if (t <= PIVOT) == lower else t
            pv += (end-prev) * weights[date]
            last, prev = t, end
        passes += int(pv > 0 if lower else pv < 0)
        if best is None or (pv > best if lower else pv < best):
            best, selected = pv, chosen
    val = F(best, den)
    assert val == direct(selected, lower, rate)
    print(f'{k} anchors, {tested:,} tested, {passes:,} meet the {rate}% sign, '
          f'best {"floor" if lower else "ceiling"} {float(val):,.2f}, '
          f'years {tuple(i+BASE for i in selected)}')
    return val, selected


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled, without -O.')
    print('Full annual stream (USD), rounding error bound for NPV only')
    for rate in (5, 6, 12):
        pv, ratio, err = conventional(rate)
        print(f'{rate}% NPV {float(pv):,.2f} +/- {float(err):.4f}, BCR {float(ratio):.6f}')
        assert (pv - err > 0 if rate < 12 else pv + err < 0)
    for rate, target in [(5,78248835),(6,84763562),(12,159492910)]:
        x = F(100+rate,100)
        mix = sum(b*x**t-c/x**t for t,(_,c,b,_) in enumerate(ROWS,1))
        radius = sum(x**t+x**-t for t in range(1,N+1))/2
        assert (abs(mix-target) <= radius+F(1,2)) == (rate==6)
        print(rate, 'mixed ENPV and input rounding radius',round(float(mix),4),round(float(radius),4))
    lo,hi = F(1),F(2)
    for j in range(65):
        x=(lo+hi)/2
        if sum((b-c)/x**i for i,(_,c,b,_) in enumerate(ROWS,1))>0:
            lo=x
        else:
            hi=x
    print('EIRR percent',round(float(100*(lo-1)),7))
    print('Only balances and stated structural assumptions')
    # If a smaller set sufficed then augmenting it with true observed
    # balances could not destroy sufficiency. The complete path S is feasible.
    two, _ = search(2, True, 6)
    three, pick = search(3, True, 6)
    assert two < 0 < three and pick == (3, 14, 25)
    eight, _ = search(8, False, 12)
    nine, best = search(9, False, 12)
    assert eight > 0 > nine and direct(best, True, 6) > 0
    # One nested example, chosen to retain the best three 6% anchors.
    # The unconstrained 9-anchor optimizer above uses different dates.
    nested = (1, 2, 3, 5, 8, 11, 14, 18, 25)
    assert set(pick) <= set(nested)
    print('Nested nine years', tuple(i+BASE for i in nested))
    for rate in (6, 12):
        lo, hi = direct(nested, True, rate), direct(nested, False, rate)
        assert lo <= hi and (lo > 0 if rate == 6 else hi < 0)
        print(f'{rate}% sharp NPV interval: [{float(lo):,.2f}, {float(hi):,.2f}]')
    print('Minimum counts under this disclosure menu: 3 for 6% alone, 9 for both signs.')

    # Table 11 annual PV columns in USD, in order (cost, benefit, net)
    columns = [(4905930, 936918, 936918), (4628236, 1316802, 1316802), (4180960, 1602003, 1602003), (111205, 1960032, 1960032), (104910, 2005442, 2005442), (98972, 2055504, 2055504), (93370, 2110386, 2110386), (88085, 2170275, 2170275), (83099, 2235375, 2235375), (78395, 2305906, 2305906), (73958, 4599585, 4599585), (69771, 4681717, 4681717), (65822, 4770059, 4770059), (62096, 4864909, 4864909), (58581, 4966590, 4966590), (55266, 5075448, 5075448), (52137, 5191852, 5191852), (49186, 5316197, 5316197), (46402, 5448906, 5448906), (43775, 5590430, 5590430), (41298, 5741248, 5741248), (38960, 5901874, 5901874), (36755, 6072853, 6072853), (34674, 6254765, 6254765), (62578, 6752908, 6752908)]
    for i, ((_, c, b, _), (cp, bp, net)) in enumerate(zip(ROWS, columns),1):
        factor=F(106,100)**i
        assert abs(c/factor-cp) <= (1+1/factor)/2
        assert abs(b*factor-bp) <= (1+factor)/2
        assert abs(b/factor-bp) > (1+1/factor)/2
        assert net == bp and abs(net - (bp-cp)) > F(3,2)
    print(len(columns), 'annual PV net entries equal PV benefits. Minimum PV cost',min(c for c,b,n in columns))
