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

def physical_patch_length(f0: float, w: float, h: float,
                          epsilon_eff: float) -> float:
    """Calculate the physical patch length in meters, accounting
    for the fringing fields at the radiating edges."""

    # Effective resonant patch length
    l_eff = free_space_wavelength(f0) / (2 * math.sqrt(epsilon_eff))

    # Length extension due to fringing fields at each edge
    delta_l = 0.412 * h * (
        (epsilon_eff + 0.3) * (w / h + 0.264)
        / ((epsilon_eff - 0.258) * (w / h + 0.8))
    )

    l = l_eff - 2 * delta_l

    return l, l_eff, delta_l

def microstrip_feed_width(z0: float, er: float, h: float) -> float:
    """Calculate the microstrip feed line width in meters
    for a given characteristic impedance, when w/h < 2."""

    a = (
        (z0 / 60) * math.sqrt((er + 1) / 2)
        + ((er - 1) / (er + 1)) * (0.23 + 0.11 / er)
    )

    return h * (8 * math.exp(a)) / (math.exp(2 * a) - 2)