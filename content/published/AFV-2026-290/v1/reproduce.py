for name, baseline, reference_icer, biosimilar_icer in [('phototherapy', 147343, 147057, 107616), ('systemic', 149721, 152474.11, 110572)]:
    print(name, (246232 - baseline) / reference_icer, (219710 - baseline) / biosimilar_icer)
print('Printed QALY interval', 3.925 - 3.305, 3.935 - 3.295)
