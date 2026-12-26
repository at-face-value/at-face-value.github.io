from decimal import Decimal as D

# Vardaki et al. (2026), Table 1: RT cohort and each row's hypothetical comparator.
rows = (
    ("2D","5560.00",".352","2787.00",".1394"),
    ("3D-CRT","6425.00",".511","5365.88",".5230"),
    ("IMRT","6143.78",".388","5317.05",".3820"),
    ("VMAT","7736.59",".450","9024.23",".4936"),
    ("Pooled","6652.07",".428","6367.93",".4368"),
)
threshold = D(30_000)
observed = []
for name,no_cost,no_q,rt_cost,rt_q in rows:
    dc, dq = D(rt_cost)-D(no_cost), D(rt_q)-D(no_q)
    print(f"{name:8s} dC {dc:+8.2f} EUR   dQ {dq:+.4f}   ICER {dc/dq:+12.2f} EUR/QALY   "
          f"INMB {threshold*dq-dc:+.2f} EUR")
    if name != "Pooled":
        observed.append((name,D(rt_cost),D(rt_q)))

savings = D("826.73")
q_loss_display = D(".0060")
q_loss_implied = savings/D("135529.51")
print(f"IMRT display-only value of QALY at parity: EUR {savings/q_loss_display:,.2f}")
print(f"IMRT QALY loss implied by the published ICER: {q_loss_implied:.9f}")
print(f"IMRT INMB using the published ICER implied loss: EUR {savings-threshold*q_loss_implied:+.2f}")
print(f"IMRT QALY loss allowed at the article's threshold: {savings/threshold:.7f}")
# RT utility shown to 4 decimals, comparator to 3 decimals, each cost to cents.
q_half_width = D(".00005")+D(".0005")
cost_half_width = D(".005")+D(".005")
print(f"IMRT INMB range from display rounding: EUR "
      f"{savings-cost_half_width-threshold*(q_loss_display+q_half_width):+.2f} to "
      f"{savings+cost_half_width-threshold*(q_loss_display-q_half_width):+.2f}")
print("Illustrative raw-mean comparison among RT cohorts; comparability is not assumed by the study.")
for name,cost,qaly in observed:
    print(f"{name:8s} raw NMB at article threshold EUR {threshold*qaly-cost:+.2f}")
a,b,c,_ = observed
def slope(x,y):
    return (y[1]-x[1])/(y[2]-x[2])
print(f"2D to IMRT raw incremental ratio: EUR {slope(a,c):,.2f}; "
      f"IMRT to 3D-CRT: EUR {slope(c,b):,.2f}; "
      f"2D to 3D-CRT: EUR {slope(a,b):,.2f}")
assert slope(a,c)>slope(c,b)
assert b[1]<observed[3][1] and b[2]>observed[3][2]

# Vardaki et al., Table S1, NSCLC row. Mulvenna et al., QUARTZ, Results at Figure 2C.
osc_days = D("41.7")
osc_years = osc_days / D("365.25")
s1_selected, s1_attributed = D(".30"), D(".38")
assert osc_years < s1_selected < s1_attributed
print(f"QUARTZ optimal supportive care alone: {osc_days} quality-adjusted days = {osc_years:.5f} QALY")
print(f"S1 NSCLC: {s1_selected} QALY is below the attributed {s1_attributed} but above the trial mean.")
print("S1 NSCLC proxy: EUR 6,000 and 0.30 QALY. Table 2 lung proxy: EUR 2,300 and 0.110 QALY.")
print("No replacement of Table 1 IMRT costs or QALYs with a disease-specific proxy.")
imrt_nmb = threshold * D(".3820") - D("5317.05")
proxy_nmb = threshold * D(".388") - D("6143.78")
assert imrt_nmb - proxy_nmb == D("646.73")
print(f"IMRT and comparator net monetary benefits: EUR {imrt_nmb:,.2f} and EUR {proxy_nmb:,.2f}")
print(f"Comparator cost at parity with 0.388 QALY: EUR {threshold*D('.388')-imrt_nmb:,.2f}")
print(f"Comparator QALYs at parity with EUR 6,143.78: {(imrt_nmb+D('6143.78'))/threshold:.5f}")
