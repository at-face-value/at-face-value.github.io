standard, factor, reported = 1.21, 2, 3.6
gross = 1260 * 43.30
print(f"Expanded measurement-only percentage: {standard*factor:.2f}")
print(f"Implied overall standard uncertainty: {reported/factor:.2f}%")
print("No overall component budget or corrected interval inferred.")
print(f"Gross EUR {gross:.2f}; payback {95000/gross:.3f} years; including maintenance {95000/(gross-1425):.3f}")
