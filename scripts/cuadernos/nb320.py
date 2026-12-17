"""Fuente del cuaderno «Sequía en Montería: SPI y SPEI» (book/03_amenazas/320_sequia_monteria.ipynb)."""
CELLS = []
def md(t): CELLS.append(("md", t.strip("\n")))
def code(t): CELLS.append(("code", t.strip("\n")))

md(r'''
# Sequía meteorológica en Montería: SPI y SPEI con `climate-indices`

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mromerot/teoria-riesgos/blob/main/book/03_amenazas/320_sequia_monteria.ipynb)

```{warning}
**Piloto.** Este cuaderno prueba una herramienta y un flujo; no es una evaluación de amenaza de sequía de Montería. Usa datos en malla, no estaciones del IDEAM, y la interpretación está por revisar.
```

```{note}
**Declaración de uso de IA.** El código y el texto de este cuaderno se redactaron con la asistencia de Claude (Anthropic, modelo Opus 5.5): estructura, funciones y borrador de la interpretación. Las fuentes se verificaron contra sus páginas y contra Crossref, y el cuaderno se ejecutó de principio a fin. Las figuras y las cifras salen del código, no de la IA. La persona autora responde por el contenido.
```

## 1. Contexto y objetivo

El capítulo [](308_sequia.md) dice que no hay un índice universal de sequía y que, cerca del ecuador, un índice que solo use la lluvia puede quedarse corto {cite:p}`ungrd2019atlas,cerpareyes2022adjustment`. Este piloto calcula los dos índices más usados para la sequía meteorológica en **Montería** (Córdoba), en el valle bajo del río Sinú:

- el **índice estandarizado de precipitación (SPI)**, que solo usa la lluvia {cite:p}`mckee1993spi`;
- el **índice estandarizado de precipitación y evapotranspiración (SPEI)**, que usa el balance entre la lluvia y la evapotranspiración potencial {cite:p}`vicenteserrano2010spei`.

Los dos se calculan con la biblioteca abierta `climate-indices` {cite:p}`adams2026climateindices`. Las preguntas son:

1. ¿Cómo es el ciclo anual de la lluvia y de la evapotranspiración potencial en Montería?
2. ¿Qué sequías muestra el SPI desde 1981 hasta 2026, a 3 y a 12 meses?
3. ¿Cambia el diagnóstico si se usa el SPEI en lugar del SPI?
4. ¿Coinciden las sequías con El Niño?
5. ¿Cuánto depende el resultado de la fuente de datos (CHIRPS frente a TerraClimate)?

Las sequías del río Sinú medidas con caudales y con el SPI ya se han estudiado, incluido el efecto del embalse de Urrá {cite:p}`villalbabarrios2024assessing,villalbabarrios2026analysis`. Este cuaderno se queda en la sequía meteorológica, que no depende de la regulación del río.
''')

md(r'''
## 2. Datos de entrada

| Dato | Fuente y enlace | Formato y resolución | Licencia | Límites |
|---|---|---|---|---|
| Precipitación mensual (1981–2026) | CHIRPS v2.0 {cite:p}`funk2015chirps`, servida por la biblioteca de datos del IRI: [iridl.ldeo.columbia.edu/SOURCES/.UCSB/.CHIRPS/.v2p0/.monthly/.global](https://iridl.ldeo.columbia.edu/SOURCES/.UCSB/.CHIRPS/.v2p0/.monthly/.global/) | NetCDF, 0,05° (unos 5,5 km), mensual desde enero de 1981; `precipitation` en mm por mes | Dominio público (CHC, UCSB) | Combina satélite infrarrojo con estaciones; la parte reciente usa menos estaciones y puede revisarse |
| Precipitación y evapotranspiración potencial mensuales (1958–2021) | TerraClimate {cite:p}`abatzoglou2018terraclimate`, copia Zarr del Planetary Computer: [planetarycomputer.microsoft.com/dataset/terraclimate](https://planetarycomputer.microsoft.com/dataset/terraclimate) | Malla de 1/24° (unos 4 km), mensual; `ppt` y `pet` en mm por mes. La `pet` es de referencia, por Penman-Monteith | CC0 1.0 | Interpola normales con anomalías de reanálisis; la copia del Planetary Computer termina en diciembre de 2021 |
| Índice Oceánico de El Niño (ONI) | NOAA CPC {cite:p}`noaa2026oni`: [oni.ascii.txt](https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt) | Texto, trimestres móviles desde 1950, °C | Dominio público | El archivo se actualiza cada mes |

**Área de análisis.** Un recuadro de 0,40° × 0,35° (unos 44 × 38 km) alrededor de la cabecera de Montería (8,55–8,95° N, 75,70–76,05° O). Cubre la ciudad y su entorno rural inmediato, no el límite del municipio. Cada índice se calcula sobre la **media del recuadro**, es decir, una sola serie mensual por fuente.

Los datos descargados quedan en `datos/` (caché, no se versiona).
''')

