# test FLC.py

import FLC
import numpy as np

# test inputs
test_inputs = [
    (70, 30),   # HR = 70 bpm, HRV = 30 ms
    (60, 50),   # medium HR and HRV
    (25, 90),   # low HR, high HRV
    (95, 10),   # high HR, low HRV
]

def update_alpha_with_delta(current_alpha: float, deltaalpha: float) -> float:
    """
    New alpha is calculated by the summation of curren alpha and deltaalpha.
    Alpha value is between [0, 1].
    """
    new_alpha = current_alpha + deltaalpha
    return np.clip(new_alpha, 0.0, 1.0)

print("Test Results (Centroid Defuzzification):")
print("----------------------------------------")
for hr, hrv in test_inputs:
    output = FLC.evaluate_deltaalpha_centroid(hr, hrv)
    print(f"HR={hr}, HRV={hrv} → Δalpha = {output:.3f}")

# calculate the current alpha
# in the begnning control is fully under human-alpha is 1.
alpha = update_alpha_with_delta(1, output)
print(f"New Alpha: {alpha:.3f}")