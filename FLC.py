import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 18,       # genel font boyutu
    "axes.titlesize": 20,  # başlık
    "axes.labelsize": 16,  # x,y axis label
    "xtick.labelsize": 16, # x tick
    "ytick.labelsize": 16, # y tick
    "legend.fontsize": 16  # legend
})


# HR  = ctrl.Antecedent(np.arange(0, 181, 1), 'heart rate') # 0-180 bpm
# HRV = ctrl.Antecedent(np.arange(20, 101, 1), 'heart rate variability') # 20-100 ms (RMSSD)
# dalpha = ctrl.Consequent(np.arange(-0.4, 0.41, 0.01), 'DeltaAlpha')


HR  = ctrl.Antecedent(np.arange(0, 121, 1), 'heart rate') # 0-120 bpm
HRV = ctrl.Antecedent(np.arange(0, 101, 1), 'heart rate variability') # 0-100 ms (RMSSD)
dalpha = ctrl.Consequent(np.arange(-0.15, 0.151, 0.001), 'DeltaAlpha')


# alpha is between [0,1].
# change of alpha is between [-0.15, 0.15]. 
# i can increase or decrease alpha according to fatigue level.
# if HR is high & HRV is low, then there is fatigue.
# alpha is in front of the human control command.


# MFs (trapezoid)
# HR_MF = {
#     "NB": [0,   0,   35,  45],
#     "NM": [35,  45,  65,  75],
#     "Z" : [65,  75, 95, 105],
#     "PM": [95, 105, 125, 135],
#     "PB": [125, 135, 180, 180],
# }
# HRV_MF = {
#     "NB": [20,  20,  35,  40],
#     "NM": [35,  40,  50,  55],
#     "Z" : [50,  55,  65,  70],
#     "PM": [65,  70,  80,  85],
#     "PB": [80,  85, 100, 100],
# }
# DA_MF = {
#     "NB": [-0.4, -0.4, -0.25, -0.2],
#     "NM": [-0.25, -0.2, -0.1,  -0.05],
#     "Z" : [-0.1,  -0.05,  0.05,   0.1],
#     "PM": [ 0.05,   0.1,  0.2,  0.25],
#     "PB": [ 0.2,  0.25,  0.4,   0.41],
# }


HR_MF = {
    "NB": [0,   0,   35,  40],
    "NM": [35,  40,  50,  55],
    "Z" : [50,  55, 65, 70],
    "PM": [65, 70, 80, 85],
    "PB": [80, 85, 120, 120],
}
HRV_MF = {
    "NB": [0,  0,  15,  20],
    "NM": [15,  20,  30,  35],
    "Z" : [30,  35,  55,  60],
    "PM": [55,  60,  70,  75],
    "PB": [70,  75, 100, 100],
}
DA_MF = {
    "NB": [-0.15, -0.15, -0.1, -0.08],
    "NM": [-0.1, -0.08, -0.04,  -0.02],
    "Z" : [-0.04,  -0.02,  0.02,   0.04],
    "PM": [ 0.02,  0.04,  0.08,  0.1],
    "PB": [ 0.08,  0.1,  0.15,   0.151],
}


HR['NB'] = fuzz.trapmf(HR.universe,  HR_MF['NB'])
HR['NM'] = fuzz.trapmf(HR.universe,  HR_MF['NM'])
HR['Z']  = fuzz.trapmf(HR.universe,  HR_MF['Z'])
HR['PM'] = fuzz.trapmf(HR.universe,  HR_MF['PM'])
HR['PB'] = fuzz.trapmf(HR.universe,  HR_MF['PB'])

HRV['NB'] = fuzz.trapmf(HRV.universe, HRV_MF['NB'])
HRV['NM'] = fuzz.trapmf(HRV.universe, HRV_MF['NM'])
HRV['Z']  = fuzz.trapmf(HRV.universe, HRV_MF['Z'])
HRV['PM'] = fuzz.trapmf(HRV.universe, HRV_MF['PM'])
HRV['PB'] = fuzz.trapmf(HRV.universe, HRV_MF['PB'])

dalpha['NB'] = fuzz.trapmf(dalpha.universe, DA_MF['NB'])
dalpha['NM'] = fuzz.trapmf(dalpha.universe, DA_MF['NM'])
dalpha['Z']  = fuzz.trapmf(dalpha.universe, DA_MF['Z'])
dalpha['PM'] = fuzz.trapmf(dalpha.universe, DA_MF['PM'])
dalpha['PB'] = fuzz.trapmf(dalpha.universe, DA_MF['PB'])