md(r'''
## 3. Metodología

### 3.1 Entorno y parámetros

La **normal** de calibración es 1991–2020, como recomienda la OMM {cite:p}`wmo2017normals`. El SPI usa la distribución gamma, la de McKee et al. (1993); el SPEI usa la Pearson III, que es la opción de `climate-indices` (Vicente-Serrano et al. usaron la log-logística: ver limitaciones). Se cuenta una **sequía** cuando el índice baja de −1 durante al menos tres meses seguidos, el umbral convencional de sequía moderada {cite:p}`mckee1993spi`.
''')

code(r'''
import sys, warnings
if "google.colab" in sys.modules:   # en Colab hay que instalar la biblioteca y el lector del Zarr
    %pip install -q "climate-indices==3.4.0" adlfs zarr

import logging, os
os.environ["CLIMATE_INDICES_LOG_LEVEL"] = "ERROR"   # la biblioteca registra cada cálculo en stderr; aquí solo errores
from pathlib import Path
import numpy as np
import pandas as pd
import requests
import xarray as xr
import matplotlib.pyplot as plt
from IPython.display import Markdown, display
import climate_indices
from climate_indices import spi, spei, configure_logging
from climate_indices.runs import identify_runs
from climate_indices.vocabulary import Distribution, Periodicity

configure_logging(log_level="ERROR")
for nombre in ("climate_indices", "azure"):              # azure: el lector del Zarr registra cada petición HTTP
    logging.getLogger(nombre).setLevel(logging.ERROR)
warnings.filterwarnings("ignore", category=RuntimeWarning)

# ----------------------------- parámetros (editables) -----------------------------
LUGAR = "Montería"
LAT = (8.55, 8.95)                 # grados norte (sur, norte)
LON = (-76.05, -75.70)             # grados este (oeste, este)
NORMAL = (1991, 2020)              # periodo de calibración (OMM)
ESCALAS = (3, 12)                  # meses acumulados
UMBRAL = -1.0                      # sequía moderada o peor
DURACION_MINIMA = 3                # meses seguidos bajo el umbral
UMBRAL_ONI = 0.5                   # °C; El Niño (+) y La Niña (-), criterio de NOAA
DATOS = Path("datos"); DATOS.mkdir(exist_ok=True)

URL_CHIRPS = ("https://iridl.ldeo.columbia.edu/SOURCES/.UCSB/.CHIRPS/.v2p0/.monthly/.global/.precipitation/"
              f"X/({LON[0]})/({LON[1]})/RANGEEDGES/Y/({LAT[0]})/({LAT[1]})/RANGEEDGES/data.nc")
URL_ZARR = "az://cpdata/terraclimate.zarr"
URL_TOKEN = "https://planetarycomputer.microsoft.com/api/sas/v1/token/cpdataeuwest/cpdata"
URL_ONI = "https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt"

SECO, HUMEDO, GRIS = "#a0522d", "#0154a5", "#7f8c8d"
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": 0.25})
print("Python", sys.version.split()[0], "| climate-indices", climate_indices.__version__,
      "| xarray", xr.__version__, "| numpy", np.__version__)
''')

md(r'''
### 3.2 Funciones
''')

