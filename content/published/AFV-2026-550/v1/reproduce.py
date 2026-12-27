hurdle = 6.0
for endpoint in (4.8,5.8):
    print(f'Stress-test EIRR {endpoint:.1f}%: below the stated hurdle by {hurdle-endpoint:.1f} percentage points')
