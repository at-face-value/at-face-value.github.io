"""Printed-value checks for AFV-2026-042. Python 3 standard library only."""

cases = {
    "Malaysia / MYR": {
        "reference": 863_972_353,
        "biosimilar": 647_979_265,
        "printed_impact": 215_993_088,
        "annual_impacts": [38_621_457, 40_958_393, 43_252_282, 45_488_446, 47_672_510],
        "figure_2_base": 198_014_840,
        "discussion_rounded": 198_000_000,
    },
    "Thailand / THB": {
        "reference": 179_516_411_035,
        "biosimilar": 134_637_308_276,
        "printed_impact": 44_879_102_759,
        "annual_impacts": [8_629_439_661, 8_807_911_696, 8_980_993_017,
                           9_148_917_376, 9_311_841_008],
        "figure_2_base": 36_914_953_460,
        "discussion_rounded": 35_500_000_000,
    },
}

for country, x in cases.items():
    saving = x["reference"] - x["biosimilar"]
    assert saving == x["printed_impact"]
    annual_offset = sum(x["annual_impacts"]) - saving
    assert abs(annual_offset) <= 1
    print(country)
    print(f"  Table reference minus biosimilar = {saving:,}")
    print(f"  Annual-impact sum minus Table total = {annual_offset:+,}")
    print(f"  Figure 2 stated base case = {x['figure_2_base']:,}")
    print(f"  Discussion/Conclusions approximate = {x['discussion_rounded']:,}")
    print(f"  Table minus Figure 2 = {saving-x['figure_2_base']:,} ({(saving-x['figure_2_base'])/saving:.2%} of Table)")
    print(f"  Table minus approximate narrative = {saving-x['discussion_rounded']:,} ({(saving-x['discussion_rounded'])/saving:.2%} of Table)")
    print(f"  Figure 2 minus approximate narrative = {x['figure_2_base']-x['discussion_rounded']:,}")
