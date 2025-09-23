# test FLC.py

import FLC
import numpy as np

# test inputs
test_inputs = [
    (70, 30),   # HR = 70 bpm (the intersection of ), HRV = 30 ms
    (90, 60),   # medium HR and HRV
    (25, 90),   # low HR, high HRV
    (150, 25),  # high HR, low HRV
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
alpha = update_alpha_with_delta(0.5, output)
print(f"New Alpha: {alpha:.3f}")