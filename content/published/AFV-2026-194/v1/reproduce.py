# Hryshchuk and Parii (2024), Table 4 and the abstract and Results.
components = (21513, 5128, 897, 385, 641)
table_total, narrative_total = 28564, 25864
assert sum(components) == table_total
print(f"Year-one component sum: USD {sum(components):,}")
print(f"Year-one narrative amount: USD {narrative_total:,}")
print(f"Difference per recipient: USD {table_total-narrative_total:,}")
print(f"Hypothetical undiscounted difference if applied to all 1,675 at entry: "
      f"USD {(table_total-narrative_total)*1675:,}")
print(f"Subsequent-year components: USD {sum((4359,769,385,256)):,}")
