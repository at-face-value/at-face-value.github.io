bene,published=356080167,84904580
for label,total in (("Printed",published),("Table 5 rows",35158692+49140216+698269),("Table 2 rows",35158693+49140216+698269)):
    print(f"{label}: cost {total:,}; gap {total-published:,}; NPV {bene-total:,}; BCR {bene/total:.6f}")
    assert round(bene/total,2)==4.19
