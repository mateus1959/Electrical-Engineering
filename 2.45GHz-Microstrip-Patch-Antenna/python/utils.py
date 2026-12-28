import math
import scipy.integrate
import scipy.special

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

def patch_edge_resistance(f0: float, w: float, l: float) -> float:
    """Calculate the resonant input resistance at the
    radiating edge of the patch in ohms."""

    lambda_0 = free_space_wavelength(f0)
    k0 = 2 * math.pi / lambda_0  # Free-space wavenumber (rad/m)

    def integrand(theta):
        """Represents the mathematical expression inside the integral 
        used to calculate radiation conductance (G1)"""
        cos_theta = math.cos(theta)
        a = k0 * w / 2

        # Handle the removable singularity at theta = pi/2
        if abs(cos_theta) < 1e-12:
            term = a
        else:
            term = math.sin(a * cos_theta) / cos_theta

        return term**2 * math.sin(theta)**3

    # Radiation conductance of an individual slot
    g1 = scipy.integrate.quad(integrand, 0, math.pi)[0] / (120 * math.pi**2)

    # Mutual radiation conductance between the two slots
    def mutual_integrand(theta):
        return integrand(theta) * scipy.special.j0(k0 * l * math.sin(theta))

    g12 = scipy.integrate.quad(mutual_integrand, 0, math.pi)[0] / (120 * math.pi**2)

    return 1 / (2 * (g1 + g12))

def inset_feed_depth(l: float, r_edge: float, z0: float) -> float:
    """Calculate the inset feed depth in meters required
    to match the antenna to the feed line impedance."""

    if not 0 < z0 <= r_edge:
        raise ValueError("Feed impedance must be positive and no greater than edge resistance.")

    return (l / math.pi) * math.acos(math.sqrt(z0 / r_edge))