"""Pierce County grant Tables 2, 4, 8, 10 and 12 LED reporting."""
led_economic = 2_678_934
low, high = 1_486_022, 3_063_434
reefer = 1_486_022
print(f"LED posted alternatives: USD {low:,} and {high:,}; difference USD {high-low:,}")
print(f"Reefer total equals Table 4 LED environmental line: {reefer==low}")
print(f"Combined environmental total: USD {reefer+high:,}; headline USD 4.55m")
print(f"Table 8 individual pollutant dollar amounts sum to USD {1_827_631+140_708+1_095_094:,}")
for amount in (low, high):
    led_net = led_economic + amount - 1_190_000
    print(f"LED environmental USD {amount:,}: gross LED benefits USD {led_economic+amount:,}; net of printed O&M USD {led_net:,}; component BCR {led_net/3_040_000:.6f}")
print(f"Whole-project BCR conditional on lower LED value: {(38_620_000-high+low)/21_250_000:.6f}")
print(f"Upper discount convention scale, charging all flows at year 24: {(1.031/1.02)**24:.6f} versus required {high/low:.6f}")
