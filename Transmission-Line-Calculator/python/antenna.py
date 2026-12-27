import math

u0 = 4 * math.pi * 1e-7  # Permeability of free space (H/m)
e0 = 8.8541878e-12       # Permittivity of free space (F/m)
c = 299792458            # Speed of light (m/s)
f0 = 2.45 * 10**9        # Center frequency (Hz)
er = 4.4                 # Relative permittivity of substrate

def intial_patch_width():
    w = c / (2 * f0) * math.sqrt(2 / (er + 1))
    return w

