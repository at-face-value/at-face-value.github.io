MARKERS = (
    (214.789909, 352.471588),
    (232.129906, 494.971588),
    (221.989906, 478.231598),
    (269.869888, 461.911591),
    (203.149895, 501.451569),
    (327.82988, 456.751587),
    (349.549881, 512.491577),
    (262.609909, 431.791595),
    (374.210007, 484.771576),
    (221.989906, 481.411591),
    (198.829903, 359.791595),
    (359.689896, 474.331696),
    (200.269905, 368.911591),
    (187.189903, 440.131592),
    (269.869888, 478.891571),
    (294.469894, 428.911591),
    (200.269905, 439.291595),
    (308.989883, 500.011597),
    (221.989906, 446.791595),
    (178.549904, 408.391571),
    (220.549904, 472.771576),
    (361.189896, 493.051575),
    (179.989906, 415.291595),
    (455.36998, 448.22998),
)

# PDF page 52, using chart axis positions in PDF points.
x0, x250, y0, y8000 = 143.7419, 506.1379, 551.4532, 319.8670
points = [
    (round(250*(x-x0)/(x250-x0)), 8000*(y0-y)/(y0-y8000))
    for x, y in MARKERS
]
n = sum(count for count, _ in points)
spending = sum(count*amount for count, amount in points)
unweighted = sum(amount for _, amount in points)/len(points)
assert len(points) == 24 and n == 1977
table = 4_517_480
assert spending - table > n*10
print(f"Points {len(points)}; recipients {n}; unweighted costs GBP {unweighted:,.2f}")
print(f"Implied spending GBP {spending:,.2f}; difference GBP {spending-table:,.2f}")
print(f"Difference {spending/table-1:.3%}; +/- GBP 10/point gives aggregate tolerance GBP {n*10:,}")
print(f"Weighted plotted ratio GBP {spending/n:,.2f}; conditional pooled table ratio GBP {table/n:,.2f}")
