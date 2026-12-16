"""Check linked Table 4 cells in the Nova-Díaz et al. version of record."""
from decimal import Decimal as D

irt_speech_cost, irt_speech_gain, irt_speech_icer = D(99058), D("6.833"), D(20451)
irt_baselines = (D("14.467")-D("4.685"), D("14.700")-D("4.918"))
irt_comparison_gain = D("14.626") - irt_baselines[0]
print(f"Speech ratio if printed gain is used: EUR {irt_speech_cost/irt_speech_gain:,.3f}")
print(f"Speech gain implied by the printed ICER: {irt_speech_cost/irt_speech_icer:.6f}")
print(f"Intensive-block neighboring baselines: {irt_baselines}")
print(f"Speech gain at the intensive comparator derived from neighboring rows: {irt_comparison_gain}")
hippo_cost, hippo_gain, hippo_icer = D(50510), D("3.664"), D(13784)
hippo_abs = D("9.758")
ert_baselines = (D("15.760")-D("5.486"), D("14.588")-D("4.313"),
                 D("14.490")-D("4.215"))
qhalf, moneyhalf = D(".0005"), D(".5")
low, high = (hippo_cost-moneyhalf)/(hippo_gain+qhalf), (hippo_cost+moneyhalf)/(hippo_gain-qhalf)
print(f"Hippotherapy baseline implied by displayed row: {hippo_abs-hippo_gain}")
print(f"Emerging-block baseline implied by other rows: {ert_baselines}")
print(f"Displayed hippotherapy ICER: EUR {hippo_icer}; allowed range at reported gain: "
      f"EUR [{low:,.3f},{high:,.3f}]")
print(f"Illustrative absolute hippotherapy outcome if all other cells held fixed: "
      f"{min(ert_baselines)+hippo_gain}-{max(ert_baselines)+hippo_gain} QALYs")
assert (irt_speech_cost+moneyhalf)/(irt_speech_gain-qhalf) < irt_speech_icer-moneyhalf
assert abs(hippo_abs-hippo_gain-min(ert_baselines)) > D(".002")
assert low < hippo_icer < high
