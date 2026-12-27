event_count, cost, enrollees = 1035.96, 2716303, 11573
for panel, gross in (('A', 5592128), ('B', 5947485)):
    print(f'Panel {panel}, implied EUR per event: {gross / event_count:.2f}')
    print(f'Panel {panel}, gross EUR per euro: {gross / cost:.2f}; net EUR per enrollee: {(gross - cost) / enrollees:.2f}')
