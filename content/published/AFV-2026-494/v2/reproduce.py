for label, latest, current_ref, older_ref in (('Clearances', 59123, 47757, 61000), ('Payments', 19.31, 18.95, 19.47)):
    print(f'{label}: current reference change {latest / current_ref - 1:.2%}; earlier report reference change {latest / older_ref - 1:.2%}')
