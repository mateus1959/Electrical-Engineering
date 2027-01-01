import math
import scipy.integrate
import scipy.special
import numpy as np

# Physical constants
MU_0 = 4 * math.pi * 1e-7  # Permeability of free space (H/m)
EPSILON_0 = 8.8541878e-12  # Permittivity of free space (F/m)
C = 299792458             # Speed of light in vacuum (m/s)

def free_space_wavelength(f0: float) -> float:
    """Calculate the free-space wavelength in meters.

    Args:
        f0 (float): Target operating frequency of the antenna, in hertz (Hz).

    Returns:
        float: Free-space wavelength in meters (m).
    """
    return C / f0

def initial_patch_width(f0: float, er: float) -> float:
    """Calculate the initial patch width in meters.

    Args:
        f0 (float): Target operating frequency of the antenna, in hertz (Hz).
        er (float): Relative permittivity (dielectric constant) of the
            substrate material, i.e., its permittivity divided by that of
            free space. Dimensionless.

    Returns:
        float: Initial width of the radiating patch, in meters (m).
    """
    lambda_0 = free_space_wavelength(f0)
    return (lambda_0 / 2) * math.sqrt(2 / (er + 1))

def epsilon_effective(w: float, er: float, h: float) -> float:
    """Calculate the effective relative permittivity, accounting
    for the electric field distribution between substrate and air.

    Args:
        w (float): Physical width of the microstrip conductor (the
            radiating patch when used for the patch calculation), in
            meters (m).
        er (float): Relative permittivity (dielectric constant) of the
            substrate material, i.e., its permittivity divided by that of
            free space. Dimensionless.
        h (float): Dielectric substrate thickness measured between the
            microstrip conductor and the ground plane, in meters (m).

    Returns:
        float: Effective relative permittivity of the microstrip
            structure. Dimensionless.
    """

    return (er + 1) / 2 + (er - 1) / (2 * math.sqrt(1 + 12 * h / w))

