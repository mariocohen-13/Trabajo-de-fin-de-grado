import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    #A, B = 1.11e20, 48.24 #B=48.24(original) B=48.87(corregido)  # Constantes de la ecuación
    A, B = 2.72e25, 37.11  # Constantes de la ecuación del articulo
    return A * np.exp(-year / B)

weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30}
}

def calculate_repowering_needs(installed_power, years, alpha, T):
    """Calcula las necesidades de repotenciación."""
    repowering_needs = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            repowering_needs[j] += installed_power[i] * failure_prob
    return repowering_needs

def pv_waste_mass(installed_power, years, alpha, T):
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue
            t_lifetime = T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            waste_mass[j] += installed_power[i] * mass_to_power_ratio(install_year) * failure_prob
    return waste_mass

# Potencia retirada anual (MW) en los escenarios Regular (1) para la Unión Europea y China, según la Figura 4

years = np.arange(2005, 2051)

# Unión Europea: datos del 2005 hasta 2023 de ourworldindata, desde 2023 se suman 46.88 GW anuales para llegar al objetivo
eu_installed_power = [
    2270, 3220, 4990, 10440, 17000, 30620, 53290, 71050, 79720, 83630, 
    87700, 91510, 96250, 104040, 120190, 138420, 164660, 205580, 256550, 
    303430, 350310, 397190, 444070, 490950, 537830, 584710, 631590, 678470, 
    725350, 772230, 819110, 865990, 912870, 959750, 1006630, 1053510, 
    1100390, 1147270, 1194150, 1241030, 1287910, 1334790, 1381670, 
    1428550, 1475430, 1522310
]


# China: datos del 2005 hasta el 2023 de ourworldindata, desde 2023 se suman 33.34 GW anuales para llegar al objetivo
china_installed_power = [
    140, 160, 200, 250, 410, 1020, 3110, 6720, 17760, 28400,
    43550, 77820, 130830, 175260, 204970, 253860, 306970, 393030, 609920,
    643260, 676600, 709940, 743280, 776620, 809960, 843300, 876640, 909980,
    943320, 976660, 1010000, 1043340, 1076680, 1110020, 1143360, 1176700,
    1210040, 1243380, 1276720, 1310060, 1343400, 1376740, 1410080, 1443420,
    1476760, 1510100
]

# Calcular necesidades de repotenciación
repowering_results = {}
for scenario_name, params in weibull_params.items():
    repowering_results[scenario_name] = {
        'EU': calculate_repowering_needs(eu_installed_power, years, params['alpha'], params['T']),
        'CHINA': calculate_repowering_needs(china_installed_power, years, params['alpha'], params['T']),
    }

# Ajustar la capacidad instalada considerando repotenciación
adjusted_installed_power = {}
for scenario_name in weibull_params.keys():
    adjusted_installed_power[scenario_name] = {
        'EU': eu_installed_power + repowering_results[scenario_name]['EU'],
        'CHINA': china_installed_power + repowering_results[scenario_name]['CHINA'],
    }

# Calcular la masa de residuos con la capacidad ajustada
adjusted_results = {}
for scenario_name, params in weibull_params.items():
    adjusted_results[scenario_name] = {
        'EU': pv_waste_mass(adjusted_installed_power[scenario_name]['EU'], years, params['alpha'], params['T']),
        'CHINA': pv_waste_mass(adjusted_installed_power[scenario_name]['CHINA'], years, params['alpha'], params['T']),
    }

# Graficar los resultados
fig, axs = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

# Regular Loss
for scenario_name in ['RegularLoss-1', 'EarlyLoss-1']:
    axs[0].plot(years, adjusted_results[scenario_name]['EU'], '--', label=f"{scenario_name} EU (Repotenciado)")
    axs[0].plot(years, adjusted_results[scenario_name]['CHINA'], '<', label=f"{scenario_name} CHINA (Repotenciado)")
axs[0].set_title("Evolución de masa de residuos (Regular Loss) con Repotenciación")
axs[0].set_ylabel("Masa de residuos (toneladas)")
axs[0].legend()
axs[0].grid()

plt.tight_layout()
plt.show()
