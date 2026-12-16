"""Canada OFPD government deduction sign from figures and descriptions."""
government_other = -5670 - 187 + 3994 + 89
participant = 187 - 3994 - 2595 + 12852
for name, government_deduction in (("HTML descriptions", -2595), ("Published graphic", 2595)):
    government = government_other + government_deduction
    print(f"{name}: government CAD {government:+,}; participant CAD {participant:+,}; society CAD {government+participant:+,}")
