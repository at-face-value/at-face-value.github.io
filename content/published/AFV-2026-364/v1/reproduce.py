for name, base, operating, benefit, combined in (
    ("No GHG", 19735, 19237, -4318, -4318),
    ("Low carbon value", 89760, 89262, 58705, 58705),
    ("High carbon value", 159554, 159056, 121520, 121520),
):
    reconstructed = operating + benefit - base
    assert combined-reconstructed == 498 and abs(combined-reconstructed) > 2
    print(f"{name}: reported combined USD thousands {combined:,}; "
          f"reconstructed {reconstructed:,}; remaining gap {combined-reconstructed:,}")