code(r'''
def descargar(url, destino):
    """Descarga `url` a `destino` solo si no existe (caché)."""
    if not destino.exists():
        r = requests.get(url, timeout=300); r.raise_for_status()
        destino.write_bytes(r.content)
    return destino

def serie_chirps():
    """Precipitación mensual media del recuadro según CHIRPS (mm por mes), indexada por mes."""
    archivo = descargar(URL_CHIRPS, DATOS / "chirps_monteria.nc")
    ds = xr.open_dataset(archivo, decode_times=False)
    # el IRI cuenta el tiempo en «meses desde 1960-01-01»; el valor x.5 es la mitad del mes
    meses = np.floor(ds["T"].values).astype(int)
    fechas = pd.to_datetime([f"{1960 + m // 12}-{m % 12 + 1:02d}-01" for m in meses])
    valores = ds["precipitation"].mean(dim=["X", "Y"]).values
    return pd.Series(valores, index=fechas, name="ppt_chirps").dropna()

def serie_terraclimate():
    """Precipitación y PET mensuales medias del recuadro según TerraClimate (mm por mes)."""
    archivo = DATOS / "terraclimate_monteria.nc"
    if not archivo.exists():
        token = requests.get(URL_TOKEN, timeout=30).json()["token"]
        ds = xr.open_zarr(URL_ZARR, storage_options={"account_name": "cpdataeuwest", "credential": token}, consolidated=True)
        # TerraClimate guarda la latitud de norte a sur: el corte va de mayor a menor
        sub = ds[["ppt", "pet"]].sel(lat=slice(LAT[1], LAT[0]), lon=slice(*LON)).load()
        for v in sub.data_vars: sub[v].attrs = {}
        sub.attrs = {}
        sub.to_netcdf(archivo)
    ds = xr.open_dataset(archivo)
    df = ds.mean(dim=["lat", "lon"]).to_dataframe()[["ppt", "pet"]]
    df.index = pd.to_datetime(df.index).to_period("M").to_timestamp()
    return df.rename(columns={"ppt": "ppt_tc", "pet": "pet_tc"})

def serie_oni():
    """ONI mensual (°C), indexado por el mes central del trimestre móvil."""
    texto = descargar(URL_ONI, DATOS / "oni.ascii.txt").read_text()
    centro = {"DJF": 1, "JFM": 2, "FMA": 3, "MAM": 4, "AMJ": 5, "MJJ": 6, "JJA": 7, "JAS": 8, "ASO": 9, "SON": 10, "OND": 11, "NDJ": 12}
    filas = [l.split() for l in texto.splitlines()[1:] if l.strip()]
    return pd.Series([float(f[3]) for f in filas],
                     index=pd.to_datetime([f"{f[1]}-{centro[f[0]]:02d}-01" for f in filas]), name="oni")

def indice(serie, escala, pet=None):
    """SPI (si `pet` es None) o SPEI de una serie mensual continua, calibrado en NORMAL."""
    comunes = dict(scale=escala, periodicity=Periodicity.monthly, data_start_year=serie.index[0].year,
                   calibration_year_initial=NORMAL[0], calibration_year_final=NORMAL[1])
    if pet is None:
        valores = spi(serie.values.astype(float), distribution=Distribution.gamma, **comunes)
    else:
        valores = spei(serie.values.astype(float), pet.values.astype(float), distribution=Distribution.pearson, **comunes)
    return pd.Series(valores, index=serie.index)

def eventos(s, nombre):
    """Tabla de sequías: rachas bajo UMBRAL de al menos DURACION_MINIMA meses."""
    r = identify_runs(s.values, threshold=UMBRAL, direction="below", min_duration=DURACION_MINIMA)
    return pd.DataFrame({
        "índice": nombre,
        "inicio": s.index[r.start_index].strftime("%Y-%m"),
        "fin": s.index[r.end_index].strftime("%Y-%m"),
        "meses": r.duration,
        "severidad": np.round(np.abs(r.magnitude), 1),     # suma de |índice| en la racha
        "pico": np.round(r.peak_value, 2),
        "mes del pico": s.index[r.peak_index].strftime("%Y-%m"),
    })
''')

