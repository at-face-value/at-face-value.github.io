from decimal import Decimal as D

# Nguyen et al. (2026), Tables 3 and 4: immediate minus delayed surgery.
rows = (
    ("Base case", -3335, ".005"),
    ("Drug cost +100%", -2673, ".005"),
    ("Outpatient cost +100%", -1012, ".005"),
    ("Travel cost +100%", -1345, ".005"),
    ("Food cost +100%", -2834, ".005"),
    ("Indirect cost +100%", -1040, ".005"),
    ("Second-eye reimbursement -25%", -1585, ".005"),
    ("Second-eye reimbursement -50%", 165, ".005"),
    ("Second-eye reimbursement -75%", 1915, ".005"),
    ("QALYs lowered by 5%", -3335, "-.0065"),
    ("QALYs lowered by 10%", -3335, "-.018"),
    ("QALYs lowered by 15%", -3335, "-.0295"),
)
threshold = D(160_000)
for title, cost, effect in rows:
    dq = D(effect)
    ratio = D(cost) / dq
    inmb = threshold*dq-cost
    print(f"{title:34s} dC {cost:+5d} THB   dQ {dq:+.4f}   ICER {ratio:+,.2f}   "
          f"INMB {inmb:+,.2f} THB   {'Immediate' if inmb>0 else 'Delayed'} preferred")
baseline = D(".230")
comparator = D(".225")
for loss, row in zip((D(".05"),D(".10"),D(".15")),rows[-3:]):
    assert baseline * (1 - loss) - comparator == D(row[2])
max_loss = D(3335)/threshold
max_cut = (baseline - comparator + max_loss) / baseline
print(f"QALY loss at break-even if the saving holds: {max_loss:.8f}")
print(f"Equivalent reduction from published ISBCS QALYs: {max_cut:.4%}")
print(f"Second-eye reimbursement reduction at parity if the table's linear change continues: {(D(4135)/7000):.4%}")
