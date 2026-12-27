cost, revenue, passengers, printed = 7700000,176000,25000,275
loss=cost-revenue
print(f"Displayed net cost EUR {loss:,}; per passenger EUR {loss/passengers:,.2f}")
print(f"At the reported rate, required passengers {loss/printed:,.0f}, or net cost EUR {passengers*printed:,} at displayed count")