md(r'''
### 3.3 Carga y control de calidad

El índice exige una serie mensual **continua** (sin meses faltantes) y que empiece en enero. Se comprueba antes de calcular.
''')

code(r'''
chirps = serie_chirps()
tc = serie_terraclimate()
oni = serie_oni()

# CHIRPS empieza en enero de 1981; se descarta el año final si está incompleto
ultimo_completo = chirps.index[-1] if chirps.index[-1].month == 12 else pd.Timestamp(f"{chirps.index[-1].year}-01-01")
for nombre, s in [("CHIRPS", chirps), ("TerraClimate", tc)]:
    assert s.index[0].month == 1, f"{nombre} no empieza en enero"
    assert (s.index.to_series().diff().dropna().dt.days.between(28, 31)).all(), f"{nombre} tiene meses faltantes"
    assert not s.isna().any().any(), f"{nombre} tiene valores faltantes"

resumen = pd.DataFrame({
    "fuente": ["CHIRPS", "TerraClimate"],
    "desde": [chirps.index[0].strftime("%Y-%m"), tc.index[0].strftime("%Y-%m")],
    "hasta": [chirps.index[-1].strftime("%Y-%m"), tc.index[-1].strftime("%Y-%m")],
    "meses": [len(chirps), len(tc)],
    "lluvia anual media 1991–2020 (mm)": [round(chirps["1991":"2020"].mean() * 12), round(tc["ppt_tc"]["1991":"2020"].mean() * 12)],
    "meses con lluvia cero": [int((chirps == 0).sum()), int((tc["ppt_tc"] == 0).sum())],
})
print("ONI hasta", oni.index[-1].strftime("%Y-%m"))
resumen
''')

md(r'''
Ningún mes tiene lluvia cero en la media del recuadro, así que el tratamiento de los ceros del SPI (el problema del arroyo Pechelín, {cite:p}`cerpareyes2022adjustment`) no afecta este caso. Sí afectaría un análisis por píxel o con una estación en la Costa Caribe más seca.

## 4. Resultados

### 4.1 Ciclo anual de la lluvia y de la evapotranspiración potencial
''')

code(r'''
normal = tc["1991":"2020"].groupby(tc["1991":"2020"].index.month).mean()
normal["ppt_chirps"] = chirps["1991":"2020"].groupby(chirps["1991":"2020"].index.month).mean()
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]

fig, ax = plt.subplots(figsize=(8, 3.8))
x = np.arange(12)
ax.bar(x - 0.2, normal["ppt_chirps"], 0.4, color=HUMEDO, label="Lluvia, CHIRPS")
ax.bar(x + 0.2, normal["ppt_tc"], 0.4, color=HUMEDO, alpha=0.45, label="Lluvia, TerraClimate")
ax.plot(x, normal["pet_tc"], color=SECO, marker="o", lw=2, label="Evapotranspiración potencial, TerraClimate")
ax.set_xticks(x, meses); ax.set_ylabel("mm por mes")
ax.set_title(f"{LUGAR}: normal 1991–2020")
ax.legend(frameon=False, fontsize=8, loc="upper left")
plt.tight_layout(); plt.show()

deficit = normal["ppt_tc"] - normal["pet_tc"]
display(Markdown(
    f"Lluvia anual (1991–2020): **{normal['ppt_chirps'].sum():.0f} mm** según CHIRPS y **{normal['ppt_tc'].sum():.0f} mm** según TerraClimate. "
    f"Evapotranspiración potencial anual: **{normal['pet_tc'].sum():.0f} mm**. "
    f"Meses en que la evapotranspiración potencial supera a la lluvia (TerraClimate): **{', '.join(m for m, d in zip(meses, deficit) if d < 0)}**."))
''')

md(r'''
### 4.2 SPI de 1981 a hoy (CHIRPS)

El SPI-3 sigue las temporadas de lluvia; el SPI-12 resume el año hidrológico y se relaciona mejor con caudales y embalses. Valores bajo −1 son sequía moderada; bajo −1,5, severa; bajo −2, extrema {cite:p}`mckee1993spi`.
''')