# Defuzzification method
dalpha.defuzzify_method = 'centroid'  

# Rule inference system
rules = [
    # high fatigue → dalpha is NB
    ctrl.Rule(HR['Z']  & HRV['NB'], dalpha['NB']),
    ctrl.Rule(HR['PB'] & HRV['NB'], dalpha['NB']),
    ctrl.Rule(HR['PM'] & HRV['NB'], dalpha['NB']),
    ctrl.Rule(HR['PB'] & HRV['Z'],  dalpha['NB']),

    # medium fatigue → dalpha is NM
    ctrl.Rule(HR['PM'] & HRV['Z'],  dalpha['NM']),
    ctrl.Rule(HR['Z']  & HRV['NM'], dalpha['NM']),
    ctrl.Rule(HR['PM'] & HRV['NM'], dalpha['NM']),
    ctrl.Rule(HR['PB'] & HRV['NM'], dalpha['NB']),

    # neutral  → dalpha is Z 
    ctrl.Rule(HR['Z']  & HRV['Z'],  dalpha['Z']),
    ctrl.Rule(HR['PM'] & HRV['PM'], dalpha['Z']),
    ctrl.Rule(HR['PM'] & HRV['PB'], dalpha['Z']),
    ctrl.Rule(HR['PB'] & HRV['PM'], dalpha['Z']),
    ctrl.Rule(HR['PB'] & HRV['PB'], dalpha['Z']),
    ctrl.Rule(HR['NM'] & HRV['Z'],  dalpha['Z']),
    ctrl.Rule(HR['NB'] & HRV['Z'],  dalpha['Z']),
    ctrl.Rule(HR['NM'] & HRV['NM'], dalpha['Z']),
    ctrl.Rule(HR['NM'] & HRV['NB'], dalpha['Z']),
    ctrl.Rule(HR['NB'] & HRV['NM'], dalpha['Z']),
    ctrl.Rule(HR['NB'] & HRV['NB'], dalpha['Z']),

    # calm → dalpha is PM/PB
    ctrl.Rule(HR['NB'] & HRV['PM'], dalpha['PM']),
    ctrl.Rule(HR['NM'] & HRV['PM'], dalpha['PM']),
    ctrl.Rule(HR['NB'] & HRV['PB'], dalpha['PB']),
    ctrl.Rule(HR['NM'] & HRV['PB'], dalpha['PB']),
    ctrl.Rule(HR['Z'] & HRV['PM'],  dalpha['PM']),
    ctrl.Rule(HR['Z'] & HRV['PB'],  dalpha['PB']),
]

system = ctrl.ControlSystem(rules)
_sim = ctrl.ControlSystemSimulation(system)

def evaluate_deltaalpha_centroid(hr_val: float, hrv_val: float) -> float:
    """HR (bpm), HRV (ms) → Δalpha (-0.4..0.4) [centroid defuzz]."""
    _sim.input[HR.label]  = hr_val               # 'heart rate'
    _sim.input[HRV.label] = hrv_val              # 'heart rate variability'
    _sim.compute()
    return float(_sim.output[dalpha.label])      # 'DeltaAlpha'


def trapmf(x, abcd):
    a, b, c, d = abcd
    x = np.asarray(x, dtype=float)
    y = np.zeros_like(x, dtype=float)
    # increasing edge
    if b > a:
        rising = (x > a) & (x < b)
        y = np.where(rising, (x - a) / (b - a), y)
    # plato
    plateau = (x >= b) & (x <= c)
    y = np.where(plateau, 1.0, y)
    # decreasing edge
    if d > c:
        falling = (x > c) & (x < d)
        y = np.where(falling, (d - x) / (d - c), y)
    return np.clip(y, 0.0, 1.0)

def plot_mfs(universe, mf_dict, title, xlabel):
    plt.figure(figsize=(8, 4))
    for label, abcd in mf_dict.items():
        y = trapmf(universe, abcd)
        plt.plot(universe, y, label=label)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Membership degree")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_mfs(HR.universe,  HR_MF,  "HR Membership Functions (0–120 bpm)", "HR [bpm]")
    plot_mfs(HRV.universe, HRV_MF, "HRV Membership Functions (0–100 ms)", "HRV [ms]")
    plot_mfs(dalpha.universe,  DA_MF,  "DeltaAlpha Membership Functions (-0.15 to 0.15)", "Δalpha")


