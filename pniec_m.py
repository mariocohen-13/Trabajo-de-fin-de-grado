import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    A, B = 1.11e20, 48.24  # Parámetros ajustados
    return A * np.exp(-year / B)

# Parámetros Weibull para los escenarios
weibull_params = {
      'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 20},
    'EarlyLoss-2': {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 20}
}

def calculate_repowering_needs(installed_power, years, alpha, T, T_2007_2008):
    """Calcula las necesidades de repotenciación."""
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
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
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

# Datos de potencia instalada (descontando el 0,5% de pérdida en transporte e instalación)
years = np.arange(2005, 2051)
pniec_installed_power = np.array([19, 89, 364, 2940, 260, 500, 400, 300, 150, 7, 7, 9, 100, 800, 2361, 2698, 3049, 6098, 5400, 8137, 17580, 3930, 3930 , 3930, 3930, 3930, 3930, 3930 , 3930, 3930, 3930] + [3930] * 15) * 0.995

# Calcular necesidades de repotenciación
repowering_results = {}
for scenario_name, params in weibull_params.items():
    repowering_results[scenario_name] = {
        'PNIEC': calculate_repowering_needs(pniec_installed_power, years, params['alpha'], params['T'], params['T_2007_2008']),
    }

# Ajustar la capacidad instalada considerando repotenciación
adjusted_installed_power = {}
for scenario_name in weibull_params.keys():
    adjusted_installed_power[scenario_name] = {
        'PNIEC': pniec_installed_power + repowering_results[scenario_name]['PNIEC'],
    }

# Calcular la masa de residuos con la capacidad ajustada
adjusted_results = {}
for scenario_name, params in weibull_params.items():
    adjusted_results[scenario_name] = {
        'PNIEC': pv_waste_mass(adjusted_installed_power[scenario_name]['PNIEC'], years, params['alpha'], params['T'], params['T_2007_2008']),
    }

# Graficar los resultados
# fig, axs = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

# # Regular Loss
# for scenario_name in ['RegularLoss-1', 'RegularLoss-2' ]:
#     axs[0].plot(years, adjusted_results[scenario_name]['PNIEC'], '--', label=f"{scenario_name} PNIEC")
# axs[0].set_ylabel("Masa de residuos (toneladas)")
# axs[0].set_xlabel("Año")
# axs[0].legend()
# axs[0].grid()

# # Early Loss
# # for scenario_name in ['EarlyLoss-1', 'EarlyLoss-2']:
# #     axs[1].plot(years, adjusted_results[scenario_name]['PNIEC'], '--', label=f"{scenario_name} PNIEC")
# # axs[1].set_title("Evolución de masa de residuos fotovoltaicos (Early Loss)")
# # axs[1].set_xlabel("Año")
# # axs[1].set_ylabel("Masa de residuos (toneladas)")
# # axs[1].legend()
# # axs[1].grid()

# plt.tight_layout()
# plt.show()
# Graficar solo Regular Loss
fig, ax = plt.subplots(figsize=(10, 6))

for scenario_name in ['RegularLoss-1', 'RegularLoss-2']:
    ax.plot(years, adjusted_results[scenario_name]['PNIEC'], '--', label=f"{scenario_name} PNIEC")

ax.set_xlabel("Año", fontsize=16)
ax.set_ylabel("Masa de residuos (toneladas)", fontsize=16)
ax.legend(fontsize=16)
ax.grid()

plt.tight_layout()
plt.show()