"""Check the NCC commercial-building electrification crossover from published tables."""
from decimal import Decimal as D

decision = (
    (D("10060.67"), D("9388.30")),   # Table 7.16, identical to Table 7.1 energy totals
    (D("10027.42"), D("10427.48")),  # Table 7.16, identical to Table 7.14 energy totals
)
consultation = (
    (D("12699.8"), D("12371.9")),  # Table 6.12, no conversion
    (D("11284.3"), D("12130.3")),  # Table 6.12, mandatory conversion
)


def expected_value_endpoints(name, endpoints):
    no_conversion, conversion = [s3 - s2 for s2, s3 in endpoints]
    probability = -no_conversion / (conversion - no_conversion)
    assert D(0) < probability < D(1)
    level2, level3 = [(1 - probability) * x + probability * y for x, y in zip(*endpoints)]
    assert abs(level2 - level3) < D("0.000001")
    print(f"{name}: Level 3 less Level 2, AUD million: {no_conversion}, {conversion}")
    print(f"  Break-even probability: {probability:.8%}")
    print(f"  Common expected value from displayed inputs: {level2:.8f} AUD million")
    return probability


assert expected_value_endpoints("Decision, Table 7.16", decision).quantize(D(".01")) == D(".63")
assert expected_value_endpoints("Consultation, Table 6.12", consultation).quantize(D(".01")) == D(".28")

# Table 7.25 publishes these cases in whole AUD millions.
for label, endpoints in (
    ("100% dual-fuel offset", ((10061, 10119), (10027, 10427))),
    ("100% electrify now", ((10061, 7856), (10027, 9455))),
):
    no_conversion, conversion = [s3 - s2 for s2, s3 in endpoints]
    assert no_conversion * conversion > 0
    preferred = 3 if no_conversion > 0 else 2
    print(f"Decision sensitivity, {label}: Level 3 less Level 2, AUD million: "
          f"{no_conversion:+}, {conversion:+}. Level {preferred} has higher benefits in both.")


# Table 7.14 nationwide mandatory-conversion values and Table 7.25 all-offset
# values with the same future scenario are equal at Table 7.25 precision.
mandatory_summary = [D("6806.12"), D("10027.42"), D("10427.48")]
all_offset_mandatory = [6806, 10027, 10427]
assert [amount.quantize(D("1")) for amount in mandatory_summary] == all_offset_mandatory
print("Table 7.14 rounding and the Table 7.25 all-offset mandatory row agree:",
      ", ".join(f"{value:,}" for value in all_offset_mandatory), "AUD million")
