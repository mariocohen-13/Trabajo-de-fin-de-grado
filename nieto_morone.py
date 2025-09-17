import numpy as np
import matplotlib.pyplot as plt

# Parámetros Weibull y relación masa-potencia
def weibull_failure_probability(alpha, T, t):
    """Función de falla acumulada Weibull."""
    return 1 - np.exp(-(t / T)**alpha)

def mass_to_power_ratio(year):
    """Relación masa-potencia."""
    #Valores de B: 48.24(original) 48.87(corregido
    #A, B = 1.11e20, 48.24  
    A, B = 2.72e25, 37.11  
    return A * np.exp(-year / B)

weibull_params = {
    'RegularLoss-1': {'alpha': 5.3759, 'T': 30},
    'EarlyLoss-1': {'alpha': 2.4928, 'T': 30},
}

# Es la misma funcion que pv_waste_mass
# def repowering_needs(installed_power, years, alpha, T):
#     """Calcula la masa de residuos anuales basada en la ecuación 5."""
#     repowering_needs = np.zeros_like(years, dtype=float)
#     for j, year in enumerate(years):
#         for i, install_year in enumerate(years):
#             if install_year > year:
#                 continue  # No calcular para años futuros
#             boom_years = [2007,2008]
#             t_lifetime = params['T_2007_2008'] if install_year in boom_years else T
#             t = year - install_year
#             failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
#             repowering_needs[j] += installed_power[i] * failure_prob
#     return repowering_needs

# Ecuación 5: Cálculo de masa de desechos fotovoltaicos
def pv_waste_mass(installed_power, years, alpha, T):
    """Calcula la masa de residuos anuales basada en la ecuación 5."""
    waste_mass = np.zeros_like(years, dtype=float)
    for j, year in enumerate(years):
        for i, install_year in enumerate(years):
            if install_year > year:
                continue  # No calcular para años futuros
            t_lifetime = T
            t = year - install_year
            failure_prob = weibull_failure_probability(alpha, t_lifetime, t + 1) - weibull_failure_probability(alpha, t_lifetime, t)
            waste_mass[j] += installed_power[i] * mass_to_power_ratio(year) * failure_prob
    return waste_mass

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

# Cálculo de desechos para cada escenario
results = {}

#Escenarios RegularLoss-1 y EarlyLoss-1 (sin T2007-2008)

for scenario_name, params in weibull_params.items():
        if '1' in scenario_name:  # Escenarios sin T2007-2008
            results[scenario_name] = {
            'EU': pv_waste_mass(eu_installed_power, years, params['alpha'], params['T']),
            'CHINA': pv_waste_mass(china_installed_power, years, params['alpha'], params['T']),
        }
            
# Escenarios RegularLoss-2 y EarlyLoss-2 (con T2007-2008)

for scenario_name, params in weibull_params.items():
    if '2' in scenario_name:  # Escenarios con T2007-2008
        results[scenario_name] = {
            'EU': pv_waste_mass(eu_installed_power, years, params['alpha'], params['T']),
            'CHINA': pv_waste_mass(china_installed_power, years, params['alpha'], params['T']),
        }

# for scenario_name, params in weibull_params.items():
#     T_used = T_2007_2008 if '2' in scenario_name else params['T']
#     results[scenario_name] = {
#         'ENTSO': pv_waste_mass(entso_installed_power, years, params['alpha'],params['T'], T_2007_2008),
#         'BNEF': pv_waste_mass(bnef_installed_power, years, params['alpha'],params['T'], T_2007_2008),
#     }

eu = pv_waste_mass(eu_installed_power, years, params['alpha'], params['T'])
china = pv_waste_mass(china_installed_power, years, params['alpha'],params['T'] )


print("\n-----Tabla VI - Masa Anual de Desechos PV")
print("\nENTSO - Regular Loss 1 Annual Waste:\n", eu)
print("\nBNEF - Regular Loss 1 Annual Waste:\n", china)


print("\n----- Valores de la Gráfica -----\n")

for scenario_name, scenario_data in results.items():
    print(f"\nEscenario: {scenario_name}")
    print(f"{'Año':<6} {'EU (ton)':<15} {'CHINA (ton)':<15}")
    print("-" * 40)
    for year, entso_val, bnef_val in zip(years, scenario_data['EU'], scenario_data['CHINA']):
        print(f"{year:<6} {entso_val:<15.2f} {bnef_val:<15.2f}")

print("\n----- Fin de los Valores de la Gráfica -----\n")

# Graficar las Figuras 2 y 3
fig, axs = plt.subplots(2, 1, figsize=(8, 10), sharex=True)

# Figura 1: RegularLoss
for scenario_name in ['RegularLoss-1', 'EarlyLoss-1']:
    axs[0].plot(years, results[scenario_name]['EU'], '--', label=f"{scenario_name} EU")
    axs[0].plot(years, results[scenario_name]['CHINA'],'<', label=f"{scenario_name} CHINA")

axs[0].set_title("Figura 1: Evolución de masa de residuos")
axs[0].set_ylabel("Masa de residuos (toneladas)")
axs[0].legend()
axs[0].grid()

plt.tight_layout()
plt.show()



