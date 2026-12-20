from itertools import accumulate
from math import fsum

# Baljoon et al. (2026), Table 1. Entries are ordered from best VA to death.
FAR = [
    [.9496,.0112,0,0,0,.0077],
    [.0173,.9323,.0112,0,0,.0077],
    [0,.0497,.8999,.0112,0,.0077],
    [0,0,.0546,.8878,.0184,.0077],
    [0,0,0,.0546,.9062,.0077],
]
AFL = [
    [.9261,.0347,0,0,0,.0077],
    [.0168,.9093,.0347,0,0,.0077],
    [0,.0465,.8796,.0347,0,.0077],
    [0,0,.0130,.9293,.0185,.0077],
    [0,0,0,.0130,.9478,.0077],
]
# Supplement Table S6 lists the same health-state movements, but different
# probabilities of remaining in the same state, and 0.0099 death probability.
S6 = {
    "Faricimab": [.9798,.9616,.9292,.9171,.9355],
    "Aflibercept": [.9554,.9386,.9089,.9586,.9771],
}
UTILITY = [.770,.697,.608,.543,.438,0]  # Article Table 3
START = [.1375/2, .1375/2+.5755/2, .5755/2+.287/3, .287/3, .287/3, 0]
SAVINGS = 9570
WTP = 100000

def matrix_with_convention(name, rows, convention):
    result = []
    for state, data in enumerate(rows):
        row = data[:]
        if convention == "remain residual":
            row[state] += 1 - fsum(row)
        if convention == "conditional survival":
            live = fsum(row[:-1])
            row[:-1] = [value*(1-row[-1])/live for value in row[:-1]]
        if convention == "normalize every entry":
            row = [value/fsum(row) for value in row]
        if convention == "assign residual to death":
            row[-1] += 1 - fsum(row)
        if convention == "supplement S6":
            row[state], row[-1] = S6[name][state], .0099
        result.append(row)
    return result + [[0,0,0,0,0,1]]

def trajectory(matrix, start=START):
    states = [start]
    for _ in range(20):
        states.append([fsum(n * row[j] for n, row in zip(states[-1], matrix)) for j in range(6)])
    return states

def qaly(states, rate=.03, timing="start"):
    total = 0
    for cycle, (before, after) in enumerate(zip(states,states[1:])):
        values = [fsum(n * u for n,u in zip(dist,UTILITY)) for dist in (before,after)]
        utility = {"start":values[0],"mid":sum(values)/2,"end":values[1]}[timing]
        total += .25 * utility / (1+rate)**max(0,cycle/4-1)
    return total

def main():
    for name, table in (("Faricimab",FAR),("Aflibercept",AFL)):
        print(name)
        print("  Table 1 sums", [f"{fsum(row):.4f}" for row in table])
        print("  Table 1 diagonal-plus-residual", [f"{row[i]+1-fsum(row):.4f}" for i,row in enumerate(table)])
        print("  S6 sums", [f"{fsum(row):.4f}" for row in matrix_with_convention(name,table,"supplement S6")[:5]])
        top_survival = max(fsum(row[:-1]) for row in table)
        upper = .25 * UTILITY[0] * sum(top_survival**cycle for cycle in range(20))
        print(f"  Literal 20-cycle undiscounted QALY upper bound (highest utility, most favorable start-cycle bookkeeping) {upper:.6f}")
    print("Initial illustrative S2 split", [f"{entry:.6f}" for entry in START])
    for rule in ("printed","remain residual","conditional survival","normalize every entry","assign residual to death","supplement S6"):
        mats = [matrix_with_convention(name,table,rule) for name,table in (("Faricimab",FAR),("Aflibercept",AFL))]
        paths = [trajectory(mat) for mat in mats]
        print(rule)
        for name, states in zip(("Faricimab","Aflibercept"),paths):
            end = states[-1]
            print(f"  {name:12s} stage-20 total {fsum(end):.6f} "
                  f"VA + death {' '.join(f'{val:.6f}' for val in end)}")
        for rate, timing in ((0,"start"),(.03,"start"),(.03,"mid"),(.03,"end"),(.06,"mid")):
            a,b = (qaly(traj,rate,timing) for traj in paths)
            print(f"  discount {rate:.0%}, reward {timing}: QALY {a:.6f} vs {b:.6f}; "
                  f"delta {a-b:+.6f}; fixed-cost INMB {WTP*(a-b)+SAVINGS:+.2f}")
        if rule == "remain residual":
            for mat in mats:
                for row in mat:
                    assert abs(fsum(row)-1) < 1e-12
                cutoffs = [list(accumulate(row))[:5] for row in mat]
                # Each kernel preserves the ranking by VA; death is last.
                assert all(x + 1e-12 >= y for p,q in zip(cutoffs,cutoffs[1:]) for x,y in zip(p,q))
            cuts_f, cuts_a = [[list(accumulate(row))[:5] for row in mat] for mat in mats]
            assert all(x + 1e-12 >= y for p,q in zip(cuts_f,cuts_a) for x,y in zip(p,q))
            deltas=[]
            for start in ([int(i==j) for i in range(6)] for j in range(5)):
                deltas.append(qaly(trajectory(mats[0],start))-qaly(trajectory(mats[1],start)))
            print("  common starting state QALY differences", " ".join(f"{v:+.6f}" for v in deltas))
    print(f"Given the published cost difference, maximum QALY gain for aflibercept at parity: {SAVINGS/WTP:.4f}")
    print(f"At the reported incremental NMB, implied incremental QALY: {(17981-SAVINGS)/WTP:.5f}")

if __name__ == "__main__":
    main()
