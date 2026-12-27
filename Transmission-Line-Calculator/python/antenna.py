import utils


def main():
    # Design specifications
    f0 = 2.45e9  # Center frequency (Hz)
    er = 4.4     # Relative permittivity of substrate
    h = 1.6e-3  # Substrate thickness (m)
    z0 = 50     # Characteristic impedance

    # Calculations
    w = utils.initial_patch_width(f0, er)
    lambda_0 = utils.free_space_wavelength(f0)
    epsilon_eff = utils.epsilon_effective(w, er, h)
    l, l_eff, delta_l = utils.physical_patch_length(f0, w, h, epsilon_eff)
    w_feed = utils.microstrip_feed_width(z0, er, h)
    r_edge = utils.patch_edge_resistance(f0, w, l)
    y0 = utils.inset_feed_depth(l, r_edge, z0)

    # Results
    print(f"Initial patch width: {w * 1000:.2f} mm")
    print(f"Free-space wavelength: {lambda_0 * 1000:.2f} mm")
    print(f"Effective relative permittivity: {epsilon_eff:.2f}")
    print(f"Effective patch length: {l_eff * 1000:.2f} mm")
    print(f"Length extension per edge: {delta_l * 1000:.2f} mm")
    print(f"Physical patch length: {l * 1000:.2f} mm")
    print(f"Feed line width: {w_feed * 1000:.2f} mm")
    print(f"Edge input resistance: {r_edge:.2f} Ω")
    print(f"Inset feed depth: {y0 * 1000:.2f} mm")

if __name__ == "__main__":
    main()