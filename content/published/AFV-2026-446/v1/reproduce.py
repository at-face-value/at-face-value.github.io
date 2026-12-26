outlay = 16240000 / 471218
factor = .239
for label, gas in (("short run", .654), ("lifetime", 3.673)):
    print(f"{label}: EUR {outlay / gas:.4f}/MWh, EUR {outlay / gas / factor:.4f}/t")
print(f"Emissions factor implied by EUR 44/t: {outlay / 3.673 / 44:.5f} t/MWh")
