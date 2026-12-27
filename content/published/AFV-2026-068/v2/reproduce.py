import subprocess
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from math import fsum
import re


parser = ArgumentParser(description="Reproduce the AFV check from the original publisher file.")
parser.add_argument("source", type=Path)
source = parser.parse_args().source
if sha256(source.read_bytes()).hexdigest() != 'e6f9b1976dff8c06a723e2ffe07a3dab8a916c8c7282bbbb4490ed495489fe9c':
    raise ValueError("Source file does not match the audited SHA-256")
raw = subprocess.run(["pdftotext", "-f", "40", "-l", "41", "-enc", "UTF-8", "-layout", str(source), "-"], check=True, capture_output=True, encoding="utf-8").stdout
section = raw.split('Table 4.4. Economic Analysis at Closing')[1].split('Key Assumptions')[0]
rows = {}
for line in section.splitlines():
    fields = line.split()
    if not fields or not re.fullmatch(r'20[1-6][0-9]', fields[0]):
        continue
    assert len(fields) == 8, (line, fields)
    nums = [int(s.replace(',', '').replace('(', '-').replace(')', '').replace('—', '0')) for s in fields[1:]]
    rows[int(fields[0])] = nums
assert list(rows) == list(range(2015,2061))
published = {year: row[-1] for year, row in rows.items()}
rebuilt = {year: row[-2] - row[2] for year, row in rows.items()}
components = {year: row[3] + row[4] - row[0] - row[1] for year, row in rows.items()}

def npv(rate, flow, base=2015):
    return fsum(net / (1 + rate)**(year - base) for year, net in flow.items())

def bisect(fn, low, high):
    low_sign = fn(low) > 0
    assert low_sign != (fn(high) > 0)
    for _ in range(80):
        mid = (low + high) / 2
        if (fn(mid) > 0) == low_sign:
            low = mid
        else:
            high = mid
    return (low + high) / 2

for label, flow in [('printed net',published),('printed totals',rebuilt),('printed components',components)]:
    root = bisect(lambda r: npv(r, flow), 0, 0.3)
    print(label, npv(.1, flow), root, npv(.123, flow))
print('row differences',[(year,published[year]-rebuilt[year],published[year]-components[year]) for year in rows if published[year] != rebuilt[year] or published[year] != components[year]])
for base in [2014,2015,2015.5,2016,2024]:
    print('base',base,npv(.10,published,base))
for rate in [.05,.06,.07,.08,.09,.1,.123]:
    print('rate',rate,npv(rate,published))
print('rate matching NPV', bisect(lambda r: npv(r,published) - 10427989, 0.01, .15))
for label, flow in [('omit O&M', {year:row[-1]+row[1] for year,row in rows.items()}),('flip O&M',{year:row[-1]+2*row[1] for year,row in rows.items()})]:
    print(label, npv(.1,flow), bisect(lambda r: npv(r,flow),.02,.35))
for last in [2044,2049,2054,2059,2060]:
    flow={y:v for y,v in published.items() if y<=last}
    print('end year',last,npv(.1,flow),bisect(lambda r: npv(r,flow),.01,.25))
print('positive NPV additions for missing common terminal value', (10427989-npv(.1,published))*1.1**45, -npv(.123,published)*1.123**45)

# World Bank ICR Table 4.2: net benefits and annual O&M, 2015-2060.
restructuring_nets = [-300000, -6171000, -3465773, -26101377, -5920602, 783836, 1830299, 1935233, 2044595, 2158532, 2277190, 2400723, 2529288, 2663045, 2802163, 2946810, 3097165, 3253407, 3415723, 3584304, 3759348, 3941058, 4129641, 4325313, 4528295, 4738812, 4957099, 5183395, 5417947, 5661009, 5912841, 6173713, 6443899, 6723684, 7013359, 7313224, 7623587, 7944764, 8277082, 8620874, 8976486, 9344270, 9724591, 10117821, 10524346, 10944558]
net_without_om = [0, -5821000, -3065773, -25551377, -5545329, 1149109, 2195572, 2300506, 2409868, 2523805, 2642463, 2765996, 2894561, 3028318, 3167436, 3312083, 3462438, 3618680, 3780996, 3949577, 4124621, 4306331, 4494914, 4690586, 4893568, 5104085, 5322372, 5548668, 5783220, 6026282, 6278114, 6538986, 6809172, 7088957, 7378632, 7678497, 7988860, 8310037, 8642355, 8986147, 9341759, 9709543, 10089864, 10483094, 10889619, 11309831]

historical_flow = dict(enumerate(restructuring_nets, 2015))
print(f'Table 4.2 NPV at 10%: USD {npv(.1, historical_flow):,.2f}')
print(f'Table 4.2 EIRR: {bisect(lambda rate: npv(rate, historical_flow), .01, .30):.6%}')
print(f'Table 4.2 end-of-first-year NPV: USD {npv(.1, historical_flow, 2014):,.2f}')
print(f'Table 4.2 NPV omitting O&M: USD {npv(.1, dict(enumerate(net_without_om,2015))):,.2f}')
