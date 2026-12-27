gross = 427609341
base = 140949205 + 203994745
public, private, margin = 39207152,4011830,14629439
b_public, b_private = gross/(base+public),gross/(base+private)
print(f"Financial BCRs {b_public:.6f} and {b_private:.6f}; relative change {b_private/b_public-1:.2%}")
print(f"Ratio of excess over one: {(b_private-1)/(b_public-1):.4f}")
print(f"Private share of disclosed public losses {private/public:.2%}; share of recurring margin only {private/margin:.2%}")