code(r'''
spi_ch = {k: indice(chirps, k) for k in ESCALAS}

fig, axs = plt.subplots(len(ESCALAS), 1, figsize=(9, 5.2), sharex=True)
for ax, k in zip(axs, ESCALAS):
    s = spi_ch[k]
    ax.bar(s.index, s.where(s > 0, 0), width=31, color=HUMEDO, linewidth=0)
    ax.bar(s.index, s.where(s < 0, 0), width=31, color=SECO, linewidth=0)
    for u in (-1, -1.5, -2): ax.axhline(u, color=GRIS, lw=0.6, ls="--")
    ax.set_ylabel(f"SPI-{k}"); ax.set_ylim(-3.2, 3.2)
axs[0].set_title(f"{LUGAR}: SPI con CHIRPS (calibrado en {NORMAL[0]}–{NORMAL[1]})")
plt.tight_layout(); plt.show()

tabla_spi = eventos(spi_ch[12], "SPI-12 (CHIRPS)")
tabla_spi.sort_values("severidad", ascending=False).reset_index(drop=True)
''')

md(r'''
La tabla lista las sequías del SPI-12, ordenadas por **severidad** (la suma del déficit del índice durante la racha).

### 4.3 SPI frente a SPEI (TerraClimate, 1958–2021)

El SPEI usa la diferencia mensual entre la lluvia y la evapotranspiración potencial, de modo que un año más cálido o más seco en el aire aumenta la sequía aunque llueva lo mismo. Para compararlos sin mezclar fuentes, los dos se calculan con TerraClimate.
''')

code(r'''
spi_tc = {k: indice(tc["ppt_tc"], k) for k in ESCALAS}
spei_tc = {k: indice(tc["ppt_tc"], k, pet=tc["pet_tc"]) for k in ESCALAS}

fig, ax = plt.subplots(figsize=(9, 3.4))
ax.plot(spi_tc[12].index, spi_tc[12], color=HUMEDO, lw=1, label="SPI-12")
ax.plot(spei_tc[12].index, spei_tc[12], color=SECO, lw=1, label="SPEI-12")
ax.axhline(UMBRAL, color=GRIS, lw=0.6, ls="--")
ax.set_ylabel("índice"); ax.legend(frameon=False, fontsize=8, ncol=2)
ax.set_title(f"{LUGAR}: SPI-12 y SPEI-12 con TerraClimate")
plt.tight_layout(); plt.show()

filas = []
for k in ESCALAS:
    a, b = spi_tc[k].dropna(), spei_tc[k].dropna()
    a, b = a.align(b, join="inner")
    filas.append({"escala": f"{k} meses", "correlación SPI–SPEI": round(a.corr(b), 2),
                  "% meses SPI < −1": round(100 * (a < UMBRAL).mean(), 1),
                  "% meses SPEI < −1": round(100 * (b < UMBRAL).mean(), 1),
                  "% meses SPEI < −1 (1958–1989)": round(100 * (b[:"1989"] < UMBRAL).mean(), 1),
                  "% meses SPEI < −1 (1990–2021)": round(100 * (b["1990":] < UMBRAL).mean(), 1)})
comparacion = pd.DataFrame(filas); comparacion
''')

code(r'''
# tendencia de la evapotranspiración potencial anual (mm por década), por mínimos cuadrados
anual = tc.resample("YS").sum()
pend_pet = np.polyfit(anual.index.year, anual["pet_tc"], 1)[0] * 10
pend_ppt = np.polyfit(anual.index.year, anual["ppt_tc"], 1)[0] * 10
display(Markdown(f"Tendencia lineal 1958–2021 (TerraClimate): evapotranspiración potencial **{pend_pet:+.0f} mm por década**; "
                 f"lluvia **{pend_ppt:+.0f} mm por década**. Es una regresión descriptiva, sin prueba de significancia."))
pd.concat([eventos(spi_tc[12], "SPI-12 (TerraClimate)"), eventos(spei_tc[12], "SPEI-12 (TerraClimate)")]) \
  .sort_values(["inicio"]).reset_index(drop=True)
''')

