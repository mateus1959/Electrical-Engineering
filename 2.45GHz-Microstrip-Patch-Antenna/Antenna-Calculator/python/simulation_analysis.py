from pathlib import Path
from utils import (
    reflected_power_percentage,
    vswr,
    calculate_bandwidth,
    input_impedance
)
import numpy as np
import skrf as rf # This line imports the scikit-rf library and assigns it the alias rf
import argparse

def main():
    target_frequency = 2.450e+09 # (Hz)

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
    target_freq = 2.45e9  # Target operating frequency (Hz)
    target_index = np.argmin(np.abs(frequencies - target_freq)) # Index of target frequency
    s11_target = network.s[target_index, 0, 0]
    z0 = float(network.z0[target_index, 0].real)
    z_in = input_impedance(s11_target, z0)
    r_in = z_in.real
    x_in = z_in.imag

    results: list[str] = []
    results.append(f"Number of frequency points: {len(frequencies)}")
    results.append(f"Reference impedance: {network.z0[0, 0].real:.2f} Ω")
    results.append(f"Frequency of Minimum S11: {frequencies[min_index] / 1e9:.4f} GHz")
    results.append(f"Minimum S11: {s11_db[min_index]:.3f} dB")

    # Report antenna performance metrics at the target operating frequency
    # only if it was sampled within a tolerance of 1 Hz.
    # Otherwise, notify the user to avoid reporting results at an incorrect frequency.
    if np.isclose(frequencies[target_index], target_freq, rtol=0, atol=1):        
        results.append(f"S11 at {target_freq / 1e9:.3f} GHz: {s11_db[target_index]:.3f} dB")
        results.append(f"Reflected power at {target_freq / 1e9:.3f} GHz: {reflected_power_percentage(s11_db[target_index]):.2f}%")    
        results.append(f"VSWR at {target_freq / 1e9:.3f}: {vswr(s11_db[target_index]):.2f}")
        results.append(f"Input resistance at {target_freq / 1e9:.3f} GHz: {r_in:.2f} Ω")
        results.append(f"Input reactance at {target_freq / 1e9:.3f} GHz: {x_in:.2f} Ω")
    else:
        results.append(f"Target frequency of {target_freq / 1e9:.3f} GHz was not sampled.")
    
    # Calculate and display bandwidth if the -10 dB 
    # threshold crossings can be determined.
    try:
        f_lower, f_upper, bandwidth = calculate_bandwidth(
            frequencies, s11_db
        )
    except ValueError as error:
        results.append(f"-10 dB bandwidth: N/A ({error})")
    else:
        results.append(f"-10 dB bandwidth: {bandwidth / 1e6:.3f} MHz")
    
    # Combine the analysis results into a single formatted string.
    report = "\n".join(results)

    # Display the results in the terminal.
    print(report)

    # Generate the output path from the Touchstone file path.
    output_path = file_path.with_name(
        f"{file_path.stem}_analysis.txt"
    )

    # Export the analysis results to a text file.
    output_path.write_text(report + "\n", encoding="utf-8")

    print(f"\nAnalysis exported to: {output_path}")

if __name__ == "__main__":
    main()