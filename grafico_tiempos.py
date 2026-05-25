import matplotlib.pyplot as plt

versiones = ["Original", "Optimizado"]
tiempos = [111.47, 0.54]

plt.bar(versiones, tiempos)

plt.title("Comparación de tiempos de ejecución")
plt.xlabel("Versión del código")
plt.ylabel("Tiempo en segundos")

plt.savefig("comparacion_tiempos.png")

plt.show()