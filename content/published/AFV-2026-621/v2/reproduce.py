ordinary, enhanced = (1492,1200),(1522,1440)
for label,(b,c) in zip(["Ordinary","Larger"],[ordinary,enhanced]):
    print(f"{label} ratio {b/c:.4f}; NPV USD {b-c:,}")
print(f"Incremental benefit USD {enhanced[0]-ordinary[0]:,}; cost USD {enhanced[1]-ordinary[1]:,}; NPV USD {(enhanced[0]-enhanced[1])-(ordinary[0]-ordinary[1]):,}")
print(f"Shorter scenario incremental NPV USD {-7-109:,}")
