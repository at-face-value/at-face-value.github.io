# Nutrient, current, expanded in billions from https://raw.githubusercontent.com/cfree14/fortification/2814499b9decb177a7ca3cdee0036e3929733ce2/tables/TableSX_global_results.csv
from decimal import Decimal as D
rows = [('Iodine', '0.472591808424578', '0.0436961066566454'), ('Iron', '3.27036381423655', '1.69992965834425'), ('Folate', '3.42824443563865', '0.838093104236693'), ('Zinc', '3.1419049071746', '0.899604072734743'), ('Thiamin', '1.95037978200624', '0.669048210134667'), ('Vitamin A', '3.37644006628199', '0.927153528020718'), ('Riboflavin', '3.87318207178721', '2.32382357602201'), ('Niacin', '1.5130663137863', '0.827861273388818'), ('Vitamin B6', '3.73120874974771', '1.74430543828602'), ('Vitamin B12', '2.84133891946416', '1.33819811276251'), ('Calcium', '4.93644071266414', '3.85855095953414'), ('Vitamin E', '5.06338475253883', '4.72005748118844'), ('Selenium', '1.00836587950191', '0.997417802024698')]
diff = {name:D(current)-D(expanded) for name,current,expanded in rows}
assert len(diff)==13
b=diff['Vitamin B6']
total=sum(diff.values())
print('B6 reduction, billions:',b)
print('B6 reduction, millions:',b*1000)
print('Multiple of printed 2.0 million:',b/D('.002'))
print('All 13 reductions, billions:',total)
assert round(b,3)==D('1.987') and round(total,1)==D('17.7')
