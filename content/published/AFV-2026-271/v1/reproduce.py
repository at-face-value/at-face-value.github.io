kwh = 549082
intensity = 819
investment = 680015
final = kwh * intensity / 1_000_000
primary = 3 * final
print(final, primary, investment / final, investment / primary)
