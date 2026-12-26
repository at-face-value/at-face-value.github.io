for label, cost, n in zip(('Current', 'Centralised', 'Decentralised'), (191472, 122352, 126838), (6025, 6114, 6280)):
    print(f'{label}: cost per success USD {cost/n:.2f}, cost per patient USD {cost/9415:.2f}, success {n/9415:.2%}, modeled cost reduction USD {191472-cost:,}')
