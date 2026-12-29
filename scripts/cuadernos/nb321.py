"""Fuente del cuaderno «Lluvia extrema en Montería» (book/03_amenazas/321_lluvia_extrema_monteria.ipynb)."""
CELLS = []
def md(t): CELLS.append(("md", t.strip("\n")))
def code(t): CELLS.append(("code", t.strip("\n")))

md(r'''
# Lluvia extrema en Montería: ¿cuánto cambia con el clima?

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mromerot/teoria-riesgos/blob/main/book/03_amenazas/321_lluvia_extrema_monteria.ipynb)

```{warning}
**Piloto de método.** Este cuaderno enseña a pasar de modelos climáticos a un factor de cambio de la lluvia extrema. No es una evaluación de amenaza de Montería y sus valores en milímetros **no sirven para diseñar**: son promedios de celdas de unos 25 km, no lluvia de estación.
```

```{note}
**Declaración de uso de IA.** El código y el texto se redactaron con la asistencia de Claude (Anthropic, modelo Opus 5.6). Las cifras y la figura salen del código. La interpretación está por revisar por la persona autora, que responde por el contenido.
```

## 1. Pregunta

El capítulo [](305_inundacion.md) pide curvas intensidad–duración–frecuencia (IDF) actuales y futuras. Las actuales las publica el IDEAM. Este cuaderno responde qué se le puede hacer a esa curva con proyecciones: **¿por cuánto habría que multiplicarla, y con qué confianza?**

## 2. Datos

| Dato | Fuente | Detalle |
|---|---|---|
| Lluvia diaria simulada | NEX-GDDP-CMIP6, de la NASA {cite:p}`thrasher2022nex` | Celda de 0,25° que contiene Montería (8,875° N, 75,875° O) |
| Modelos | CNRM-ESM2-1, EC-Earth3, MIROC6, MPI-ESM1-2-HR y MRI-ESM2-0 | Los cinco se eligieron por disponibilidad, no por desempeño |
| Periodos | Histórico, 1985–2014; futuro, 2041–2070 | Escenarios SSP2-4.5 y SSP3-7.0, los que recomienda CCDR-tools como principales {cite:p}`ccdr2025tools` |

Es la misma base que usó el IDEAM en los escenarios de la Cuarta Comunicación, que emplea 25 modelos {cite:p}`ideam2024escenarios`. Las 450 series anuales se descargaron el 28 de diciembre de 2026 del servidor de la NASA. Aquí se leen ya resumidas en cuatro índices por año: lluvia máxima en un día (`rx1day`), en cinco días (`rx5day`), total anual y días con 20 mm o más (`r20mm`).
''')

code(r'''
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

LOCAL = Path("../../scripts/cuadernos/indices_lluvia_monteria.csv")
WEB = "https://raw.githubusercontent.com/mromerot/teoria-riesgos/main/scripts/cuadernos/indices_lluvia_monteria.csv"
d = pd.read_csv(LOCAL if LOCAL.exists() else WEB)

assert (d.groupby(["modelo", "escenario"]).size() == 30).all(), "faltan años"
assert (d.rx1day <= d.rx5day + 0.01).all() and (d.rx5day <= d.total).all(), "índices incoherentes"

d.groupby(["escenario", "modelo"])[["rx1day", "rx5day", "total", "r20mm"]].mean().round(1)
''')

md(r'''
## 3. Método

1. **Ajuste.** A los 30 máximos anuales de cada modelo y periodo se les ajusta una distribución de Gumbel por momentos L. Con 30 años, una distribución de tres parámetros sería más flexible, pero mucho más inestable.
2. **Factor de cambio.** Para cada periodo de retorno se divide el valor futuro entre el histórico **del mismo modelo**. El sesgo del modelo se cancela en buena parte, que es la idea del umbral relativo explicada en [](../02_metodologia/23_escenarios_climaticos.md).
3. **Incertidumbre de muestreo.** Se remuestrean los años 2000 veces (*bootstrap*) y se toma el intervalo de 90 %.
4. **Cambio de frecuencia.** Se calcula cada cuántos años ocurriría en el futuro la lluvia que hoy tiene un periodo de retorno de 100 años.
''')

