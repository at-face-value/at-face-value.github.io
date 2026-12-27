prison_cost,prison_rate = 41.20,13.4
for label,cost,rate in (('Rehabilitation centres',40.83,3.2),('End-stage renal failure',41.01,4.3)):
    print(f'Prison compared with {label}: MYR {(prison_cost-cost)/((prison_rate-rate)/1000):.2f} per extra detected case')
