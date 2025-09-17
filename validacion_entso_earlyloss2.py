import numpy as np
import matplotlib.pyplot as plt

# Crear una secuencia de años de 2005 a 2050
years = np.arange(2005, 2051)

# Datos proporcionados
residues_entso_earlyloss2_alg = [150, 200, 289, 289, 1211, 2135, 3367, 4600, 6143, 7685, 9228, 11081, 12624, 14167, 15400, 16942, 18485, 19718, 20951, 22493, 24063, 25578, 26811, 28664, 30826, 33609, 37011, 41033, 45055, 50317, 55268, 60221, 65482, 71674, 77865, 82818, 90248, 97059, 102630, 109440, 114390, 121810, 127090, 132660, 137300, 140700] #bien
residues_entso_earltloss2_orig = [150, 200, 289, 289, 964, 1688, 2652, 3858, 5064, 6752, 8199, 9646, 11576, 12781, 14228, 15675, 17122, 18328, 19534, 20982, 22428, 23633, 25322, 27733, 29662, 32556, 35691, 39550, 43408, 48232, 52814, 58119, 64148, 69695, 75965, 81752, 87781, 94775, 100800, 107800, 113830, 119610, 125400, 131190, 136740, 142040]
# Crear la gráfica
plt.figure(figsize=(10, 6))
plt.plot(years, residues_entso_earlyloss2_alg, 'o-', label='(Algoritmo propio)')
plt.plot(years, residues_entso_earltloss2_orig, 's-', label='(Artículo de referencia)')

# Configuración del gráfico
plt.xlabel("Año")
plt.ylabel("Residuos Fotovoltaicos (toneladas/MW)")
#plt.title("Comparación del escenario ENTSO Early Loss (2) ")
plt.legend()
plt.grid()

# Mostrar el gráfico
plt.show()