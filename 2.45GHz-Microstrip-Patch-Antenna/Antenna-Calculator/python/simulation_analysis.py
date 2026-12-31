from pathlib import Path
from utils import reflected_power_percentage
import numpy as np
import skrf as rf # This line imports the scikit-rf library and assigns it the alias rf
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="Analyze antenna simulation results."
    )

    parser.add_argument(
        "file_path",
        type=Path,
        help="Path to the Touchstone file."
    )

    args = parser.parse_args()
    file_path = args.file_path

    try:
        network = rf.Network(str(file_path))
    except FileNotFoundError:
        parser.error(f"Touchstone file not found: {file_path}")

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