md(r'''
### 4.4 Sequía y El Niño

Se clasifica cada mes por la fase del ONI (El Niño si ≥ 0,5 °C; La Niña si ≤ −0,5 °C; neutral en otro caso). Es una clasificación simple: NOAA además exige cinco trimestres seguidos para declarar un episodio.
''')

code(r'''
df = pd.DataFrame({"spi3": spi_ch[3], "spi12": spi_ch[12], "oni": oni}).dropna()
df["fase"] = np.select([df.oni >= UMBRAL_ONI, df.oni <= -UMBRAL_ONI], ["El Niño", "La Niña"], "Neutral")
tabla_fase = (df.groupby("fase")
                .agg(meses=("spi3", "size"), spi3_medio=("spi3", "mean"),
                     pct_spi3_sequia=("spi3", lambda s: 100 * (s < UMBRAL).mean()))
                .reindex(["El Niño", "Neutral", "La Niña"]).round(2))

# correlación del SPI-3 con el ONI adelantado 0 a 6 meses
retardos = pd.Series({r: df["spi3"].corr(df["oni"].shift(r)) for r in range(0, 7)}, name="corr").round(2)
display(Markdown("**SPI-3 (CHIRPS) por fase del ONI, 1981 en adelante**"))
display(tabla_fase)
display(Markdown("Correlación de Pearson entre el SPI-3 y el ONI de *k* meses antes: " +
                 "; ".join(f"k = {k}: {v:+.2f}".replace(".", ",") for k, v in retardos.items()) + "."))
''')

md(r'''
### 4.5 ¿Depende el resultado de la fuente?

En el periodo común (1981–2021) se compara el SPI calculado con CHIRPS y con TerraClimate. Si los dos datos describen la misma lluvia, las series deberían ir juntas y marcar las mismas sequías.
''')

code(r'''
filas = []
for k in ESCALAS:
    a, b = spi_ch[k]["1981":"2021"].align(spi_tc[k]["1981":"2021"], join="inner")
    ok = a.notna() & b.notna(); a, b = a[ok], b[ok]
    sa, sb = a < UMBRAL, b < UMBRAL
    filas.append({"escala": f"{k} meses", "correlación": round(a.corr(b), 2),
                  "meses en sequía en ambas": int((sa & sb).sum()),
                  "solo CHIRPS": int((sa & ~sb).sum()), "solo TerraClimate": int((~sa & sb).sum()),
                  "acuerdo en meses de sequía (%)": round(100 * (sa & sb).sum() / max((sa | sb).sum(), 1), 1)})
pd.DataFrame(filas)
''')

