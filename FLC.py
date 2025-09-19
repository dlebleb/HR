import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

HR  = ctrl.Antecedent(np.arange(0, 181, 1), 'heart rate') # 0-180 bpm
HRV = ctrl.Antecedent(np.arange(20, 101, 1), 'heart rate variability') # 20-100 ms
dalpha = ctrl.Consequent(np.arange(-0.4, 0.41, 0.01), 'DeltaAlpha')

print("damla")
