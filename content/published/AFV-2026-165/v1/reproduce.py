"""Check expenditure horizons in Clascoterone review Table 11 (CAD)."""
from decimal import Decimal as D

agency = (5735745, 7254531, 7870962, 8602992, 29464230)
rows = {
    "Sponsor submitted": ((14162623,15954271,16895084,17934908,64946886),
                          (14162623,16551988,18859013,20923496,70497120), 5550234),
    "Sponsor corrected": ((14960770,16840747,17836054,18936639,68574210),
                          (14960770,17421393,19743891,21839869,73965923), 5391713),
    "CDA-AMC base": (agency, (5735745,12592970,25411549,35295189,79035453), 49571223),
    "CDA-AMC scenario 1": ((3613519,4570354,4958706,5419885,18562465),
                           (3613519,7933571,16009276,22235969,49792335), 31229870),
    "CDA-AMC scenario 2": ((4177533,5523877,6033921,6647329,22382661),
                           (4177533,10061551,20943419,29335697,64518200), 42135539),
    "CDA-AMC scenario 3": (agency, (5735745,9862410,16439708,21642388,53680251), 24216021),
    "CDA-AMC scenario 4": (agency, (5735745,7202844,7701135,8344560,28984284), -479946),
    "CDA-AMC scenario 5": (agency, (5735745,7508667,8705981,9873674,31824066), 2359836),
}
for label, (reference, new, incremental) in rows.items():
    assert reference[0] == new[0]
    for arm in (reference, new):
        assert abs(sum(arm[:4])-arm[4]) <= 1
    ref_three, new_three = sum(reference[1:4]), sum(new[1:4])
    print(f"{label}: Years 1–3 reference {ref_three:,}; new {new_three:,}; "
          f"difference {new_three-ref_three:,}; printed impact {incremental:,}; Year 0 {reference[0]:,}")
    assert abs(new_three - ref_three - incremental) <= 2
print(f"Agency base Year 0 / Years 1–3: {D(5735745)/D(23728485):.2%} reference; "
      f"{D(5735745)/D(73299708):.2%} new")
