import re
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 22,       # genel font boyutu
    "axes.titlesize": 22,  # başlık
    "axes.labelsize": 20,  # x,y axis label
    "xtick.labelsize": 20, # x tick
    "ytick.labelsize": 20, # y tick
    "legend.fontsize": 20  # legend
})

filename = "10_1_test.csv"

# Gruplar için listeler
hr_rest, hrv_rest = [], []
hr_wheel, hrv_wheel = [], []
hr_tapstrap, hrv_tapstrap = [], []
alpha_rest, dalpha_rest = [], []
alpha_wheel, dalpha_wheel = [], []
alpha_tapstrap, dalpha_tapstrap = [], []

with open(filename, "r") as f:
    for line in f:
        match_reading = re.search(r"Reading:\s*(\d+)", line)
        match_hr = re.search(r"HR:\s*(\d+)", line)
        match_hrv = re.search(r"HRV RMSSD:\s*([\d.]+)", line)
        match_alpha = re.search(r"Alpha:\s*([-+]?\d*\.?\d+)", line)
        match_dalpha = re.search(r"Delta Alpha:\s*([-+]?\d*\.?\d+)", line)

        if not (match_reading and match_hr and match_hrv and match_alpha and match_dalpha):
            continue

        reading = int(match_reading.group(1))
        hr_val = int(match_hr.group(1))
        hrv_val = float(match_hrv.group(1))
        alpha_val = float(match_alpha.group(1))
        dalpha_val = float(match_dalpha.group(1))

        if reading < 21:
            hr_rest.append(hr_val)
            hrv_rest.append(hrv_val)
            alpha_rest.append(alpha_val)
            dalpha_rest.append(dalpha_val)
        elif 21 <= reading <= 31:
            hr_wheel.append(hr_val)
            hrv_wheel.append(hrv_val)
            alpha_wheel.append(alpha_val)
            dalpha_wheel.append(dalpha_val)
        elif reading >= 44 and reading != 49:  # 49 tamamen yok
            hr_tapstrap.append(hr_val)
            hrv_tapstrap.append(hrv_val)
            alpha_tapstrap.append(alpha_val)
            dalpha_tapstrap.append(dalpha_val)

# Array'e çevir
hr_rest, hrv_rest = np.array(hr_rest), np.array(hrv_rest)
hr_wheel, hrv_wheel = np.array(hr_wheel), np.array(hrv_wheel)
hr_tapstrap, hrv_tapstrap = np.array(hr_tapstrap), np.array(hrv_tapstrap)
alpha_rest, dalpha_rest = np.array(alpha_rest), np.array(dalpha_rest)
alpha_wheel, dalpha_wheel = np.array(alpha_wheel), np.array(dalpha_wheel)
alpha_tapstrap, dalpha_tapstrap= np.array(alpha_tapstrap), np.array(dalpha_tapstrap)

print(np.mean(hr_rest))
print(np.mean(hrv_rest))

# Zaman eksenleri (1 saniye aralıkla)
time_rest = np.arange(len(hr_rest))
time_wheel = np.arange(len(hr_wheel))
time_tapstrap = np.arange(len(hr_tapstrap))

# # --- 4 Subplot ---
# plt.figure(figsize=(12,8))

# plt.subplot(2,2,1)
# plt.plot(time_rest, hr_rest, label="HR_rest")
# plt.plot(time_wheel, hr_wheel, label="HR_wheel")
# plt.plot(time_tapstarp, hr_tapstrap, label="HR_tapstarp")
# plt.xlabel("Time (s)"); plt.ylabel("HR (bpm)")
# plt.title("Heart Rate (HR)")
# plt.legend(); plt.grid(True)

# plt.subplot(2,2,2)
# plt.plot(time_rest, hrv_rest, label="HRV_rest")
# plt.plot(time_wheel, hrv_wheel, label="HRV_wheel")
# plt.plot(time_tapstarp, hrv_tapstrap, label="HRV_tapstrap")
# plt.xlabel("Time (s)"); plt.ylabel("HRV RMSSD (ms)")
# plt.title("HRV")
# plt.legend(); plt.grid(True)

# plt.subplot(2,2,3)
# plt.plot(time_rest, alpha_rest, label="Alpha_rest")
# plt.plot(time_wheel, alpha_wheel, label="Alpha_wheel")
# plt.plot(time_tapstarp, alpha_tapstrap, label="Alpha_tapstrap")
# plt.xlabel("Time (s)"); plt.ylabel("Alpha")
# plt.title("Alpha")
# plt.legend(); plt.grid(True)

# plt.subplot(2,2,4)
# plt.plot(time_rest, dalpha_rest, label="ΔAlpha_rest")
# plt.plot(time_wheel, dalpha_wheel, label="ΔAlpha_wheel")
# plt.plot(time_tapstarp, dalpha_tapstrap, label="ΔAlpha_tapstarp")
# plt.xlabel("Time (s)"); plt.ylabel("ΔAlpha")
# plt.title("Delta Alpha")
# plt.legend(); plt.grid(True)

# plt.tight_layout()
# plt.show()

plt.figure(figsize=(12,5))
plt.plot(time_rest[:400], hr_rest[:400], label="HR_rest", linewidth=2.5, linestyle="-")
plt.plot(time_wheel[:400], hr_wheel[:400], label="HR_wheel", linewidth=2.5, linestyle="--")
plt.plot(time_tapstrap[:400], hr_tapstrap[:400], label="HR_tapstrap", linewidth=2.5, linestyle=":")

plt.xlim(0,400)  # X eksenini 0–400 s arası kısıtla
plt.xlim(0,360)
plt.xlabel("Time (s)")
plt.ylabel("HR (bpm)")
plt.title("Heart Rate (HR)")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(12,5))
plt.plot(time_rest[:400], hrv_rest[:400], label="HRV_rest", linewidth=2.5, linestyle="-")
plt.plot(time_wheel[:400], hrv_wheel[:400], label="HRV_wheel", linewidth=2.5, linestyle="--")
plt.plot(time_tapstrap[:400], hrv_tapstrap[:400], label="HRV_tapstrap", linewidth=2.5, linestyle=":")

plt.xlim(0,400)  # X eksenini 0–400 s arası kısıtla
plt.xlim(0,360)
plt.xlabel("Time (s)")
plt.ylabel("HRV (RMSSD)")
plt.title("Heart Rate Variability (HRV)")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(12,5))
plt.xlim(0,360)
# Alpha_wheel
plt.plot(time_wheel, dalpha_wheel, label="Delta Alpha_wheel", linewidth=2.5, linestyle="--", marker="s", color="#FF7F0E")
# Alpha_tapstrap
plt.plot(time_tapstrap, dalpha_tapstrap, label="Delta Alpha_tapstrap", linewidth=2.5, linestyle=":", marker="^", color="green")
plt.xlabel("Time (s)")
plt.ylabel("Delta Alpha")
plt.title("Delta Alpha [-0.15 - +0.15]")
plt.legend()
plt.grid(True)
plt.show()
