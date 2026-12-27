from decimal import Decimal as D
print(f"Pilot median differential per eHealth euro: {(4504-3616)/115:.2f}")
print(f"Pilot mean difference EUR {7143-5805:,}")
pre,post = D(7142),D(6756)
print(f"Later abstract displayed means: difference EUR {pre-post}; proportional difference {(pre-post)/pre:.4%}")
