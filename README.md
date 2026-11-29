# Unit 4002 – Engineering Mathematics

Análisis del consumo y enfriamiento de un amplificador de sonido profesional. En la Fase II se estudian 20 ensayos simulados mediante estadística descriptiva, correlación, probabilidad y un contraste de hipótesis.

**Los datos son ficticios.** No corresponden a un equipo comercial ni permiten diagnosticar una avería real.

## Archivos

- `analisis_amplificador.ipynb`: notebook con la generación de los datos, los cálculos, las verificaciones y las gráficas.
- `datos_amplificador.csv`: los 20 ensayos utilizados en el estudio.
- `graficas/`: cuatro gráficos estadísticos de la Fase II y reproducción de las dos curvas de la Fase I.

## Cómo reproducir los resultados

1. Abrir o descargar el notebook y los archivos del repositorio.
2. Ejecutar `analisis_amplificador.ipynb` en Jupyter Notebook o Google Colab con Python 3. Se emplean NumPy, pandas, Matplotlib y SciPy (disponibles habitualmente en Colab).
3. Ejecutar las celdas en orden (Run All). El notebook genera el CSV con la semilla 4002, realiza las comprobaciones y guarda las imágenes en `graficas/`.

En Colab, los archivos producidos se encuentran en el panel de archivos del entorno de ejecución; se generan de nuevo en cada sesión. Las pruebas con NumPy y SciPy comparan los resultados con las fórmulas desarrolladas en el notebook.

## Uso de IA

He utilizado ChatGPT como apoyo para preparar el borrador de la simulación, desarrollar el código y ayudar en la interpretación de los resultados. Los cálculos se han contrastado mediante las fórmulas estudiadas en clase y su comprobación con Python.