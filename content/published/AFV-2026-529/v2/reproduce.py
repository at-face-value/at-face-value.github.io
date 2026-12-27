for label, direct, indirect, retained in ((2025,96.0,164.2,67.9),(2024,36.9,63.2,25.8)):
    print(f'{label}: spending multiplier {indirect/direct:.4f}, capture {retained/indirect:.4f}, displayed-direction reciprocals {direct/indirect:.1f} and {indirect/retained:.1f}')
    print(f'Direct plus retained spending EUR {direct+retained:.1f}m')
