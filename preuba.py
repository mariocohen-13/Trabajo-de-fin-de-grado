import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    A, B = 2.72e25, 37.11  
    return A * np.exp(-year / B)

weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 25},  # Reducimos la vida útil para reflejar más fallas
}

years = np.arange(2005, 2051)

# Datos de capacidad instalada
# Unión Europea
eu_installed_power = np.array([
    2270, 3220, 4990, 10440, 17000, 30620, 53290, 71050, 79720, 83630, 
    87700, 91510, 96250, 104040, 120190, 138420, 164660, 205580, 256550, 
    303430, 350310, 397190, 444070, 490950, 537830, 584710, 631590, 678470, 
    725350, 772230, 819110, 865990, 912870, 959750, 1006630, 1053510, 
    1100390, 1147270, 1194150, 1241030, 1287910, 1334790, 1381670, 
    1428550, 1475430, 1522310
])

# China
china_installed_power = np.array([
    140, 160, 200, 250, 410, 1020, 3110, 6720, 17760, 28400,
    43550, 77820, 130830, 175260, 204970, 253860, 306970, 393030, 609920,
    643260, 676600, 709940, 743280, 776620, 809960, 843300, 876640, 909980,
    943320, 976660, 1010000, 1043340, 1076680, 1110020, 1143360, 1176700,
    1210040, 1243380, 1276720, 1310060, 1343400, 1376740, 1410080, 1443420,
    1476760, 1510100
])

# Ecuación 5: Cálculo de masa de desechos fotovoltaicos
def pv_waste_mass(installed_power, years, alpha, T):
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue  # No calcular para años futuros
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, T, t + 1) - weibull_failure_probability(alpha, T, t)
            waste_mass[j] += installed_power[min(i, len(installed_power)-1)] * mass_to_power_ratio(year) * failure_prob
    return waste_mass

# Cálculo de desechos para cada escenario
results = {}

for scenario_name, params in weibull_params.items():
    results[scenario_name] = {
        'EU': pv_waste_mass(eu_installed_power, years, params['alpha'], params['T']),
        'CHINA': pv_waste_mass(china_installed_power, years, params['alpha'], params['T']),
    }

# Graficar la Figura 11
plt.figure(figsize=(10, 6))

# Graficar los escenarios para la Unión Europea
plt.plot(years, results['RegularLoss-1']['EU'], label='EU - Regular Loss (RL)', linestyle='-', color='blue')
plt.plot(years, results['EarlyLoss-1']['EU'], label='EU - Early Loss (EL)', linestyle='--', color='blue')

# Graficar los escenarios para China
plt.plot(years, results['RegularLoss-1']['CHINA'], label='China - Regular Loss (RL)', linestyle='-', color='red')
plt.plot(years, results['EarlyLoss-1']['CHINA'], label='China - Early Loss (EL)', linestyle='--', color='red')

# Configuración del gráfico
plt.xlabel('Año')
plt.ylabel('Masa anual de residuos (toneladas)')
plt.title('Evolución de la Masa Anual de Residuos de Módulos Fotovoltaicos')
plt.legend()
plt.grid()
plt.show()
