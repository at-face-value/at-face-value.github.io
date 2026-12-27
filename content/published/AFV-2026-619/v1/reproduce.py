import math
cost, daily = 29117,36
operating_days=cost/daily
calendar_days=operating_days*7/6
print(f"Operating days {operating_days:.2f}; calendar days at six per week {calendar_days:.2f}; calendar years {calendar_days/365:.2f}")
print(f"Table log change as a percentage {math.expm1(.057):.2%}")
