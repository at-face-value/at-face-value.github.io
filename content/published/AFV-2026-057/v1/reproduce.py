"""AFV-2026-057 v1: check official Webbers Falls BCA sensitivity NPV.

Standard library only. With no argument, reproduces the printed-table arithmetic.
Optionally pass ODOT's official `BCA Calculations.xlsx` path to trace cached
`Results` values and formulas read-only. The source workbook is not redistributed.
"""
from decimal import Decimal as D
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

for discount, benefits, costs, bcr, reported in (
    ('3.1%', D('8353.2'), D('107.8'), D('77.5'), D('8353.2')),
    ('7%', D('3576.7'), D('83.6'), D('42.8'), D('3576.7')),
):
    print(discount, 'printed ($m): benefits', benefits, 'costs', costs,
          'BCR', bcr, 'NPV', reported)
    print(discount, 'displayed-input NPV ($m):', benefits - costs,
          'gap ($m):', reported - (benefits-costs),
          'BCR from displayed inputs:', benefits / costs)
    assert reported != benefits-costs

if len(sys.argv) > 1:
    path = Path(sys.argv[1])
    with ZipFile(path) as z:
        workbook = ET.fromstring(z.read('xl/workbook.xml'))
        sheets = [(s.get('name'), s.get('sheetId'))
                  for s in workbook.findall('.//{*}sheet')]
        assert ('Results', '4') in sheets, sheets
        root = ET.fromstring(z.read('xl/worksheets/sheet3.xml'))
    cells = {}
    for c in root.findall('.//{*}sheetData/{*}row/{*}c'):
        if c.get('r') not in {'J17','J18','J19','J20','D57','D58','D59','D60'}:
            continue
        v, f = c.find('{*}v'), c.find('{*}f')
        cells[c.get('r')] = (D(v.text), f.text if f is not None else '')
    for ref in ('J17','J18','J19','J20','D57','D58','D59','D60'):
        print('Results!' + ref, 'cached:', cells[ref][0], 'formula:', cells[ref][1])
    benefit, cost, ratio, npv = (cells[ref][0] for ref in ('J17','J18','J19','J20'))
    print('Workbook correct NPV ($):', benefit-cost)
    print('Workbook reported-minus-correct NPV ($):', npv-(benefit-cost))
    assert cells['J19'][1] == 'J17/J18'
    assert cells['J20'][1] == 'J17-J19'
    assert abs(benefit/cost-ratio) < D('0.000001')
    assert abs(benefit-ratio-npv) < D('0.01')
    assert abs(cells['D60'][0] - npv/D(1000000)) < D('0.000001')
