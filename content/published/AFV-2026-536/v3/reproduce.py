rows = ((2282.084828,3704.325759,25799.09612,56884.59669),(2108.923629,8230.314971,24206.55677,76316.45986),(2263.22662,4670.941374,34343.60695,77846.53734),(2102.983289,5780.497544,38891.7056,148460.2456),(2198.54488,1883.79247,18476.24834,3602.59807),(2551.524394,14134.89011,15070.67089,96049.07322),(2452.942815,2904.439098,19560.85856,33871.96075))
factor = sum(1.031**-year for year in range(1,21))/20
adjustments = [(cost,(factor-1)*sum(benefits)) for cost,*benefits in rows]
print(f'Annuity factor divided by 20: {factor:.7f}')
print(f'Change in gross mean across 1000 draws USD {sum(a for _,a in adjustments)/1000:,.2f}')
print(f'Adjusted mean of ratios: {29.8697167+sum(a/cost for cost,a in adjustments)/1000:.4f}')
