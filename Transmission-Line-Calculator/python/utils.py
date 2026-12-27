import math

# Physical constants
MU_0 = 4 * math.pi * 1e-7  # Permeability of free space (H/m)
EPSILON_0 = 8.8541878e-12  # Permittivity of free space (F/m)
C = 299792458             # Speed of light in vacuum (m/s)

def free_space_wavelength(f0: float) -> float:
    """Calculate the free-space wavelength in meters."""
    return C / f0


def initial_patch_width(f0: float, er: float) -> float:
    """Calculate the initial patch width in meters."""
    lambda_0 = free_space_wavelength(f0)
    return (lambda_0 / 2) * math.sqrt(2 / (er + 1))

def epsilon_effective(w: float, er: float, h: float) -> float:
    """Calculate the effective relative permittivity, accounting
    for the electric field distribution between substrate and air."""

    return (er + 1) / 2 + (er - 1) / (2 * math.sqrt(1 + 12 * h / w))