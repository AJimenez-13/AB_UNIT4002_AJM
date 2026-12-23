# Fase III (LO3) – Amplificador de sonido profesional

Ampliación del Assignment Brief de Engineering Mathematics (Unit 4002). Los ejemplos de señales y velocidades son simulados. No corresponden a mediciones de un amplificador real.

## Archivos

- `U4002_LO3_AJM_Comprobacion_Revisada.ipynb`: resolución computacional y comparación con el desarrollo analítico del paper.
- `graficas_lo3/`: representaciones de las figuras 7–9 y versión corregida de la figura 4 de la fase II.
- `actualizar_figura4.py`: reproduce la figura 4 con puntos independientes a partir de los tiempos publicados en la tabla de 20 ensayos de la fase II.
- `requirements.txt`: versiones de NumPy y Matplotlib que se utilizaron para comprobar el código.

## Ejecución

Se ha comprobado el código con Python 3.12. Desde esta carpeta (LO3), instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Abrir el notebook con Jupyter o un entorno compatible con archivos `.ipynb`. Ejecutar todas las celdas en orden desde el inicio. La carpeta `graficas_lo3` se crea automáticamente y guarda las tres gráficas de LO3.

Para reproducir la mejora gráfica de la fase II:

```bash
python actualizar_figura4.py
```

Este script usa únicamente los tiempos transcritos de la tabla del paper de fase II. No modifica ni genera de nuevo el CSV original de los ensayos.

## Correspondencia con el paper

| Caso | Apartado del paper | Bloque del notebook |
|---|---|---|
| Señal individual (P6) | 4.8 | 1 |
| Superposición (M3) | 4.9 | 2 |
| Vector en el plano (P7) | 4.10.1 | 3 |
| Vector en el espacio (P7) | 4.10.2 | 4 |
| Comparación (D2) | 4.11 | 5 |

La amplitud equivalente de las dos ondas de igual frecuencia es √7 V y su fase es aproximadamente 10,89°. Se experimenta con el desfase entre las dos señales y con la componente lateral de la velocidad del aire. Las comprobaciones del notebook contrastan las soluciones matemáticas; no validan por sí solas el comportamiento de un equipo real.

Si se modifican los parámetros de los casos base, también hay que recalcular las predicciones analíticas y actualizar el paper. Se conservan los datos y los archivos originales de las fases anteriores.
