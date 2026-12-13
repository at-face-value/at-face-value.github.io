from decimal import Decimal as D

gross = D('561178981.36')
annual = sum(map(D, ['19389874', '33036243', '34663543', '32395446', '1107300']))
tertiary_gross = D('210958') * D('2109.58')
tertiary_annual = D('712052') + 3 * D('1246092')
area_cost = D('3592') * D('2109.58')

assert annual == D('120592406')
assert tertiary_gross == D('445032777.64')
assert tertiary_annual == D('4450328')
assert area_cost == D('7577611.36')

for label, value in [
    ('Printed gross total', gross),
    ('Five annual total costs', annual),
    ('Gross less annual costs', gross - annual),
    ('Tertiary gross row', tertiary_gross),
    ('Tertiary annual sum', tertiary_annual),
    ('Tertiary gross less annual', tertiary_gross - tertiary_annual),
    ('Stated tertiary area times unit', area_cost),
    ('Phase 1 approximate PV cost', D('75303975') / (1 - D('0.32'))),
    ('Phase 2 approximate PV cost', D('64838897.04') / (1 - D('0.42'))),
]:
    print(f'{label}: {value}')
