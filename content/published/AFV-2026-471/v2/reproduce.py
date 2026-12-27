voluntary = 600
for policy, combined, payer, informal in (('Mandatory', 1700, 1300, 400), ('Labels plus voluntary', 1200, 880, 280), ('Potassium salt plus voluntary', 2200, 1700, 550)):
    print(f'{policy}: Int$ millions combined {combined}, payer {payer}, informal {informal}, payer difference vs voluntary {payer - voluntary}')
