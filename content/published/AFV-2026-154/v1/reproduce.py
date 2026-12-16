from decimal import Decimal as D

# Farmer et al., Tables 44–45, p. 66, disclosed rows only.
rows = {
    "BoneView": ("-821343.80", "-25.35", ("17.342", "2.668"), (".013", ".002")),
    "Rayvolve": ("3958951.82", "-26.68", ("-224.112", "-158.746"), ("-.168", "-.119")),
}
for name, (cost, effect, printed, per_person) in rows.items():
    for threshold, nhb, person in zip((D(20000), D(30000)), printed, per_person):
        inferred = D(effect) - D(cost) / threshold
        uncertainty = D(".005") * (1 + 1 / threshold) + D(".0005")
        assert abs(inferred - D(nhb)) > uncertainty
        assert D(person) * 1334 == D(nhb)
        print(f"{name}, GBP {threshold}: implied {inferred:.6f}, printed {nhb}, scaled display {D(person) * 1334}.")
