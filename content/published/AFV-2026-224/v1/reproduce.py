for yr,c,b in zip(range(2019,2024),(3.6,5.1,6.4,6.6,7.6),(0,1.3,5.2,9.3,10.5)):
 print(f"{yr}: net AUD {b-c:+.1f}m, BCR {b/c:.3f}")
print(f"Highest 2021 from rounding {(5.2+.05)/(6.4-.05):.3f}; lowest 2022 {(9.3-.05)/(6.6+.05):.3f}")
