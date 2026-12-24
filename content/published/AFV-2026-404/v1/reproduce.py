delta_c = 522.74-389.26
for month,main,discussion in ((12,921,899),(18,7458,7064)):
    assert abs(main-discussion) > 1 and max(main,discussion) < 10000
    print(f"Month {month}: gap USD {main-discussion:,} ({(main-discussion)/main:.3%}); implied increments {delta_c/main:.6f}, {delta_c/discussion:.6f}")
