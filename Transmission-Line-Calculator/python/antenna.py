import utils


def main():
    # Design specifications
    f0 = 2.45e9  # Center frequency (Hz)
    er = 4.4     # Relative permittivity of substrate
    h = 1.6e-3  # Substrate thickness (m)

    # Calculations
    w = utils.initial_patch_width(f0, er)
    lambda_0 = utils.free_space_wavelength(f0)
    epsilon_eff = utils.epsilon_effective(w, er, h)

    # Results
    print(f"Initial patch width: {w * 1000:.2f} mm")
    print(f"Free-space wavelength: {lambda_0 * 1000:.2f} mm")
    print(f"Effective relative permittivity: {epsilon_eff:.2f}")


if __name__ == "__main__":
    main()