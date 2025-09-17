import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
#cambiar
residues_bnef_earlyloss1_alg = [150, 200, 200, 289, 289, 619, 929, 1549, 2169, 3099, 4028, 4958, 5888, 6508, 7747, 8677, 9917, 11467, 13017, 14566, 16426, 18595, 20764, 23244, 25723, 28822, 31921, 35021, 38120, 41839, 45558, 49277, 52996, 56715, 60434, 64773, 68492, 72521, 76240, 80269, 84298, 87707, 91426, 94835, 98554, 101304] #hecho
residues_bnef_earlyloss1_orig = [150, 200, 200, 289, 289, 619, 929, 1446, 1929, 2652, 3376, 4582, 5305, 6028, 6993, 7958, 9164, 10370, 11817, 13505, 15193, 17122, 19534, 21704, 23875, 26768, 29421, 32315, 35450, 38344, 41720, 45096, 48473, 52090, 55707, 59084, 62701, 66318, 69453, 73071, 76447, 79582, 82958, 86093, 88746, 92122 ]

# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_bnef_earlyloss1_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_bnef_earlyloss1_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año", fontsize=15)
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)", fontsize=15)
#plt.title("Comparación del escenario ENTSO Regular Loss (1) ")
plt.legend()
plt.legend(fontsize=12)
plt.grid()

# Mostrar el gráfico
plt.show()