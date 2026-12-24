b = .81
a = .97
lo = .805*.965
hi = .815*.975
assert hi < 13.19
print(f"Nominal share {160747/(160747+5000):.6%}")
print(f"Rebuilt benefits AUDm {b*a:.6f}; rounding interval {lo:.6f} to {hi:.6f}")
other_projects = (6.20, 4.76, 4.64, -.66, 2.19, 1.31, 8.84, 2.19)
print(f"Other eight project benefits AUDm {sum(other_projects):.2f}")
print(f"Portfolio residual AUDm {30.28-sum(other_projects):.2f}")
print(f"NPV range AUDm {lo-.225:.6f} to {hi-.215:.6f}")
print(f"BCR range {lo/.225:.6f} to {hi/.215:.6f}")
