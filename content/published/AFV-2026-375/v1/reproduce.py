from decimal import Decimal as D
other = D("331.06")
for group, wage, legacy, printed_total in (
    ("Physician", "194.70", "3.20", 576),
    ("Physician assistant", "93.41", "1.54", 449),
    ("Nurse practitioner", "90.57", "1.50", 445),
):
    final_rate = (D(wage)*D(".017")).quantize(D(".01"))
    final = other+74*final_rate
    earlier = other+74*D(legacy)
    assert round(final) == printed_total
    print(f"{group}: final rate USD {final_rate}, annual total {final}, earlier prose {earlier}, increment {final-earlier}")
