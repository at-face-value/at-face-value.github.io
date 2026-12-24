from datetime import date
period = (date(2024,8,31)-date(2024,4,1)).days+1
previous = (date(2024,3,31)-date(2023,6,26)).days+1
def beds(days, duration):
    return days/(duration*.90)
assert (period,previous) == (153,280)
assert (round(beds(99,period),1),round(beds(99,previous),1),round(beds(1577,period),1)) == (.7,.4,11.5)
value = 1577*600
print(f"Cardiology five-month {beds(99,period):.6f}; earlier period {beds(99,previous):.6f}; five-month total {beds(1577,period):.6f}")
print(f"Modelled opportunity GBP {value:,}; direct spend GBP 193,620; gross ratio {value/193620:.6f}")
