for country,initial,reported in [("Mexico",910,27288),("Nicaragua",500,15000)]:
    applied=initial*1.5*2
    print(f"{country}: printed factors give {applied:,.0f} vs adjusted row {reported:,}; ratio {reported/applied:.4f}")
