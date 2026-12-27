from decimal import Decimal as D
visit, remote, repeat, ae, severe = map(D,('120','20','.20','16.35','11.48'))
half = D('.50')
print(f'Table 5a savings from S2: EUR {visit-remote-ae*half:.3f}')
print(f'Table 5b savings from S2: EUR {visit-visit*repeat-ae*half:.3f}')
print(f'Table 5c S2 literal formula savings EUR {visit-severe*D("2.5")*half-ae*half:.3f}; without additional half factor EUR {visit-severe*D("2.5")-ae*half:.3f}')
print(f'No-underestimation selected cell using displayed panel pattern: cost difference EUR {-visit+severe+ae*half:.3f}')
