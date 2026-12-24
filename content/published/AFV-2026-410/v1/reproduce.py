dc = 2714151.38-2699912.96
dq = 21470.92-21469.96
threshold = 14445.70
low,high = (dc-.01)/(dq+.01),(dc+.01)/(dq-.01)
assert low > threshold
print(f"Incremental cost {dc:.2f}; additional QALYs {dq:.2f}; sequential ICER {dc/dq:.2f}")
print(f"Display-compatible ICER {low:.2f} to {high:.2f}")
print(f"One-time expected advantage {dc-threshold*dq:.2f}; bounds {dc-.01-threshold*(dq+.01):.2f} to {dc+.01-threshold*(dq-.01):.2f}")
print(f"Repeated advantage at 3 GDP per capita {3*threshold*dq-dc:.2f}")
