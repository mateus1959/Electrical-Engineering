"""
Compare the frequency-dependent S11 responses of two one-port RF simulations.

This program accepts two Touchstone (.s1p) files as command-line
arguments and loads their S-parameter data using the scikit-rf library.

Before performing the comparison, the program verifies that both
simulations contain identical frequency points to ensure that their
S11 values are compared at the same frequencies.

Two comparison metrics are calculated:

1. Complex S11 difference:
   The magnitude of the difference between the complex S11 values
   at each frequency. This metric accounts for differences in both
   magnitude and phase and is dimensionless.

2. S11 magnitude difference in decibels:
   The absolute difference between the S11 magnitudes expressed
   in decibels at each frequency. This metric does not account
   for phase differences.

The maximum value of each difference is displayed in the terminal,
providing a quantitative measure of the greatest discrepancy
between the two simulated frequency responses.

This program is intended to support antenna geometry optimization,
simulation reproducibility, and the detection of unintended or
ineffective geometry modifications.

Requirements:
    - NumPy
    - scikit-rf
    - Two valid one-port Touchstone files with identical frequency
      points and equivalent reference impedances.

Usage:
    python compare_simulations.py <file1.s1p> <file2.s1p>

Raises:
    ValueError:
        If the simulation frequency points do not match.

The program terminates with an error message if either input
file cannot be found.
"""
import argparse
from pathlib import Path
import numpy as np
import skrf as rf

parser = argparse.ArgumentParser(
    description="Compare two antenna simulation results."
)

parser.add_argument("file1", type=Path)
parser.add_argument("file2", type=Path)

args = parser.parse_args()

try:
    run1 = rf.Network(str(args.file1))
    run2 = rf.Network(str(args.file2))
except FileNotFoundError as error:
    parser.error(str(error))

if not np.allclose(run1.z0, run2.z0):
    raise ValueError("Reference impedances do not match.")

# Verify that both simulations use identical frequency points.
if not np.array_equal(run1.f, run2.f):
    raise ValueError("Frequency points do not match.")

# Calculate the magnitude of the complex S11 difference.
difference = np.abs(run2.s[:, 0, 0] - run1.s[:, 0, 0])

# Calculate the difference between S11 magnitudes in dB.
difference_db = np.abs(run2.s_db[:, 0, 0] - run1.s_db[:, 0, 0])

print(f"Maximum complex difference: {np.max(difference):.6e}")
print(f"Maximum dB difference: {np.max(difference_db):.6f} dB")