"""Reconstruct scenario 2 net-benefit bounds from published costs and QALYs."""
from decimal import Decimal as D

WLO, WHI = D('12296.70'), D('36890.10')
ARMS = {
    'cetuximab plus chemotherapy': (D('30521.52'), D('1.00'), None),
    'finotonlimab plus chemotherapy': (D('30588.90'), D('1.42'), D('402123.92')),
    'pembrolizumab': (D('52353.40'), D('1.24'), D('199318.96')),
    'pembrolizumab plus chemotherapy': (D('66545.48'), D('1.17'), D('115768.18')),
}

def bounds(arm):
    cost, qaly, reported = ARMS[arm]
    cc, cq, _ = ARMS['cetuximab plus chemotherapy']
    dc = cost - cc
    dq = qaly - cq
    # Independent nearest-cent and nearest-hundredth rounding of both arms.
    dc_lo, dc_hi = dc - D('.01'), dc + D('.01')
    dq_lo, dq_hi = dq - D('.01'), dq + D('.01')
    vals = [w*q-c for w in (WLO, WHI) for q in (dq_lo, dq_hi) for c in (dc_lo, dc_hi)]
    return dc, dq, min(vals), max(vals), reported

for arm in list(ARMS)[1:]:
    dc, dq, lo, hi, reported = bounds(arm)
    print(f'{arm}: delta_cost={dc}, displayed_delta_qaly={dq}, INMB_bounds=[{lo:.2f}, {hi:.2f}], reported={reported}')
    assert not lo <= reported <= hi
    if arm.startswith('finotonlimab'):
        assert lo > 0
        print(f'finotonlimab implied_WTP_at_displayed_QALY={(reported+dc)/dq:.2f}')
    else:
        assert hi < 0

print('scenario_4_within_scenario_INMB=', D('-19361.82') - D('-20746.20'))
print('scenario_4_printed_INMB_from_base_comparator=', D('-19361.82') - D('-18488.13'))
