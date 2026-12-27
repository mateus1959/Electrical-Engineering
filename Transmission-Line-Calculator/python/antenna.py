import utils


def main():
    # Design specifications
    f0 = 2.45e9  # Center frequency (Hz)
    er = 4.4     # Relative permittivity of substrate

    # Calculations
    w = utils.initial_patch_width(f0, er)
    lambda_0 = utils.free_space_wavelength(f0)

    # Results
    print(f"Initial patch width: {w * 1000:.2f} mm")
    print(f"Free-space wavelength: {lambda_0 * 1000:.2f} mm")


if __name__ == "__main__":
    main()