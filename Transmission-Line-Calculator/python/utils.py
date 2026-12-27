import math

u0 = 4 * math.pi * 1e-7  # Permeability of free space (H/m)
e0 = 8.8541878e-12       # Permittivity of free space (F/m)
c = 299792458            # Speed of light (m/s)

def initial_patch_width(f0, er):
    return c / (2 * f0) * math.sqrt(2 / (er + 1))

def free_space_wavelength(f0):
    return c / f0