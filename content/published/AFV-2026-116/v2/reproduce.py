from decimal import Decimal as D

# D'Amico et al., six-month complete-case means in Table 3, p. 565.
for name, component_inputs, program, total in (
    ("ABCT + TAU", ("136.8", "327.4", "139.1", "94.3"), "250", "822.7"),
    ("MBSR + TAU", ("135.7", "384.3", "145.0", "90.1"), "250", "880.1"),
    ("TAU", ("222.0", "330.8", "158.8", "74.6"), "0", "786.1"),
):
    services = sum(map(D, component_inputs))
    program_cost, displayed_total = D(program), D(total)
    print(f"{name}: sum with programme {services+program_cost:.1f}; "
          f"displayed direct total {displayed_total:.1f}; "
          f"sum minus total {services+program_cost-displayed_total:+.1f}; "
          f"residual after services {displayed_total-services:+.1f} EUR")

# Table 4, adjusted contrasts with common TAU reference.
mbsr_increment, abct_increment = D("-14.77"), D("-68.46")
contrast = mbsr_increment-abct_increment
print(f"Adjusted between-programme cost contrast (EUR): {contrast:.2f}")
print(f"Adjusted between-programme ICUR (EUR/QALY): {contrast/D('.004'):,.2f}")
