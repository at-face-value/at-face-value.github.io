for label, coefficient, days in (('Pooled Procurement Mechanism',-.28,113.8),('Central Medical Stores',-.35,-38.7)):
    print(f'{label}: delay {coefficient*100:+.0f} percentage points; lead time {days:+.1f} days')
