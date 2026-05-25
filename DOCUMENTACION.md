# Actividad Autónoma 4 - Optimización de Código

**Estudiante:** Olga Arguello  
**Carrera:** Ciencia de Datos  
**Unidad 2:** Herramientas y Metodologías en Ciencia de Datos  
**Tema 2:** Buenas Prácticas en Programación para Ciencia de Datos

---

## Introducción

El código original calcula números primos en un rango de 1 a 100,000 utilizando un algoritmo ineficiente que verifica divisores desde 2 hasta n-1. Se identificaron problemas de rendimiento debido a la complejidad algorítmica O(n²).

## Optimización Aplicada

1. **Reducción del rango de búsqueda:** Se itera solo hasta la raíz cuadrada de n.
2. **Uso de comprensión de listas:** Para generación eficiente de datos.
3. **Estructura de conjuntos (set):** Para búsquedas O(1).

## Resultados

| Métrica | Original | Optimizado |
|---------|----------|------------|
| Tiempo ejecución | 111.48 seg | 0.54 seg |
| Mejora | - | **99.5% más rápido** |

## Análisis cProfile

El profiling mostró que la función de verificación de primos consumía el 98% del tiempo en el código original. Tras la optimización, el tiempo se redujo drásticamente.

## Conclusiones

- La optimización logró una mejora de ~206 veces en velocidad.
- Es fundamental elegir algoritmos eficientes (raíz cuadrada vs. iteración completa).
- El profiling ayuda a identificar cuellos de botella.

## Repositorio

https://github.com/OEA-hub/AA4_CulturaDigital_OlgaArguello