code(r'''
RP = np.array([2, 10, 25, 50, 100])
FUTUROS = {"ssp245": "SSP2-4.5", "ssp370": "SSP3-7.0"}

def gumbel(x):
    """Posición y escala por momentos L. Acepta (años,) o (muestras, años)."""
    x = np.sort(np.atleast_2d(x), axis=1); n = x.shape[1]
    b0, b1 = x.mean(1), (np.arange(n) / (n - 1) * x).mean(1)
    escala = (2 * b1 - b0) / np.log(2)
    return b0 - 0.5772157 * escala, escala

def nivel(par, rp):
    return par[0][:, None] - par[1][:, None] * np.log(-np.log(1 - 1 / np.atleast_1d(rp)))

def periodo(par, valor):
    return 1 / (1 - np.exp(-np.exp(-(valor - par[0]) / par[1])))

# Comprobación del ajuste con una muestra grande de parámetros conocidos
rng = np.random.default_rng(321)
m, e = gumbel(rng.gumbel(30, 7, 200_000)); assert abs(m[0] - 30) < 0.1 and abs(e[0] - 7) < 0.1

filas = []
for modelo, g in d.groupby("modelo"):
    h = g.loc[g.escenario == "historical", "rx1day"].to_numpy()
    for clave, nombre in FUTUROS.items():
        f = g.loc[g.escenario == clave, "rx1day"].to_numpy()
        ph, pf = gumbel(h), gumbel(f)
        bh = gumbel(rng.choice(h, (2000, 30))); bf = gumbel(rng.choice(f, (2000, 30)))
        razon, rb = (nivel(pf, RP) / nivel(ph, RP))[0], nivel(bf, RP) / nivel(bh, RP)
        for i, rp in enumerate(RP):
            filas.append(dict(modelo=modelo, escenario=nombre, rp=rp, hist_mm=nivel(ph, rp)[0, 0], factor=razon[i],
                              li=np.quantile(rb[:, i], .05), ls=np.quantile(rb[:, i], .95),
                              rp_futuro=periodo(pf, nivel(ph, rp)[0, 0])[0]))
r = pd.DataFrame(filas)

r[r.rp.isin([10, 100])].pivot_table(index=["escenario", "modelo"], columns="rp", values="factor").round(2)
''')

md(r'''
## 4. Resultados

La figura muestra el factor de cambio de la lluvia máxima diaria. El punto es el valor de cada modelo; la línea, el intervalo de 90 % por muestreo. A la derecha de 1, la lluvia extrema aumenta.
''')

code(r'''
COLOR = {"SSP2-4.5": "#2a78d6", "SSP3-7.0": "#eb6834"}; MARCA = {"SSP2-4.5": "o", "SSP3-7.0": "s"}
modelos = sorted(r.modelo.unique())
fig, axs = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True, sharex=True, dpi=120)
for ax, rp in zip(axs, [10, 100]):
    ax.axvline(1, color="#8a8a86", lw=1)
    for esc, dy in (("SSP2-4.5", -0.13), ("SSP3-7.0", 0.13)):
        s = r[(r.rp == rp) & (r.escenario == esc)].set_index("modelo").loc[modelos]
        y = np.arange(len(modelos)) + dy
        ax.hlines(y, s.li, s.ls, color=COLOR[esc], lw=2)
        ax.plot(s.factor, y, MARCA[esc], color=COLOR[esc], ms=8, mec="white", mew=1.5, label=esc)
    ax.set_title(f"Periodo de retorno: {rp} años", loc="left", fontsize=10)
    ax.set_yticks(range(len(modelos)), modelos); ax.tick_params(length=0)
    ax.set_xlabel("Factor de cambio (2041–2070 / 1985–2014)")
    ax.grid(axis="x", color="#e6e6e3", lw=0.8); ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    for lado in ("top", "right", "left"): ax.spines[lado].set_visible(False)
axs[0].invert_yaxis()
fig.legend(*axs[0].get_legend_handles_labels(), loc="upper right", ncol=2, frameon=False, fontsize=9)
fig.tight_layout(rect=(0, 0, 1, 0.93)); plt.show()
''')

code(r'''
t = r[r.rp == 100].copy()
t["intervalo incluye 1"] = np.where((t.li < 1) & (t.ls > 1), "sí", "no")
t["factor (90 %)"] = [f"{a:.2f} ({b:.2f} a {c:.2f})".replace(".", ",") for a, b, c in zip(t.factor, t.li, t.ls)]
t["histórico, 100 años (mm)"] = t.hist_mm.round(0).astype(int)
t["la de 100 años pasa a ocurrir cada (años)"] = t.rp_futuro.round(0).astype(int)
t[["escenario", "modelo", "histórico, 100 años (mm)", "factor (90 %)", "intervalo incluye 1",
   "la de 100 años pasa a ocurrir cada (años)"]].sort_values(["escenario", "modelo"]).reset_index(drop=True)
''')

