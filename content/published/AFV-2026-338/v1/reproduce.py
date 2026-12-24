from decimal import Decimal as D
zero, five = D("257.52"),D("327.12")
calibration = 5/(five-zero)
capital=(zero-D("200.16"))*calibration
operating=(D("200.16")-D("158.16"))*calibration
for scenario, coordinate, printed_bcr, printed_npv in (
    ("Low","329.16",".5","-.1"),("Core","364.92","1.1",".6"),("High","426.36","2.2","5.0"),
):
    benefit=(D(coordinate)-zero)*calibration
    npv=benefit-capital-operating
    bcr=(benefit-operating)/capital
    assert round(bcr,1)==D(printed_bcr)
    assert (round(npv,1)==D(printed_npv)) == (scenario!="Low")
    print(f"{scenario}: benefit USD {benefit:.3f}bn; NPV USD {npv:+.3f}bn; USDOT BCR {bcr:.3f}")
print(f"Capital USD {capital:.3f}bn; operating USD {operating:.3f}bn")
