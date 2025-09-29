# test FLC.py
import re
import numpy as np
import FLC
import matplotlib.pyplot as plt

# CSV
with open("9_26_test.csv", "r") as f:
    lines = f.readlines()

def update_alpha_with_delta(current_alpha: float, deltaalpha: float) -> float:
    """
    New alpha is calculated by the summation of curren alpha and deltaalpha.
    Alpha value is between [0, 1].
    """
    new_alpha = current_alpha + deltaalpha
    return np.clip(new_alpha, 0.0, 1.0)

alpha = 1.0  # in the begnning control is fully under human-alpha is 1.
print("Test Results (Centroid Defuzzification):")
print("----------------------------------------")

alphas = []
deltas = []

for idx, line in enumerate(lines, start=1):
    match = re.search(r"HR:\s*(\d+)\s*bpm\s*\|\s*HRV RMSSD:\s*([\d.]+)", line)
    if not match:
        continue  
    
    hr = float(match.group(1))
    hrv = float(match.group(2))

    # calculate delta alpha 
    delta_alpha = FLC.evaluate_deltaalpha_centroid(hr, hrv)
    alpha = update_alpha_with_delta(alpha, delta_alpha)

    print(f"Line {idx:02d}: HR={hr:.0f}, HRV={hrv:.1f} → Δα={delta_alpha:.3f}, New α={alpha:.3f}")

    # At every 10 line, reset alpha
    if idx % 10 == 0:
        alpha = 1.0
        print(f"   [RESET] Alpha is 1-human is not tired anymore (line {idx})")
    
    deltas.append(delta_alpha)
    alphas.append(alpha)

plt.figure(figsize=(10,4))
plt.plot(alphas, label="Alpha")
plt.title("Alpha Evolution over CSV Lines")
plt.xlabel("Line #")
plt.ylabel("Alpha")
plt.grid()
plt.legend()
plt.show()