md(r'''
## 5. Interpretación

Con los datos descargados el 16 de diciembre de 2026, el cuaderno da seis resultados.

1. **Ciclo anual.** Montería tiene una estación seca de diciembre a abril, en la que la evapotranspiración potencial supera a la lluvia, y una temporada húmeda de mayo a noviembre. En el año, la evapotranspiración potencial (unos 1 500 mm) es parecida a la lluvia (1 350 a 1 500 mm según la fuente), de modo que un déficit moderado de lluvia basta para un balance hídrico negativo.
2. **Sequías desde 1981.** Con CHIRPS, la sequía más larga y severa del SPI-12 va de octubre de 2013 a mayo de 2016 (32 meses, pico de −2,8 en septiembre de 2015). Le siguen 2002–2003, 2023–2024, 1992 y 2019. La de 2014–2016 coincide con el periodo de déficit de lluvias en el Caribe que el Atlas describe {cite:p}`ungrd2019atlas`. El Niño de 1997–1998, uno de los más fuertes del registro, solo deja una sequía de seis meses que apenas llega a severa (−1,5).
3. **SPI frente a SPEI.** Con la misma fuente, los dos índices van casi juntos (correlación de 0,96 a 3 meses y de 0,99 a 12 meses) y marcan los mismos eventos. La diferencia está en 2019–2021: el SPEI-12 muestra una sequía de 21 meses con pico de −2,4, más larga y severa que la del SPI-12 (15 meses, −1,9). Esto es lo que se espera del SPEI cuando la demanda de evaporación pesa {cite:p}`vicenteserrano2010spei`. La proporción de meses con SPEI-12 bajo −1 pasa de 4 % en 1958–1989 a 16 % en 1990–2021, pero la tendencia de la evapotranspiración potencial es pequeña (unos +5 mm por década): el aumento lo explican sobre todo dos eventos largos, 2014–2016 y 2019–2021, no una deriva lenta. Con 64 años no se puede separar esa señal de la variabilidad.
4. **La sequía en curso (2026).** El SPI-3 está bajo −2 desde junio de 2026 y llegó a −3,1 en agosto: la temporada de lluvias de mayo a septiembre fue mucho más seca que la normal, mientras el ONI subía hasta 2,7 °C en el trimestre septiembre–noviembre, uno de los valores más altos de la serie. El SPI-12 apenas pasó de −1 en agosto y septiembre, por eso aún no figura en la tabla de eventos (exige tres meses). Los últimos meses de CHIRPS son los que menos estaciones tienen y pueden revisarse; conviene recalcular el cuaderno en los próximos meses.
5. **El Niño.** Un tercio de los meses con El Niño tienen SPI-3 bajo −1, frente a menos de uno de cada diez en meses neutrales o con La Niña. La correlación con el ONI es moderada (−0,38) y se mantiene con uno o dos meses de adelanto, lo que da algo de margen para la alerta temprana. Coincide con la asociación entre El Niño y sequía que reportan el Atlas y la literatura del país {cite:p}`ungrd2019atlas,poveda2011hydroclimatic`. Pero El Niño no basta: la mayoría de sus meses no son secos, y la sequía de 2013–2016 empezó con el ONI neutral, casi dos años antes de El Niño de 2015–2016.
6. **Fuente de datos.** Es el resultado más importante del piloto: CHIRPS y TerraClimate **no coinciden** bien en Montería. El SPI-3 de las dos fuentes tiene una correlación de 0,51 y solo acuerdan en uno de cada cinco meses de sequía; a 12 meses, la correlación es 0,63 y el acuerdo, menos de un tercio. Las dos detectan 2014–2016, pero difieren en el resto. Antes de usar cualquiera de las dos para una evaluación de amenaza, hay que contrastarlas con las estaciones del IDEAM.

**Qué sirve de la herramienta.** `climate-indices` calculó SPI y SPEI con unas pocas líneas, con la distribución y el periodo de calibración explícitos, y trae la detección de rachas que usa la tabla de eventos. Sirve para el libro y para las ciudades. El límite no es la biblioteca sino los datos de entrada.

## 6. Limitaciones

- **Datos en malla, no estaciones.** CHIRPS y TerraClimate dependen de las estaciones que asimilan, que en Córdoba son pocas. El paso siguiente es comparar con las series del IDEAM del aeropuerto Los Garzones, que ya usa el cuaderno de calor de Montería.
- **Un recuadro, no el municipio.** La media del recuadro suaviza la variación espacial; el municipio (unos 3 100 km²) es más grande que el recuadro.
- **Distribución del SPEI.** Se usó Pearson III; con la log-logística original las cifras de los extremos pueden cambiar. `climate-indices` ofrece diagnósticos de ajuste (`fit_diagnostics`) que este piloto no revisa.
- **Periodo corto del SPEI.** TerraClimate en el Planetary Computer termina en 2021, así que el SPEI no cubre El Niño de 2023–2024. Para extenderlo hace falta otra PET (por ejemplo, ERA5-Land o la de Hargreaves con temperaturas de CHIRTS).
- **Sequía meteorológica.** Ninguno de los dos índices mide la humedad del suelo, los caudales del Sinú ni la escasez en el acueducto; para eso están los tipos agrícola, hidrológico y socioeconómico del capítulo.

## 7. Reproducir

El cuaderno corre en Colab con el botón del inicio (instala `climate-indices` 3.4.0). En local, basta un entorno con `climate-indices`, `xarray`, `zarr`, `adlfs`, `netcdf4` y `matplotlib`. Para otra ciudad se cambian `LUGAR`, `LAT` y `LON` en la primera celda.
''')
