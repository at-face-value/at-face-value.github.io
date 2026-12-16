"""Bounds for the stated Bilacenge net present value, all amounts in Rp billion.

Source: Nurdiana et al. (2024), DOI 10.55981/j.mev.2024.991, Eq. 2 and pp. 246-249.
"""
from decimal import Decimal as D

revenue = D("23.333528042")
operations = D("1.504172297")
stated_investment = D("38.663104289")
stated_life_cycle_cost = D("38.663104289")
reported_npv = D("-19.60580810177")
mean_net_flow = D("1.091467787")
salvage_share = D(".25")
interest = D(".06")
horizon = 20

# Under the printed expression, the cash-flow weight increases over time.
first_printed_weight = 1 / (1 - interest)
last_printed_weight = 1 / (1 - interest) ** horizon
first_discount_weight = 1 / (1 + interest)
last_discount_weight = 1 / (1 + interest) ** horizon

print(f"Reported NPV: {reported_npv:.6f} Rp billion")
print(f"Nominal revenue / stated lifecycle cost: {revenue / stated_life_cycle_cost:.6f}")
for label, capital in (
    ("Stated initial investment", stated_investment),
    ("Life-cycle cost less the separately displayed operating cost",
     stated_life_cycle_cost - operations),
):
    terminal = capital * salvage_share
    printed_lower_without_terminal = (
        revenue * first_printed_weight - operations * last_printed_weight - capital
    )
    printed_lower = printed_lower_without_terminal + terminal * last_printed_weight
    standard_upper = revenue * first_discount_weight + terminal * last_discount_weight - capital
    hypothetical_extra = (printed_lower - reported_npv) / last_printed_weight
    assert reported_npv < printed_lower_without_terminal < 0 < printed_lower
    assert reported_npv < standard_upper < 0
    print(f"{label}: {capital:.6f} Rp billion")
    print(f"  Printed-expression lower bound including salvage: {printed_lower:.6f}")
    print(f"  Printed-expression lower bound excluding salvage: {printed_lower_without_terminal:.6f}")
    print(f"  Positive-rate discounting upper bound including salvage: {standard_upper:.6f}")
    print(f"  Minimum additional nominal net outflow to reconcile reported NPV: {hypothetical_extra:.6f}")
    print(f"  Payback at the reported annual net flow: {capital / mean_net_flow:.6f} years")


# Figure 4 read from PDF page 5 rendered with pdftoppm at 125 dpi.
# Pixel rows were read at the centres of the 20 bars, in chronological order.
bar_tops = [1022, 1040, 1037, 1034, 1035, 1057, 1051, 1045, 1039, 1034,
            1236, 1233, 1230, 1228, 1225, 1223, 1220, 1217, 1215, 1213]
axis_bottom = 1283  # 0.6
axis_top = 963      # 1.8
bar_reads = [D(".6") + D("1.2") * (axis_bottom - y) / (axis_bottom - axis_top)
             for y in bar_tops]
rescaled_revenues = [bar * revenue / sum(bar_reads) for bar in bar_reads]
alternative_capital = stated_life_cycle_cost - operations
print(f"Approximate chart revenue before rescaling: {sum(bar_reads):.6f}")
for first_period in (0, 1):
    periods = range(first_period, first_period + horizon)
    pv_revenue = sum(amount / (1 + interest) ** period
                     for period, amount in zip(periods, rescaled_revenues))
    pv_operations = sum(operations / horizon / (1 + interest) ** period for period in periods)
    pv_terminal = alternative_capital * salvage_share / (1 + interest) ** periods[-1]
    approximate_npv = pv_revenue - pv_operations + pv_terminal - alternative_capital
    print(f"Chart diagnostic, conventional rate and first period {first_period}: "
          f"{approximate_npv:.6f} Rp billion")
