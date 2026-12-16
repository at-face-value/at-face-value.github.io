payer_delivery, payer_total, society_delivery, society_total = 79, 118, 99, 138
for label, cost in (("payer delivery", payer_delivery), ("payer total", payer_total), ("societal delivery", society_delivery), ("societal total", society_total)):
    print(f"{label}: cost EUR {cost}; cost/CBCL point EUR {cost/1.402:.3f}; cost/positive parenting point EUR {cost/.131:.3f}; cost/dysfunctional parenting point EUR {cost/.118:.3f}")
print(f"EUR 99 as payer total would be {100*(99/118-1):.2f}% below the supplement's payer total.")
assert round(118/1.402) == 84 and round(99/1.402) == 71
