counts=[8,5,-4,4]
prices=[20618,761,4648,1859]
print(f'Raw-count office subtotal EUR {sum(a*b for a,b in zip(counts,prices)):,}')
