for name,npv,bcr,bc,cc,reported in (
    ("Favorable 4%",655.20,43.20,1.1,.9,723.80),
    ("Adverse 8%",203.40,15,.9,1.1,239.10),
):
    cost=npv/(bcr-1)
    benefit=npv+cost
    net=bc*benefit-cc*cost
    print(f"{name}: benefits USDm {benefit:.6f}; costs {cost:.6f}; stress NPV {net:.6f}; "
          f"reported less estimated {reported-net:+.6f}; stress BCR {bc*benefit/(cc*cost):.6f}")
    if cc>1:
        assert net < npv < reported
