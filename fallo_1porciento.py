import numpy as np
import matplotlib.pyplot as plt

# --- Funciones auxiliares ---

def weibull_failure_probability(alpha, T, t):
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    A, B = 1.11e20, 48.24
    return A * np.exp(-year / B)

def calculate_repowering_needs(installed_power, years, alpha, T, T_2007_2008):
    repowering_needs = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T_2007_2008 if install_year in [2007, 2008] else T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            repowering_needs[j] += installed_power[i] * failure_prob
    return repowering_needs

def pv_waste_mass(installed_power, years, alpha, T, T_2007_2008):
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T_2007_2008 if install_year in [2007, 2008] else T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            waste_mass[j] += installed_power[i] * mass_to_power_ratio(install_year) * failure_prob
    return waste_mass

# --- Datos base ---

years = np.arange(2005, 2051)
entso_installed_power = np.array(
    [19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 100, 1500, 1800, 2000,
     2250, 2500, 3100, 3750, 4400, 5250, 6200, 7000, 2200] + [2147] * 19
) * 0.995

# Parámetros Weibull
weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'EarlyLoss-1':   {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 20},
    'EarlyLoss-2':   {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 20},
}

# --- Resultados sin fallo (sin repotenciación) ---
results_no_failure = {}
for scenario, params in weibull_params.items():
    results_no_failure[scenario] = pv_waste_mass(
        entso_installed_power, years, params['alpha'], params['T'], params['T_2007_2008']
    )

# --- Resultados con fallo (con repotenciación) ---
results_with_failure = {}
for scenario, params in weibull_params.items():
    repowering = calculate_repowering_needs(
        entso_installed_power, years, params['alpha'], params['T'], params['T_2007_2008']
    )
    adjusted_power = entso_installed_power + repowering
    results_with_failure[scenario] = pv_waste_mass(
        adjusted_power, years, params['alpha'], params['T'], params['T_2007_2008']
    )

# --- Gráfico Regular Loss ---
fig_reg, ax_reg = plt.subplots(figsize=(10, 6))
for scenario in ['RegularLoss-1', 'RegularLoss-2']:
    ax_reg.plot(years, results_with_failure[scenario], '--', label=f"{scenario} (considerando fallo 1%)")
    ax_reg.plot(years, results_no_failure[scenario], '-', label=f"{scenario} (sin considerar fallo 1%)")
ax_reg.set_xlabel("Año")
ax_reg.set_ylabel("Masa de residuos (toneladas)")
ax_reg.legend()
ax_reg.grid(True)
plt.tight_layout()
plt.show()
# --- Gráfico Early Loss ---
fig_early, ax_early = plt.subplots(figsize=(10, 6))
for scenario in ['EarlyLoss-1', 'EarlyLoss-2']:
    ax_early.plot(years, results_with_failure[scenario], '--', label=f"{scenario} (considerando fallo 1%)")
    ax_early.plot(years, results_no_failure[scenario], '-', label=f"{scenario} (sin considerar fallo 1%)")
ax_early.set_xlabel("Año")
ax_early.set_ylabel("Masa de residuos (toneladas)")
ax_early.legend()
ax_early.grid(True)
plt.tight_layout()
