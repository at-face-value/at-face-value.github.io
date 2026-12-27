from decimal import Decimal as D
all_triage, intent=7601,458+3656
changes, pharmacy = 110+322+2587,322+2587
without, with_triage = D(458*220+3656*30),D(199*220+2016*30)+all_triage*D("12.50")
print(f"Pathway changes among intenders {changes/intent:.2%}; among all triages {changes/all_triage:.2%}")
print(f"Pharmacy-only among intenders {pharmacy/intent:.2%}")
print(f"Counterfactual EUR {without:,.2f}; post-triage EUR {with_triage:,.2f}; difference EUR {without-with_triage:,.2f}; break-even reduction {(without-with_triage)/without:.2%}")
