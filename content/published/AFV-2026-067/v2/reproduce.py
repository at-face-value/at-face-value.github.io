from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from math import fsum
import xml.etree.ElementTree as ET
from zipfile import ZipFile


parser = ArgumentParser(description="Reproduce the AFV check from the original publisher file.")
parser.add_argument("source", type=Path)
source = parser.parse_args().source
if sha256(source.read_bytes()).hexdigest() != '19449d32a0a04c0bc8983bc53b0f413d6ca9a15b771b4455fc110f0ec7dce37c':
    raise ValueError("Source file does not match the audited SHA-256")

with ZipFile(source) as workbook:
    def read_xml(name):
        return ET.fromstring(workbook.read(name))
    relationships = {el.get('Id'): el.get('Target') for el in read_xml('xl/_rels/workbook.xml.rels')}
    sheets = {
        sheet.get('name'): 'xl/' + relationships[sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
        for sheet in read_xml('xl/workbook.xml').findall('.//{*}sheet')
    }
    cells = {
        name: {cell.get('r'):cell for cell in read_xml(path).findall('.//{*}sheetData/{*}row/{*}c')}
        for name, path in sheets.items()
    }

def value(sheet, ref):
    return float(cells[sheet][ref].findtext('{*}v'))

def formula(sheet, ref):
    return cells[sheet][ref].findtext('{*}f')

def excel_col(number):
    head, tail = divmod(number - 1, 26)
    return (chr(64 + head) if head else '') + chr(65 + tail)

costs, benefits = {}, {}
for year in range(2023, 2054):
    col = excel_col(year - 2016)
    assert value('BCA',col + '2') == year
    assert value('BCA',col + '3') == year - 2020
    benefits[year] = value('Crash costs',excel_col(year - 2014) + '28')
    assert formula('BCA',col+'14') == f"'Crash costs'!{excel_col(year-2014)}28/{col}5"
    if year < 2028:
        costs[year] = value('Capital costs',excel_col(year - 2018) + '5')
        assert formula('BCA',col+'9') == f"'Capital costs'!{excel_col(year-2018)}5/{col}4"

print('workbook key formulas and cached values')
for ref in ['G4','G5','G9','G14','AK14','B9','B14','B15','B19','B20']:
    print(ref,formula('BCA',ref),value('BCA',ref))
for ref in ['B3','B4']:
    print('Look Up Data (1)',ref,value('Look Up Data (1)',ref))

def pv(stream, rate, base=2020):
    return fsum(amount/(1+rate)**(year-base) for year,amount in stream.items())

print('undiscounted sums',sum(costs.values()),sum(benefits.values()))
for label, base, rate_cost, rate_benefit in [
    ('published workbook',2020,.07,.03),('stated memo',2020,.07,.07),('memo Tables 7 and 12 tested at common base',2021,.07,.07),
    ('uniform 3%',2020,.03,.03),('uniform 7% with 2022 base',2022,.07,.07),
]:
    c,b=pv(costs,rate_cost,base),pv(benefits,rate_benefit,base)
    print(label,'PV cost',c,'PV benefit',b,'BCR',b/c,'NPV',b-c)

print('break-even omitted PV benefits at 7%',pv(costs,.07)-pv(benefits,.07))

# Modelled safety outcomes and present values, ODOT BCA workbook.
safety_outcomes = (5.75667, 4.54896, 2.78640)
print(f'Total modelled outcomes = {sum(safety_outcomes):.5f}; fatalities = {safety_outcomes[-1]:.5f}')
print(f'Share of safety PV from median factor at 7% = {9879180.36 / 9880172.53:.6%}')
