from statistics import mean
for option,g,c,scenarios,earlier_g,earlier_c in (
    (1,27.20,9.11,(18.09,11.29,24.89),25.37,8.50),
    (2,27.38,11.54,(15.84,8.99,22.68),25.53,10.76),
):
    assert round(g-c,2) == round(mean(scenarios),2)
    print(f"Option {option}: final net {g-c:.2f}; final scenario mean {mean(scenarios):.5f}; "
          f"earlier net {earlier_g-earlier_c:.2f}; displayed difference {g-c-(earlier_g-earlier_c):.2f} AUDm")
print(f"Weighted preference margin AUDm final {18.09-15.84:.2f}, earlier {16.87-14.77:.2f}")
