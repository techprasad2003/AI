# fuzzy_fan_control.py
# Corrected and annotated version of the code from the uploaded PDF.
# Source: Lab manual (Experiment 6). :contentReference[oaicite:1]{index=1}   pip install scikit-fuzzy
############ pip install scikit-fuzzy matplotlib numpy


import numpy as np
import matplotlib.pyplot as plt          # for plotting membership functions and results
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1) Define universe (ranges) for input and output
temperature = ctrl.Antecedent(np.arange(0, 51, 1), 'temperature')   # 0–50 °C
fan_speed   = ctrl.Consequent(np.arange(0, 101, 1), 'fan_speed')    # 0–100 %

# 2) Define membership functions (triangular) for temperature
temperature['cold'] = fuzz.trimf(temperature.universe, [0, 0, 20])
temperature['warm'] = fuzz.trimf(temperature.universe, [15, 25, 35])
temperature['hot']  = fuzz.trimf(temperature.universe, [30, 50, 50])

# 3) Define membership functions for fan speed
fan_speed['low']    = fuzz.trimf(fan_speed.universe, [0, 0, 50])
fan_speed['medium'] = fuzz.trimf(fan_speed.universe, [25, 50, 75])
fan_speed['high']   = fuzz.trimf(fan_speed.universe, [50, 100, 100])

# 4) (Optional) Plot the membership functions to verify shapes
def plot_mfs():
    fig, (ax0, ax1) = plt.subplots(nrows=2, figsize=(8, 7))
    ax0.set_title('Temperature membership functions')
    for label in temperature.terms:
        ax0.plot(temperature.universe, temperature[label].mf, label=label)
    ax0.legend()

    ax1.set_title('Fan speed membership functions')
    for label in fan_speed.terms:
        ax1.plot(fan_speed.universe, fan_speed[label].mf, label=label)
    ax1.legend()
    plt.tight_layout()
    plt.show()

# 5) Define fuzzy rules (Mamdani-style)
rule1 = ctrl.Rule(temperature['cold'], fan_speed['low'])
rule2 = ctrl.Rule(temperature['warm'], fan_speed['medium'])
rule3 = ctrl.Rule(temperature['hot'], fan_speed['high'])

# 6) Build control system and simulation object
fan_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
fan_sim  = ctrl.ControlSystemSimulation(fan_ctrl)

# 7) Provide input and compute
def compute_fan_speed(input_temperature):
    fan_sim.input['temperature'] = input_temperature
    fan_sim.compute()                        # runs fuzzify -> infer -> defuzzify
    return fan_sim.output['fan_speed']

# 8) Example usage & display
if __name__ == "__main__":
    plot_mfs()                               # show membership functions
    test_temps = [5, 18, 30, 42]             # sample temperatures to test
    for t in test_temps:
        speed = compute_fan_speed(t)
        print(f"Temperature = {t} °C -> Defuzzified Fan Speed = {speed:.2f} %")

    # Visualize the result for one of the test cases (e.g., 30 °C)
    fan_sim.input['temperature'] = 30
    fan_sim.compute()
    # The Consequent.view(sim=...) call opens plots provided by skfuzzy:
    fan_speed.view(sim=fan_sim)              # shows aggregated activation and defuzzified result
    plt.show()
