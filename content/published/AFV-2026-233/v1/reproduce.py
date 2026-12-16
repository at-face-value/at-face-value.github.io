annual_pmt = [3297137, 5724267, 10020074, 9406889, 5651343, 70377]
printed_savings = [1.5, 2.6, 4.6, 4.3, 2.6, .03]
operating_start = [2026, 2027, 2028, 2027, 2027, 2026]
headline = [-780.9, -1151.2, -1865.8, -1120.4, -1536.5, -1115.1]
for i, (pmt, pub, start, npv) in enumerate(zip(annual_pmt, printed_savings, operating_start, headline), 1):
    direct = pmt*.46/1e6
    stated = direct/1.67
    factor = sum(1/(1.07)**(year-2022) for year in range(start, start+30))
    reduction_pv = (direct-stated)*factor
    digits = 1 if i < 6 else 2
    assert round(direct, digits) == pub and round(stated, digits) != pub
    print(f"Alt {i}: table {pub:.2f}m; rate×PMT {direct:.4f}m; rate×PMT/1.67 {stated:.4f}m; same-basis PV reduction {reduction_pv:.4f}m; NPV after isolated adjustment about {npv-reduction_pv:.2f}m.")
