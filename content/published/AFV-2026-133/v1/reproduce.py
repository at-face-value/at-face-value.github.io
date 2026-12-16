"""Justus et al. Tables 5 and 6 actor allocation at 12%, 2015--2035."""
actors = ("Seed houses/merchants", "Seed multipliers", "Farmers", "Traders", "Processors")
values = {
    "Zimbabwe": (104_829_907, 62_624_594, 386_810_896, 274_531_231, 537_930_205),
    "Burundi": (1_356_372, 2_173_978, 2_478_728_004, 724_155_706, 1_346_495),
}
for country, amounts in values.items():
    total = sum(amounts)
    scores = [amount / total for amount in amounts]
    print(f"{country}, Table 5 total: USD {total:,}")
    for actor, share in zip(actors, scores):
        print(f"  {actor}: {share:.6%}")
    print(f"  Farmers + traders {scores[2]+scores[3]:.6%}; farmers + processors {scores[2]+scores[4]:.6%}")
    print(f"  Without seed actors: farmers + traders {(amounts[2]+amounts[3])/sum(amounts[2:]):.6%}")
female, male = 991_491_202, 1_487_236_802
for label, amount in (("Female", female), ("Male", male)):
    print(f"Burundi Table 6, {label}: USD {amount:,}; {amount/(female+male):.6%}")
print(f"Difference between displayed Burundi gender allocations: USD {male-female:,}")
for actor, amount, prose_share in zip(actors[2:], values["Zimbabwe"][2:], (.41, .24, .23)):
    print(f"Zimbabwe total implied by {actor} amount and prose share {prose_share:.0%}: USD {amount/prose_share:,.0f}")
