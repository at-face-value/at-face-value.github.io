"""AFV-2026-045 v1: cross-chapter BDUK benefits and ratios (GBP millions)."""
from decimal import Decimal as D

cost = D('139.3')
cba = (D('395.1'), D('545.5'))
conclusions = (D('324'), D('430'))
direct = (D('70.720'), D('115.686'))
indirect = (D('146.455'), D('251.725'))
environment = (D('2.1'), D('2.5'))

assert D('261.7') + D('133.4') == cba[0]
assert D('317.9') + D('227.7') == D('545.6')
assert tuple(a + b for a, b in zip(direct, indirect)) == (D('217.175'), D('367.411'))

print('CBA BCR endpoints:', *(x/cost for x in cba))
print('Conclusions BCR endpoints using CBA cost:', *(x/cost for x in conclusions))
print('CBA less Conclusions benefits, GBP m:', *(a-b for a,b in zip(cba,conclusions)))
print('Direct plus indirect wellbeing, GBP m:', *(a+b for a,b in zip(direct,indirect)))
print('Conditional earnings + indirect wellbeing + environment, GBP m:',
      *(D('176')+i+e for i,e in zip(indirect,environment)))
print('Upper scheme sum less CBA combined upper, GBP m:', D('317.9')+D('227.7')-cba[1])
