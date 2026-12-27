import math
import utils

f0 = 2.45 * 10**9  # Center frequency (Hz)
er = 4.4           # Relative permittivity of substrate + air mixture 

w = utils.initial_patch_width(f0, er)
l = utils.free_space_wavelength(f0)

print(round(w * 1000, 2), "mm")
print(round(l * 1000, 2), "mm")