def physical_patch_length(f0: float, w: float, h: float,
                          epsilon_eff: float) -> float:
    """Calculate the physical patch length in meters, accounting
    for the fringing fields at the radiating edges.

    Args:
        f0 (float): Target operating frequency of the antenna, in hertz (Hz).
        w (float): Physical width of the radiating patch, measured parallel
            to its radiating edges, in meters (m).
        h (float): Dielectric substrate thickness between the radiating
            patch and ground plane, in meters (m).
        epsilon_eff (float): Effective relative permittivity of the patch
            structure, accounting for fields in both the dielectric and
            air. Dimensionless.

    Returns:
        tuple: Physical patch length, effective resonant patch length, and
            length extension due to fringing fields at one radiating edge,
            respectively, all in meters (m).
    """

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
    for a given characteristic impedance, when w/h < 2.

    Args:
        z0 (float): Desired characteristic impedance of the microstrip
            feed line, in ohms (Ω).
        er (float): Relative permittivity (dielectric constant) of the
            substrate material. Dimensionless.
        h (float): Dielectric substrate thickness between the feed line
            and ground plane, in meters (m).

    Returns:
        float: Estimated physical width of the feed line, in meters (m).

    Note:
        This expression is intended for the narrow-line regime, where
        the calculated feed width divided by h is less than 2.
    """

    a = (
        (z0 / 60) * math.sqrt((er + 1) / 2)
        + ((er - 1) / (er + 1)) * (0.23 + 0.11 / er)
    )

    return h * (8 * math.exp(a)) / (math.exp(2 * a) - 2)

def patch_edge_resistance(f0: float, w: float, l: float) -> tuple[float, float, float]:
    """Calculate the resonant input resistance at the
    radiating edge of the patch in ohms.

    Args:
        f0 (float): Frequency at which the patch is assumed to resonate,
            in hertz (Hz). Used to calculate the free-space wavenumber.
        w (float): Physical width of the rectangular radiating patch,
            equal to the length of each radiating slot in the model, in
            meters (m).
        l (float): Physical length of the patch, corresponding to the
            separation between its two radiating slots, in meters (m).

    Returns:
        tuple: Estimated resonant edge input resistance (Ω),
            individual-slot radiation conductance (S), and
            mutual radiation conductance (S), respectively.
    """

    lambda_0 = free_space_wavelength(f0)
    k0 = 2 * math.pi / lambda_0  # Free-space wavenumber (rad/m)

    def integrand(theta):
        """Evaluate the integrand for individual-slot radiation conductance (G1).

        Args:
            theta (float): Angular integration variable in the radiation
                conductance expression, in radians (rad), ranging from 0
                to pi.

        Returns:
            float: Value of the dimensionless integrand at theta.
        """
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
        """Evaluate the integrand for mutual radiation conductance (G12).

        Args:
            theta (float): Angular integration variable in the mutual
                conductance expression, in radians (rad), ranging from 0
                to pi.

        Returns:
            float: Value of the dimensionless integrand including the
                zeroth-order Bessel function of the first kind.
        """
        return integrand(theta) * scipy.special.j0(k0 * l * math.sin(theta))

    g12 = scipy.integrate.quad(mutual_integrand, 0, math.pi)[0] / (120 * math.pi**2)
    
    r_edge = 1 / (2 * (g1 + g12))

    return r_edge, g1, g12

def inset_feed_depth(l: float, r_edge: float, z0: float) -> float:
    """Calculate the inset feed depth in meters required
    to match the antenna to the feed line impedance.

    Args:
        l (float): Physical length of the radiating patch, measured
            perpendicular to the radiating edges, in meters (m).
        r_edge (float): Estimated resonant input resistance at the
            radiating edge of the patch, in ohms (Ω).
        z0 (float): Desired characteristic impedance of the feed line,
            in ohms (Ω). Must be positive and no greater than r_edge.

    Returns:
        float: Estimated distance from the radiating edge into the patch
            to the feed point, in meters (m).

    Raises:
        ValueError: If z0 is not positive or is greater than r_edge.
    """

    if not 0 < z0 <= r_edge:
        raise ValueError("Feed impedance must be positive and no greater than edge resistance.")

    return (l / math.pi) * math.acos(math.sqrt(z0 / r_edge))

def total_notch_width(g: float, w_feed: float) -> float:
    """Calculate the total width of the inset notch in the microstrip patch.

    Args:
        g (float): Inset gap separating each side of the feed line
            from the surrounding patch (m).
        w_feed (float): Microstrip feed line width (m).

    Returns:
        float: Total inset notch width (m).

    Raises:
        ValueError: If either input is nonpositive.
    """
    if g <= 0 or w_feed <= 0:
        raise ValueError("Inset gap and feed line width must be positive.")

    return w_feed + 2 * g

def total_feed_length(l_external: float, y0: float) -> float:
    """Calculate the total length of the microstrip feed line.

    Args:
        l_external (float): Feed line length extending from the
            radiating edge of the patch to the PCB edge (m).
        y0 (float): Inset feed depth (m).

    Returns:
        float: Total microstrip feed line length (m).

    Raises:
        ValueError: If either input is negative.
    """
    if l_external < 0 or y0 < 0:
        raise ValueError("Feed line dimensions must be nonnegative.")

    return l_external + y0

def ground_plane_dimensions(h: float, factor: float, w: float,
                            l: float, l_external: float
                            ) -> tuple[float, float, float]:
    """Calculate the initial ground plane dimensions in meters.

    Args:
        h (float): Dielectric substrate thickness between the
            radiating patch and the ground plane (m).
        factor (float): Dimensionless scaling factor applied
            to the substrate thickness.
        w (float): Physical width of the radiating patch (m).
        l (float): Physical length of the radiating patch (m).
        l_external (float): Feed line length extending from the
            radiating edge of the patch to the PCB edge (m).

    Returns:
        tuple: Ground plane margin, width, and length,
            respectively, all in meters (m).

    Raises:
        ValueError: If the substrate thickness, scaling factor,
            or patch dimensions are nonpositive, or if the
            external feed line length is negative.

    Note:
        The margin is applied to the three non-feed edges
        of the radiating patch.
    """

    if h <= 0 or factor <= 0:
        raise ValueError("Substrate thickness and scaling factor must be positive.")

    if w <= 0 or l <= 0:
        raise ValueError("Patch dimensions must be positive.")

    if l_external < 0:
        raise ValueError("External feed line length must be nonnegative.")

    margin = factor * h
    w_g = w + 2 * margin
    l_g = l + l_external + margin

    return margin, w_g, l_g

def patch_polygon_coordinates(
    w: float,
    l: float,
    w_feed: float,
    w_notch: float,
    y0: float,
    l_external: float
    ) -> list[tuple[float, float]]:
    """Calculate the polygon vertices of an inset-fed microstrip
    patch antenna, including its feed line.

    Args:
        w (float): Physical patch width (m).
        l (float): Physical patch length (m).
        w_feed (float): Microstrip feed line width (m).
        w_notch (float): Total inset notch width (m).
        y0 (float): Inset feed depth (m).
        l_external (float): External feed line length (m).

    Returns:
        list[tuple[float, float]]: Ordered polygon vertices
            expressed as (x, y) coordinate pairs in meters (m).

    Raises:
        ValueError: If the supplied geometry is invalid.

    Note:
        The origin is located at the midpoint of the fed
        radiating edge, with the patch extending along +y.
    """

    if not 0 < w_feed < w_notch < w:
        raise ValueError("Invalid patch or feed widths.")

    if not 0 < y0 < l or l_external <= 0:
        raise ValueError("Invalid feed or patch lengths.")

    half_w = w / 2              # Half the physical path width
    half_feed = w_feed / 2      # Half the feed line width
    half_notch = w_notch / 2    # Half the inset notch width

    return [
        (-half_w,     0),
        (-half_notch, 0),
        (-half_notch, y0),
        (-half_feed,  y0),
        (-half_feed, -l_external),
        ( half_feed, -l_external),
        ( half_feed,  y0),
        ( half_notch, y0),
        ( half_notch, 0),
        ( half_w,     0),
        ( half_w,     l),
        (-half_w,     l),
    ]

def ground_polygon_coordinates(l_external: float, w_g: float, l_g: float) -> list[tuple[float, float]]:
    """Calculate the vertex coordinates of the microstrip patch antenna
    Note:
        The origin is located at the midpoint of the fed
        radiating edge, with the patch extending along +y.
    """

    half_w_g = w_g / 2       # Half of ground plane width
    top_y_g = -l_external + l_g  # Top y coordinate 

    return [
        (-half_w_g, -l_external),
        (half_w_g,  -l_external),
        (half_w_g,  top_y_g),
        (-half_w_g, top_y_g),
    ]

def reflected_power_percentage(s11_db):
    """
    Calculate the percentage of incident power reflected
    at the input port.

    Parameters:
        s11_db (float): S11 magnitude in decibels (dB).

    Returns:
        float: Percentage of incident power reflected.
    """

    return 100 * 10 ** (s11_db / 10)

def vswr(s11_db: float) -> float:
    """
    Calculate the voltage standing wave ratio (VSWR).

    Args:
        s11_db: S11 magnitude in decibels (dB).

    Returns:
        VSWR as a dimensionless ratio.

    Raises:
        ValueError: If s11_db is positive.
    """
    if s11_db > 0:
        raise ValueError("S11 must be non-positive for a passive antenna.")

    gamma_mag = 10 ** (s11_db / 20)

    if gamma_mag == 1:
        return float("inf")

    return (1 + gamma_mag) / (1 - gamma_mag)

def calculate_bandwidth(
    frequencies: np.ndarray,
    s11_db: np.ndarray,
    threshold_db: float = -10.0
) -> tuple[float, float, float]:
    """
    Calculate bandwidth around the minimum S11 using
    linear interpolation.

    Args:
        frequencies: Frequency samples in Hz.
        s11_db: S11 magnitude samples in dB.
        threshold_db: Bandwidth threshold in dB.

    Returns:
        Lower frequency, upper frequency, and bandwidth
        in Hz.

    Raises:
        ValueError: If the bandwidth cannot be determined.
    """
    if len(frequencies) != len(s11_db) or len(frequencies) < 3:
        raise ValueError("Invalid input arrays.")

    if not np.all(np.diff(frequencies) > 0):
        raise ValueError("Frequencies must be strictly increasing.")

    min_idx = np.argmin(s11_db)

    if s11_db[min_idx] >= threshold_db:
        raise ValueError("S11 does not fall below the threshold.")

    # Locate the lower crossing
    left = min_idx
    while left > 0 and s11_db[left] <= threshold_db:
        left -= 1

    # Locate the upper crossing
    right = min_idx
    while right < len(s11_db) - 1 and s11_db[right] <= threshold_db:
        right += 1

    if s11_db[left] <= threshold_db or s11_db[right] <= threshold_db:
        raise ValueError("Frequency sweep does not capture both crossings.")

    # Interpolate the crossing frequencies
    f_lower = np.interp(
        threshold_db,
        [s11_db[left + 1], s11_db[left]],
        [frequencies[left + 1], frequencies[left]]
    )

    f_upper = np.interp(
        threshold_db,
        [s11_db[right - 1], s11_db[right]],
        [frequencies[right - 1], frequencies[right]]
    )

    bandwidth = f_upper - f_lower

    return float(f_lower), float(f_upper), float(bandwidth)

def input_impedance(s11: complex, z0: float) -> complex:
    """Calculate the complex input impedance of a one-port network.

    Args:
        s11 (complex): Complex reflection coefficient.
        z0 (float): Real reference impedance in ohms (Ω).

    Returns:
        complex: Input impedance in ohms (Ω), expressed
            as R_in + jX_in.
    """
    if z0 <= 0:
        raise ValueError("Reference impedance must be positive.")

    if s11 == 1:
        raise ValueError("Input impedance is infinite for S11 = 1.")

    return z0 * (1 + s11) / (1 - s11)