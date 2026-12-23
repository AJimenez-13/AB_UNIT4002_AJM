"""Figura 4 corregida: tiempos independientes de los ensayos de fase II."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Tiempos (min) transcritos de la tabla de 20 ensayos del paper de fase II.
tiempos = [11.8, 12.7, 11.5, 10.6, 13.0, 10.1, 13.4, 11.6, 12.6, 12.6,
           12.0, 13.1, 11.3, 13.3, 14.2, 13.2, 12.8, 10.5, 12.8, 13.0]
carpeta = Path(__file__).resolve().parent / "graficas_lo3"
carpeta.mkdir(exist_ok=True)

fig, ax = plt.subplots(figsize=(7.1, 3.0))
ax.scatter(np.arange(1, 21), tiempos, color="#1f77b4", s=30,
           label="Ensayos simulados")
ax.axhline(12.04, color="#d62728", linestyle="--", label="Modelo: 12,04 min")
ax.set(xlabel="Ensayo", ylabel="Tiempo hasta 40 °C (min)",
       xticks=[1, 5, 10, 15, 20], xlim=(0.5, 20.5), ylim=(9.5, 15))
ax.grid(alpha=0.22)
ax.legend(fontsize=9)
fig.tight_layout()
fig.savefig(carpeta / "04_ensayos_puntos.png", dpi=200)
plt.close(fig)
