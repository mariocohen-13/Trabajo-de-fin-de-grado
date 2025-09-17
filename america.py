import numpy as np
import matplotlib.pyplot as plt

# --- Parámetros Weibull y relación masa-potencia ---
def weibull_failure_probability(alpha, T, t):
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    A, B = 1.11e20, 48.24
    return A * np.exp(-year / B)

# --- Parámetros por escenario (sin boom relevante en América) ---
weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 30},
}

# --- Funciones principales ---
def calculate_repowering_needs(installed_power, years, alpha, T, T_special):
    repowering = np.zeros_like(years, dtype=float)
    for j, current_year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > current_year:
                continue
            T_life = T_special if install_year in [2007, 2008] else T
            t = current_year - install_year
            dp = weibull_failure_probability(alpha, T_life, t + 1) - weibull_failure_probability(alpha, T_life, t)
            repowering[j] += installed_power[i] * dp
    return repowering

def pv_waste_mass(installed_power, years, alpha, T, T_special):
    waste = np.zeros_like(years, dtype=float)
    for j, current_year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > current_year:
                continue
            T_life = T_special if install_year in [2007, 2008] else T
            t = current_year - install_year
            dp = weibull_failure_probability(alpha, T_life, t + 1) - weibull_failure_probability(alpha, T_life, t)
            waste[j] += installed_power[i] * mass_to_power_ratio(install_year) * dp
    return waste

# --- Datos de América ---
years = np.arange(2005, 2051)
america_installed_power = np.array([
    179.1, 208.95, 298.5, 199.0, 497.5, 1283.55, 2298.45, 2955.15,
    4616.8, 4835.7, 6099.35, 11134.05, 8298.3, 8178.9, 9950.0,
    14775.75, 18855.25, 18875.15
] + [19700] * 28) * 0.995

# --- Cálculo y resultados ---
adjusted_results = {}

for scenario_name, params in weibull_params.items():
    repowering = calculate_repowering_needs(america_installed_power, years, params['alpha'], params['T'], params['T_2007_2008'])
    adjusted_power = america_installed_power + repowering
    adjusted_results[scenario_name] = pv_waste_mass(adjusted_power, years, params['alpha'], params['T'], params['T_2007_2008'])

# --- Gráfica combinada ---
plt.figure(figsize=(12, 6))

for scenario_name, values in adjusted_results.items():
    plt.plot(years, values, label=f"{scenario_name} - Estados Unidos")

#plt.title("Evolución de masa de residuos fotovoltaicos en Estados Unidos (con repotenciación)")
plt.xlabel("Año", fontsize=16)
plt.ylabel("Masa de residuos (toneladas)", fontsize=16)
plt.legend()
plt.legend(fontsize=16)
plt.grid(True)
plt.tight_layout()
plt.show()

