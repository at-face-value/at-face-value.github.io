from decimal import Decimal as D
cost = D('61.7')
for prose, net in [('190.8','41.305579'),('117.8','8.216991')]:
    gross = D(net)+cost
    print(f'Narrative gross less common cost EUR {D(prose)-cost}m; table implied gross EUR {gross}m; table BCR {gross/cost:.4f}')
