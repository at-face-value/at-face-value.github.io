a=.53
b=1-a
print(f"Annex achieved {a:.0%}, complement {b:.0%}")
print(f"Relative gross benefit change {(b/a-1):.2%}")
print(f"Mechanical rounded NPV products GBP {89000*a:.0f}, GBP {89000*b:.0f}; published GBP 43000")
