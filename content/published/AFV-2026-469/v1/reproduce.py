for years, earnings, transfers, taxes in ((10, 8970, 758, 664), (15, 14761, 1248, 960)):
    private = earnings - transfers - taxes / 3
    government = 4140 - transfers - taxes
    share = (government + transfers + taxes / 3) / earnings
    print(f'{years} years, private BRL {private:.2f}, government BRL {government:.0f}, ratio {private / government:.2f}, switching income share {share:.2%}')
for end in (15, 20):
    print(f'Years 11 to {end}, 5% factor: {sum(1.05 ** -year for year in range(11, end + 1)):.5f}')
