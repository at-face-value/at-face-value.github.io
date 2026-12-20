"""Reconstruct the claims from independently transcribed primary-source values."""
from decimal import Decimal as D

def report(label, *values):
    print(label, *(str(v) for v in values), sep=' | ')

def d(s):
    return D(str(s))

report('Shanghai savings per blindness-free year forgone, and imputed divisor',d('8289840.65')/d('3121.32'),d('8289840.65')/d('2553.39'))
report('Shanghai savings per QALY forgone, and implied unrounded QALYs',d('8289840.65')/d('544.78'),d('8289840.65')/d('15216.96'))
report('Shanghai incremental NMB at published threshold',d('8289840.65')-d('544.78')*22600)
