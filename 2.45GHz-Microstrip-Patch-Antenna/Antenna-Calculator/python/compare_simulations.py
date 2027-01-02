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

# Verify that both simulations use identical frequency points.
if not np.array_equal(run1.f, run2.f):
    raise ValueError("Frequency points do not match.")

# Calculate the magnitude of the complex S11 difference.
difference = np.abs(run2.s[:, 0, 0] - run1.s[:, 0, 0])

# Calculate the difference between S11 magnitudes in dB.
difference_db = np.abs(run2.s_db[:, 0, 0] - run1.s_db[:, 0, 0])

print(f"Maximum complex difference: {np.max(difference):.6e}")
print(f"Maximum dB difference: {np.max(difference_db):.6f} dB")