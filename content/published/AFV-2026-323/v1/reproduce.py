from decimal import Decimal as D
rows = [
    ("6MMD",225,"87.2","-6.60"), ("Adolescent group",238,"90.5","-4.10"),
    ("3MMD",248,"79.2","-18.08"),("Appointment spacing",218,"88.9","-6.26"),
    ("CAG",199,"93.0","-5.85"),("FastTrack",212,"92.9","-5.09"),
    ("Key population",226,"90.0","-5.15"),("MCH",223,"90.7","-5.11"),
    ("Peer led",240,"83.3","-8.21"),
]
for name,cost,percentage,reported in rows:
    delta = D(percentage)-D("76.6")
    value = (D(cost)-295)/delta
    assert abs(value-D(reported)) < D(".005")
    assert delta > 0 and cost < 295
    print(f"{name}: USD {value:.4f} per point; USD {100*value:.2f} per patient")
exact = D(-70)/(D(34)/39-D(301)/393)
print(f"6MMD at observed exact fractions: USD {exact:.2f} per retained patient")
print("Rescaled 6MMD reported 95% endpoints: USD -920 and -410")
