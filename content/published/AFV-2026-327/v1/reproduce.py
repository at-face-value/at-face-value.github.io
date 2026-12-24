from decimal import Decimal as D
factor = sum(D("1.05")**-year for year in range(1,16))
for name,population,reported in (("Chanthabouly",32639,776),("Sikottabong",64623,1537),
                                 ("Xaysetha",61396,1461),("Sisattanak",31441,748)):
    base = population*(-80+(D("5.76")-10)*factor)
    fingerprint = population*(10*factor-80)
    assert base < 0 and int(fingerprint/1000) == reported
    print(f"{name}: tariff ENPV USD {base:,.2f}; alternate USD {fingerprint:,.2f}")
print(f"WTP BCR {(D('5.76')*factor/(80+10*factor)):.5f}")
for tariff in ("5.76","19.08"):
    print(f"Alternate quotient at annual tariff {tariff}: {D(tariff)*factor/(10*factor-80):.5f}")
