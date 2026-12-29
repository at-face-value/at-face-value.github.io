from fractions import Fraction as F
conditional,unconditional=F(59410),F(26644)
q1,qother=F(70,100),F(1,100)
c1=(5*unconditional-qother*5*conditional)/(q1-qother)
cother=(5*conditional-c1)/4
C=(c1+4*cother)/5
U=(q1*c1+4*qother*cother)/5
assert (C,U)==(conditional,unconditional) and min(c1,cother)>0
print("Hypothetical example, not actual simulation:")
print(f"Supported-round costs EUR {float(c1):,.6f}, {float(cother):,.6f}")
print(f"Conditional EUR {float(C):,.2f}, unconditional EUR {float(U):,.2f}, ratio {float(U/C):.4%}")
print(f"Supported firm-rounds {74/500:.1%}; applications {76/500:.1%}; 2 rejected")
