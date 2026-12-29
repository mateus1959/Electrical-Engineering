import utils

def main():
    # Design specifications
    f0 = 2.45e9         # Center frequency (Hz)
    er = 4.4            # Relative permittivity of substrate
    h = 1.6e-3          # Substrate thickness (m)
    z0 = 50             # Characteristic impedance
    g = 0.0005          # Inset gap (m)
    l_external = 10e-3  # External feed line length (m)
    h_factor = 3        # Dimensionless scaling factor passed into ground_plane_margin

    # Calculations
    w = utils.initial_patch_width(f0, er)
    lambda_0 = utils.free_space_wavelength(f0)
    epsilon_eff = utils.epsilon_effective(w, er, h)
    l, l_eff, delta_l = utils.physical_patch_length(f0, w, h, epsilon_eff)
    w_feed = utils.microstrip_feed_width(z0, er, h)
    r_edge = utils.patch_edge_resistance(f0, w, l)
    y0 = utils.inset_feed_depth(l, r_edge, z0)
    w_notch = utils.total_notch_width(g, w_feed)
    l_feed = utils.total_feed_length(l_external, y0)
    margin, w_g, l_g = utils.ground_plane_dimensions(h, h_factor, w, l, l_external)
    

    # Results
    print(f"Free-space wavelength: {lambda_0 * 1000:.2f} mm")
    print(f"Initial patch width: {w * 1000:.2f} mm")
    print(f"Effective relative permittivity: {epsilon_eff:.2f}")
    print(f"Effective patch length: {l_eff * 1000:.2f} mm")
    print(f"Length extension per edge: {delta_l * 1000:.2f} mm")
    print(f"Physical patch length: {l * 1000:.2f} mm")
    print(f"Feed line width: {w_feed * 1000:.2f} mm")
    print(f"Edge input resistance: {r_edge:.2f} Ω")
    print(f"Inset feed depth: {y0 * 1000:.2f} mm")
    print(f"Total notch width: {w_notch * 1000:.2f} mm")
    print(f"Total feed line length: {l_feed * 1000:.2f} mm")
    print(f"Ground plane margin: {margin * 1000:.2f} mm")
    print(f"Ground plane width: {w_g * 1000:.2f} mm")
    print(f"Ground plane length: {l_g * 1000:.2f} mm")


if __name__ == "__main__":
    main()