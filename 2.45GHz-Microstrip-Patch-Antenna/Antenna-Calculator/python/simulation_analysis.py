from pathlib import Path

import numpy as np
import skrf as rf

from utils import reflected_power_percentage


def main():
    project_root = Path(__file__).resolve().parents[2]

    file_path = (
        project_root
        / "Simulations/ADS/Results/Run-01/baseline_run01.s1p"
    )

    network = rf.Network(str(file_path)) # Load the Touchstone file

    frequencies = network.f # Simulated frequencies in Hz
    s11_db = network.s_db[:, 0, 0] # Extract S11 in decibels at every frequency

    min_index = np.argmin(s11_db) # Find the index of the minimum sampled S11

    print(f"Number of frequency points: {len(frequencies)}")
    print(f"Reference impedance: {network.z0[0, 0].real:.2f} Ω")
    print(f"Minimum S11 frequency: {frequencies[min_index] / 1e9:.4f} GHz")
    print(f"S11: {s11_db[min_index]:.3f} dB")
    print(f"Reflected power: {reflected_power_percentage(s11_db[min_index]):.2f}%")


if __name__ == "__main__":
    main()