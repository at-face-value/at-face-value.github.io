control, assigned = 8087, 8011
fiscal = 2670
table_based = fiscal + control - assigned
print(f'Service cost difference: EUR {assigned-control:,} per person')
print(f'Table-based fiscal difference: EUR {table_based:,} per person')
print(f'Total for 2636 assigned: EUR {table_based*2636:,}')
