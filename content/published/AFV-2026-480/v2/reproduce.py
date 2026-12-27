for name, increment, demonstration in (('Seed', 60, 1.6), ('Treatment', 75, 2)):
    print(f'{name}: increment {increment / demonstration:.1f}x, combined {(increment + demonstration) / demonstration:.1f}x')