code(r'''
# Resumen que usa la interpretación
for rp in (10, 100):
    s = r[r.rp == rp]
    print(f"RP {rp}: factor {s.factor.min():.2f} a {s.factor.max():.2f}, mediana {s.factor.median():.2f}; "
          f"aumenta en {(s.factor > 1).sum()} de {len(s)}; intervalo sin el 1 en {((s.li > 1) | (s.ls < 1)).sum()}")
c = d.groupby(["modelo", "escenario"])[["rx1day", "rx5day", "total", "r20mm"]].mean().unstack("escenario")
for v in ("rx1day", "rx5day", "total", "r20mm"):
    q = c[v][list(FUTUROS)].div(c[v]["historical"], axis=0).to_numpy()
    print(f"{v}: media futura / histórica de {q.min():.2f} a {q.max():.2f}; aumenta en {(q > 1).sum()} de {q.size}")
''')

md(r'''
## 5. Interpretación

1. **La dirección más probable es un aumento, pero no es segura.** El máximo diario medio crece en los diez casos (2 a 17 %). Para el periodo de retorno de 100 años, el factor va de **0,92 a 1,42** y aumenta en siete de diez.
2. **En seis de los diez casos el intervalo de muestreo incluye el 1** para 100 años. Con 30 años de datos no se distingue ese cambio de la variabilidad. Coincide con la **baja confianza** que da el IPCC a la lluvia extrema en el noroccidente de Suramérica {cite:p}`ranasinghe2021climate`.
3. **El modelo pesa más que el escenario.** Para 100 años, los modelos difieren entre sí hasta 0,44 dentro de un mismo escenario. Los cinco dan un factor menor con SSP3-7.0 que con SSP2-4.5, aunque el primero supone más emisiones: elegir el escenario «más alto» no equivale a elegir el peor caso de lluvia.
4. **La frecuencia es más sensible que la magnitud.** La lluvia que hoy ocurre cada 100 años pasaría a ocurrir cada 9 años en un caso y cada 280 en otro. Un promedio de esos valores no describiría ningún futuro posible.
5. **Los días de 20 mm o más aumentan en todos los casos** (17 a 57 %). Es la señal más consistente, y la que importa para el drenaje y los encharcamientos frecuentes.
6. **La lluvia anual sube en nueve de diez casos, y el IDEAM proyecta reducciones en el Caribe** para mitad de siglo con SSP3-7.0 {cite:p}`ideam2024escenarios`. La diferencia puede venir de usar cinco modelos sin ponderar frente a 25 ponderados, o del periodo. Queda por resolver, y es una razón más para no tomar este piloto como resultado.

### Cómo usar el factor en una ciudad

Se parte de la curva IDF **oficial** de la estación, no de los milímetros del modelo:

$$ I_{futura}(d, T) = I_{IDEAM}(d, T) \times F(T) $$

Con estos resultados no se escoge un factor único. Se prueba la obra o la medida con al menos tres: **1,0** (sin cambio), **1,15** (la mediana) y **1,4** (el extremo), y se mira en cuál deja de servir ([](../05_sintesis/54_medidas_adaptacion.md)). Usar esos tres valores es criterio de método, y solo vale como ejemplo para esta celda.

```{caution}
El factor se calculó con lluvia **diaria**. Aplicarlo a duraciones de minutos u horas, que son las que inundan una ciudad, es un supuesto fuerte: la lluvia corta puede cambiar de otra forma, y estos datos no permiten comprobarlo.
```

## 6. Limitaciones

- **Una celda de 25 km.** El valor de 100 años del modelo (49 a 62 mm en un día) es un promedio de área y no se compara con el de una estación.
- **Cinco modelos de 25**, sin evaluar su desempeño en el Caribe.
- **Gumbel** supone una cola determinada. Con otra distribución, los valores de 100 años cambian más que los de 10.
- **Estacionariedad dentro de cada periodo** de 30 años.
- **Reducción de escala.** NEX-GDDP ya corrige el sesgo por su cuenta, y esa corrección puede alterar la señal de los extremos.
- **Sin contraste con estaciones.** Falta comparar el periodo histórico con la estación del IDEAM en Montería.

## 7. Reproducir

El cuaderno necesita `numpy`, `pandas` y `matplotlib`, y corre en Colab. Los índices están en `scripts/cuadernos/indices_lluvia_monteria.csv`. Para otra ciudad se descarga `pr` de NEX-GDDP-CMIP6 en su celda, se convierte de kg m⁻² s⁻¹ a mm por día (× 86 400) y se calculan los mismos cuatro índices por año.
''')
