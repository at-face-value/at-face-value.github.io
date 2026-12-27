from math import expm1
insured=(662017,874768,913875,1456329,1516464,1202618,1980761,1567581,1828452)
premium=(100900,103032,116196,239549,215372,240493,424359,422666,468743)
payout=(105084,21529,40426,84509,216490,217220,406930,105472,150033)
log_change=.852*.45
scale=5935*942.96*998
print(f'Log change: {log_change:.4f}; geometric illustration {expm1(log_change):.2%}')
print(f'Approximate income illustration MXN {log_change*scale/1e9:.3f}bn; same scale with geometric response MXN {expm1(log_change)*scale/1e9:.3f}bn')
print(f'{len(insured)} rows: insured MXN {sum(insured)/1e6:.6f}bn, premiums {sum(premium)/1e6:.6f}bn, claims {sum(payout)/1e6:.6f}bn; spread {sum(premium)/sum(payout)-1:.2%}')
