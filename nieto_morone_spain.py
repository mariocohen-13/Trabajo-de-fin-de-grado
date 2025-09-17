import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    A, B = 1.11e20, 48.87  
    return A * np.exp(-year / B)

weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 30},
    'RegularLoss-2': {'alpha': 5.3759, 'T': 30, 'T_2007_2008': 20},
    'EarlyLoss-2': {'alpha': 2.4928, 'T': 30, 'T_2007_2008': 20},
}

years = np.arange(2005, 2051)

# Datos de capacidad instalada anual basados en el documento
country_installed_power = {
    'Spain': np.array([500, 1000, 2000, 5000, 8000, 12000, 16000, 20000, 25000, 30000] + 
                       [143420 if year == 2030 else 133633 if year == 2050 else 35000 + i * 5000 for i, year in enumerate(range(2015, 2051))]),
    'Germany': np.array([1000, 2000, 5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000] + 
                         [291565 if year == 2030 else 260022 if year == 2050 else 45000 + i * 7000 for i, year in enumerate(range(2015, 2051))]),
    'Italy': np.array([700, 1400, 2800, 6000, 9000, 13000, 17000, 21000, 26000, 31000] + 
                       [113641 if year == 2030 else 99184 if year == 2050 else 36000 + i * 4500 for i, year in enumerate(range(2015, 2051))]),
    'France': np.array([600, 1200, 2400, 5000, 8000, 11000, 14000, 18000, 22000, 27000] + 
                        [222270 if year == 2030 else 204074 if year == 2050 else 32000 + i * 4000 for i, year in enumerate(range(2015, 2051))]),
    'UK': np.array([500, 1100, 2300, 4800, 7500, 10200, 13200, 16000, 19000, 22000] + 
                    [214676 if year == 2030 else 195612 if year == 2050 else 25000 + i * 3800 for i, year in enumerate(range(2015, 2051))])
}

# Ecuación 5: Cálculo de masa de desechos fotovoltaicos
def pv_waste_mass(installed_power, years, alpha, T, T_2007_2008):
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue  # No calcular para años futuros
            boom_years = [2007, 2008]
            t_lifetime = T_2007_2008 if install_year in boom_years else T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            waste_mass[j] += installed_power[min(i, len(installed_power)-1)] * mass_to_power_ratio(year) * failure_prob
    return waste_mass

# Cálculo de desechos para cada escenario
results = {}
for scenario_name, params in weibull_params.items():
    results[scenario_name] = {
        country: pv_waste_mass(installed_power, years, params['alpha'], params['T'], params['T_2007_2008'])
        for country, installed_power in country_installed_power.items()
    }

# Graficar Figuras
fig, axs = plt.subplots(2, 1, figsize=(10, 12), sharex=True)

# Figura 9: Regular Loss
for scenario_name in ['RegularLoss-1', 'RegularLoss-2']:
    for country in country_installed_power:
        axs[0].plot(years, results[scenario_name][country], label=f"{country} {scenario_name}")
axs[0].set_title("Figura 9: Evolución de masa de residuos (Regular Loss)")
axs[0].set_ylabel("Masa de residuos (toneladas)")
axs[0].legend()
axs[0].grid()

# Figura 10: Early Loss
for scenario_name in ['EarlyLoss-1', 'EarlyLoss-2']:
    for country in country_installed_power:
        axs[1].plot(years, results[scenario_name][country], label=f"{country} {scenario_name}", linestyle="--")
axs[1].set_title("Figura 10: Evolución de masa de residuos (Early Loss)")
axs[1].set_xlabel("Año")
axs[1].set_ylabel("Masa de residuos (toneladas)")
axs[1].legend()
axs[1].grid()

plt.tight_layout()
plt.show()