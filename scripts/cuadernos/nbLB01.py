"""Fuente del cuaderno «Clima departamental» (Línea base, book/recursos/linea_base/clima_departamental.ipynb)."""
CELLS = []
def md(t): CELLS.append(("md", t.strip("\n")))
def code(t): CELLS.append(("code", t.strip("\n")))

md(r'''
# Clima departamental: precipitación y temperatura medias anuales, y su variación con El Niño y La Niña

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mromerot/teoria-riesgos/blob/main/book/recursos/linea_base/clima_departamental.ipynb)

```{note}
**Declaración de uso de IA.** El código y el texto de este cuaderno se redactaron con la asistencia de Claude (Anthropic, modelo Sonnet 5.5): estructura del cuaderno, funciones de análisis y borrador de la interpretación. Las fuentes y las referencias se verificaron contra sus páginas y contra Crossref, y el cuaderno se ejecutó de principio a fin en un entorno limpio. Las figuras y las cifras salen del código, no de la IA. La persona autora responde por el contenido y debe revisar la interpretación antes de usarla en un estudio.
```

## 1. Contexto y objetivo

Una evaluación de riesgos por ciudad o departamento parte de una **línea base climática**: cuánto llueve, qué temperatura hay y cuánto varían de un año a otro. Sin esa referencia no se puede decir si un año fue seco, si una temporada de lluvias fue excepcional ni qué parte de la variación se debe al fenómeno ENSO (El Niño–Oscilación del Sur). La variabilidad interanual de la lluvia en Colombia está muy ligada al ENSO: en general, El Niño reduce la precipitación y La Niña la aumenta, con diferencias por región y por época del año {cite:p}`poveda2001seasonality,poveda2011hydroclimatic`.

Este cuaderno responde cinco preguntas para **un departamento de Colombia** (por defecto, Valle del Cauca; se cambia en una línea):

1. ¿Cuál es la precipitación anual y la temperatura media anual, y cómo se distribuyen en el territorio y en el año?
2. ¿Han cambiado a lo largo de 1958–2021?
3. ¿Cómo difieren la precipitación y la temperatura anuales en años de **El Niño**, de **La Niña** y **neutrales**?
4. ¿Cuán confiable es esa diferencia, dado el número de años disponibles?
5. ¿Es estable en el tiempo la señal de 2 a 7 años que se asocia con el ENSO, o aparece y desaparece por décadas?

El método es el de una climatología descriptiva con compuestos por fase ENSO. Se eligió porque es simple, transparente y repetible para cualquier departamento, y porque no exige modelos: solo datos observacionales y un índice oceánico. No evalúa amenaza ni riesgo; ofrece la referencia contra la cual medirlos (ver [](../../03_amenazas/308_sequia.md) y [](../../03_amenazas/305_inundacion.md)).
''')

md(r'''
## 2. Datos de entrada

| Dato | Fuente y enlace exacto | Formato y resolución | Licencia | Límites |
|---|---|---|---|---|
| Precipitación mensual, temperatura máxima y mínima mensuales | TerraClimate {cite:p}`abatzoglou2018terraclimate`, copia en Zarr del Planetary Computer: [`az://cpdata/terraclimate.zarr`](https://cpdataeuwest.blob.core.windows.net/cpdata/terraclimate.zarr); ficha en [planetarycomputer.microsoft.com/dataset/terraclimate](https://planetarycomputer.microsoft.com/dataset/terraclimate) | Malla de 1/24° (unos 4 km), mensual, enero de 1958 a diciembre de 2021. Variables `ppt` (mm por mes), `tmax` y `tmin` (°C). EPSG:4326 | CC0 1.0 | No es una observación: interpola normales climáticas (WorldClim) con anomalías de otros conjuntos; en zonas con pocas estaciones, como el Pacífico y las vertientes andinas, la incertidumbre es mayor. La copia del Planetary Computer termina en 2021 |
| Índice Oceánico de El Niño (ONI) | NOAA CPC {cite:p}`noaa2026oni`: [oni.ascii.txt](https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt) | Texto, una fila por trimestre móvil desde DJF 1950, en °C | Dominio público (NOAA) | El archivo crece cada mes. Se guarda una copia local (consultada el 21 de noviembre de 2026, con datos hasta el trimestre ASO 2026). Se usa completo para describir los eventos recientes; en las comparaciones con la lluvia y la temperatura solo hasta 2021, que es lo que cubre TerraClimate. NOAA recalcula las anomalías con normales móviles de 30 años |
| Límites departamentales | geoBoundaries {cite:p}`runfola2020geoboundaries`, versión fijada por commit: [geoBoundaries-COL-ADM1_simplified.geojson](https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/COL/ADM1/geoBoundaries-COL-ADM1_simplified.geojson) | GeoJSON, 33 unidades, geometría simplificada, EPSG:4326 | ODbL 1.0 (origen OpenStreetMap, 2017) | No es el límite oficial del DANE ni del IGAC; sirve para enmascarar una malla de 4 km, no para medir áreas ni linderos |
| Estaciones del IDEAM | {cite:t}`ideam2026catalogo`: [hp9r-jxuu en datos.gov.co](https://www.datos.gov.co/resource/hp9r-jxuu.json); acceso por API tomado del cuaderno de {cite:t}`ladino2025atmoscol` | JSON (catálogo con posición, categoría y estado) | CC BY-SA 4.0 | Es el catálogo, no las series. Las series abiertas de precipitación y temperatura del IDEAM son demasiado cortas para este análisis (véase la sección 5) |

Los datos se guardan en `datos/` junto al cuaderno, con rutas relativas. La descarga de TerraClimate para un departamento tarda unos minutos la primera vez y queda en caché.
''')

md(r'''
## 3. Metodología

### 3.1 Entorno y parámetros

Todo lo que se puede cambiar está en la primera celda de código. Las unidades son: precipitación en mm, temperatura en °C, coordenadas geográficas en grados (EPSG:4326). La **normal** es el periodo de referencia de 30 años que recomienda la OMM, 1991–2020 {cite:p}`wmo2017normals`.
''')

code(r'''
import io, json, re, sys, unicodedata
from pathlib import Path
import numpy as np
import pandas as pd
import requests
import xarray as xr
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy import stats
from shapely import contains_xy
from shapely.geometry import shape
from IPython.display import Markdown, display

# ----------------------------- parámetros (editables) -----------------------------
DEPARTAMENTO = "Valle del Cauca"   # nombre como en geoBoundaries (con o sin tildes y mayúsculas)
NORMAL = (1991, 2020)              # periodo de la normal climática (OMM)
PRIMER_ANIO, ULTIMO_ANIO = 1958, 2021   # cobertura de TerraClimate en el Planetary Computer
UMBRAL_ONI = 0.5                   # °C; umbral de NOAA para El Niño (+) y La Niña (-)
RACHA_MINIMA = 5                   # trimestres móviles consecutivos que exige NOAA
N_REMUESTREOS = 10_000             # remuestreos bootstrap para los intervalos de confianza
SEMILLA = 2026                     # semilla del generador aleatorio
DATOS = Path("datos"); DATOS.mkdir(exist_ok=True)

URL_LIMITES = "https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/COL/ADM1/geoBoundaries-COL-ADM1_simplified.geojson"
URL_ONI = "https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt"
URL_ZARR = "az://cpdata/terraclimate.zarr"
URL_TOKEN = "https://planetarycomputer.microsoft.com/api/sas/v1/token/cpdataeuwest/cpdata"
URL_CATALOGO = "https://www.datos.gov.co/resource/hp9r-jxuu.json"
URL_CATALOGO_META = "https://www.datos.gov.co/api/views/hp9r-jxuu"

AZUL, ROJO, GRIS = "#0154a5", "#c0392b", "#7f8c8d"
COLOR_FASE = {"El Niño": ROJO, "Neutral": GRIS, "La Niña": AZUL}
FASES = ["El Niño", "Neutral", "La Niña"]
MESES_ENSO = [7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6]      # el «año ENSO» va de julio a junio
NOMBRE_MES = {1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun", 7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic"}
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.25})

print("Python", sys.version.split()[0], "| xarray", xr.__version__, "| pandas", pd.__version__, "| numpy", np.__version__)
print("Departamento:", DEPARTAMENTO, "| normal", NORMAL)
''')

md(r'''
### 3.2 Funciones

Cada paso del análisis es una función con su documentación, para que se pueda aplicar a otro departamento o a otra variable sin reescribirlo. Las decisiones que no son obvias están en los comentarios y se explican después.
''')

code(r'''
def normalizar(texto):
    """Pasa a minúsculas y sin tildes, para cruzar nombres de departamentos entre fuentes."""
    t = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", t).strip().lower()

# geoBoundaries llama «Bogota Capital District» a Bogotá D.C.; el catálogo del IDEAM, «Bogotá»
ALIAS_LIMITES = {"bogota": "bogota capital district", "bogota d.c.": "bogota capital district"}

def descargar(url, destino, **kw):
    """Descarga `url` a `destino` solo si no existe (caché) y devuelve la ruta."""
    if not destino.exists():
        r = requests.get(url, timeout=180, **kw); r.raise_for_status()
        destino.write_bytes(r.content)
    return destino

def geometria_departamento(geojson, nombre):
    """Devuelve la geometría shapely (EPSG:4326) del departamento `nombre`."""
    clave = ALIAS_LIMITES.get(normalizar(nombre), normalizar(nombre))
    nombres = [f["properties"]["shapeName"] for f in geojson["features"]]
    for f in geojson["features"]:
        if normalizar(f["properties"]["shapeName"]) == clave:
            return shape(f["geometry"])
    raise ValueError(f"«{nombre}» no está en geoBoundaries. Opciones: {sorted(nombres)}")

def descargar_terraclimate(geom, nombre, margen=0.1):
    """Descarga ppt, tmax y tmin mensuales de TerraClimate para el rectángulo que envuelve a `geom`.

    Lee el Zarr público del Planetary Computer con un token de lectura anónimo y guarda el
    subconjunto en `datos/terraclimate_<nombre>.nc`. TerraClimate tiene la latitud en orden
    descendente, por eso el corte de latitud va de mayor a menor.
    """
    archivo = DATOS / f"terraclimate_{normalizar(nombre).replace(' ', '_')}.nc"
    if not archivo.exists():
        minx, miny, maxx, maxy = geom.bounds
        token = requests.get(URL_TOKEN, timeout=30).json()["token"]
        ds = xr.open_zarr(URL_ZARR, storage_options={"account_name": "cpdataeuwest", "credential": token}, consolidated=True)
        sub = ds[["ppt", "tmax", "tmin"]].sel(lat=slice(maxy + margen, miny - margen),
                                              lon=slice(minx - margen, maxx + margen),
                                              time=slice(f"{PRIMER_ANIO}-01-01", f"{ULTIMO_ANIO}-12-31")).load()
        # los atributos globales del Zarr traen caracteres que netCDF no acepta: se conservan solo los de cada variable
        sub.attrs = {"fuente": "TerraClimate (Abatzoglou et al., 2018) vía Planetary Computer", "licencia": "CC0-1.0"}
        tmp = archivo.with_suffix(".tmp")
        sub.to_netcdf(tmp); tmp.rename(archivo)   # escritura atómica: un fallo no deja un archivo a medias
    return xr.open_dataset(archivo).load()

def mascara_departamento(ds, geom):
    """Mascara booleana de las celdas cuyo centro cae dentro de `geom`."""
    lon2d, lat2d = np.meshgrid(ds["lon"].values, ds["lat"].values)
    return xr.DataArray(contains_xy(geom, lon2d, lat2d), coords={"lat": ds["lat"], "lon": ds["lon"]}, dims=("lat", "lon"))

def media_areal(da, mascara):
    """Media espacial dentro de la mascara, ponderada por cos(latitud) (área de la celda)."""
    return da.where(mascara).weighted(np.cos(np.deg2rad(da["lat"]))).mean(("lat", "lon"))

def leer_oni(texto):
    """Convierte el archivo oni.ascii.txt en una serie mensual indexada por el mes central del trimestre.

    El archivo usa `YR` para el año del mes central: DJF 1950 es dic. 1949 – feb. 1950, con centro en enero de 1950.
    """
    df = pd.read_csv(io.StringIO(texto), sep=r"\s+")
    centro = {"DJF": 1, "JFM": 2, "FMA": 3, "MAM": 4, "AMJ": 5, "MJJ": 6, "JJA": 7, "JAS": 8, "ASO": 9, "SON": 10, "OND": 11, "NDJ": 12}
    df["fecha"] = pd.to_datetime({"year": df["YR"], "month": df["SEAS"].map(centro), "day": 1})
    serie = df.set_index("fecha")["ANOM"].astype(float).sort_index()
    assert (serie.index.to_series().diff().dropna().dt.days.between(28, 31)).all(), "La serie del ONI no es mensual continua"
    return serie

def clasificar_oni(oni, umbral=UMBRAL_ONI, racha=RACHA_MINIMA):
    """Etiqueta cada trimestre como «El Niño», «La Niña» o «Neutral» con el criterio de NOAA.

    Un trimestre es El Niño (La Niña) si el ONI es ≥ +0.5 (≤ −0.5) y esa condición se mantiene
    al menos `racha` trimestres móviles consecutivos.
    """
    fase = pd.Series("Neutral", index=oni.index, dtype=object)
    for signo, nombre in ((1, "El Niño"), (-1, "La Niña")):
        cumple = (signo * oni.values >= umbral)
        i = 0
        while i < len(cumple):
            if cumple[i]:
                j = i
                while j < len(cumple) and cumple[j]:
                    j += 1
                if j - i >= racha:
                    fase.iloc[i:j] = nombre
                i = j
            else:
                i += 1
    return fase

def fase_por_anio_enso(oni, fase, primero, ultimo):
    """Fase de cada «año ENSO» (julio del año Y a junio del año Y+1), según el trimestre DJF de enero de Y+1.

    Los eventos alcanzan su máximo en diciembre–febrero, y en Colombia la señal en la lluvia llega con
    desfase. Por eso el año se corta en julio y se etiqueta con el DJF, y no con el año calendario.
    """
    filas = []
    for y in range(primero, ultimo + 1):
        f = pd.Timestamp(y + 1, 1, 1)
        filas.append({"ano_enso": y, "fase": fase[f], "oni_djf": oni[f]})
    return pd.DataFrame(filas).set_index("ano_enso")

def anio_enso(indice):
    """Año ENSO de cada mes: los meses de julio a diciembre cuentan para su propio año; enero a junio, para el anterior."""
    return indice.year - (indice.month < 7).astype(int)

def anomalias_mensuales(mensual):
    """Anomalías mensuales de precipitación (mm) y de temperatura (°C, sin tendencia lineal).

    Precipitación: valor − media de ese mes calendario. Temperatura: lo mismo, y además se resta la
    tendencia lineal de la serie, porque el calentamiento de fondo se confundiría con la señal ENSO
    (hay más años El Niño recientes que antiguos, o al revés).
    """
    a = mensual - mensual.groupby(mensual.index.month).transform("mean")
    t = (mensual.index.year + (mensual.index.month - 0.5) / 12).to_numpy()
    pendiente, intercepto = np.polyfit(t, a["tmean"].to_numpy(), 1)
    a["tmean"] = a["tmean"] - (pendiente * t + intercepto)
    return a, pendiente * 10   # °C por década

def ic_bootstrap(x, rng, n=N_REMUESTREOS, nivel=95):
    """Intervalo de confianza percentil de la media por remuestreo bootstrap."""
    x = np.asarray(x, dtype=float)
    medias = rng.choice(x, size=(n, len(x)), replace=True).mean(axis=1)
    return tuple(np.percentile(medias, [(100 - nivel) / 2, 100 - (100 - nivel) / 2]))

def resumen_por_fase(anual, columna, rng):
    """Por fase: n, media, intervalo bootstrap del 95 % y valor p de Mann-Whitney contra los años neutrales."""
    neutro = anual.loc[anual["fase"] == "Neutral", columna]
    filas = []
    for f in FASES:
        x = anual.loc[anual["fase"] == f, columna]
        lo, hi = ic_bootstrap(x, rng)
        p = np.nan if f == "Neutral" else stats.mannwhitneyu(x, neutro, alternative="two-sided").pvalue
        filas.append({"fase": f, "n": len(x), "media": x.mean(), "ic95_inf": lo, "ic95_sup": hi, "p_vs_neutral": p})
    return pd.DataFrame(filas).set_index("fase")

def dibujar_limite(ax, geom, **kw):
    """Dibuja el contorno de un polígono o multipolígono shapely."""
    kw = {"color": "k", "lw": 0.8, **kw}
    for g in getattr(geom, "geoms", [geom]):
        ax.plot(*g.exterior.xy, **kw)
        for hueco in g.interiors:
            ax.plot(*hueco.xy, **kw)

def mapa(ax, da, mascara, geom, cmap, vmin=None, vmax=None, titulo="", etiqueta="", fig=None, norm=None):
    """Mapa de una malla dentro del departamento, con barra de color y contorno."""
    im = ax.pcolormesh(da["lon"], da["lat"], da.where(mascara), cmap=cmap, vmin=None if norm else vmin, vmax=None if norm else vmax, norm=norm, shading="nearest")
    dibujar_limite(ax, geom)
    minx, miny, maxx, maxy = geom.bounds
    ax.set_xlim(minx - 0.05, maxx + 0.05); ax.set_ylim(miny - 0.05, maxy + 0.05)
    ax.set_aspect(1 / np.cos(np.deg2rad((miny + maxy) / 2)))
    ax.set_title(titulo, fontsize=10); ax.grid(False)
    ax.set_xlabel("Longitud (°)"); ax.set_ylabel("Latitud (°)")
    ax.xaxis.set_major_locator(mpl.ticker.MaxNLocator(4)); ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(6))
    cb = (fig or ax.figure).colorbar(im, ax=ax, shrink=0.8, pad=0.02); cb.set_label(etiqueta)
    return im

def fmt(x, d=0):
    """Número con coma decimal y espacio como separador de miles, para el texto en español."""
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")
''')

md(r'''
### 3.3 Límites y datos climáticos

Se toma el polígono del departamento y se descarga solo el rectángulo que lo envuelve. Luego se **enmascara**: una celda de 4 km cuenta si su centro cae dentro del polígono. La media departamental pondera cada celda por el coseno de su latitud (proporcional al área). La temperatura media se aproxima como el promedio de la máxima y la mínima mensuales, porque TerraClimate no publica la media.

Las verificaciones (`assert`) detienen el cuaderno si algo se sale de lo esperado: celdas vacías, meses faltantes o valores fuera de rango físico.
''')

code(r'''
limites = json.loads(descargar(URL_LIMITES, DATOS / "geoBoundaries-COL-ADM1_simplified.geojson").read_text(encoding="utf-8"))
geom = geometria_departamento(limites, DEPARTAMENTO)
tc = descargar_terraclimate(geom, DEPARTAMENTO)
tc["tmean"] = (tc["tmax"] + tc["tmin"]) / 2
tc["tmean"].attrs = {"units": "degC", "long_name": "temperatura media aproximada (tmax + tmin) / 2"}
mascara = mascara_departamento(tc, geom)

# ------------------------------- verificaciones -------------------------------
n_celdas = int(mascara.sum())
assert n_celdas > 0, "Ninguna celda de 4 km tiene su centro en el departamento; ¿es una isla pequeña?"
assert tc.sizes["time"] == (ULTIMO_ANIO - PRIMER_ANIO + 1) * 12, "Faltan meses en la serie"
assert float(tc["ppt"].min()) >= 0 and -5 < float(tc["tmean"].min()) and float(tc["tmean"].max()) < 40, "Valores fuera de rango físico"
print(f"{DEPARTAMENTO}: {n_celdas} celdas de 4 km ({mascara.sizes['lat']} × {mascara.sizes['lon']} en el rectángulo); "
      f"{tc.sizes['time']} meses de {tc.time.dt.year.min().item()} a {tc.time.dt.year.max().item()}")

# serie mensual del departamento (media areal)
mensual = pd.DataFrame({"ppt": media_areal(tc["ppt"], mascara).to_series(), "tmean": media_areal(tc["tmean"], mascara).to_series()})
mensual.index = pd.DatetimeIndex(mensual.index)
assert mensual.notna().all().all()
mensual.head(3)
''')

md(r'''
### 3.4 Años de El Niño, La Niña y neutrales

La fase se define con el ONI siguiendo el criterio operativo de NOAA: **El Niño** si la anomalía de temperatura superficial del mar en la región Niño 3.4 es de +0,5 °C o más durante al menos cinco trimestres móviles consecutivos, y **La Niña** si es de −0,5 °C o menos durante el mismo número de trimestres {cite:p}`noaa2026oni`. La definición de «El Niño» tiene matices que NOAA resuelve así por convención {cite:p}`trenberth1997definition`.

Para pasar de trimestres a años se usa el **año ENSO**, de julio a junio, etiquetado con la fase del trimestre diciembre–febrero (DJF), cuando los eventos suelen estar en su máximo. Un año calendario partiría un mismo evento en dos, porque la lluvia colombiana responde con desfase. La sección 6.5 mide cuánto cambia el resultado si se usa el año calendario.
''')

code(r'''
oni_txt = descargar(URL_ONI, DATOS / "oni.ascii.txt").read_text()
oni = leer_oni(oni_txt)
fase_oni = clasificar_oni(oni)
anios = fase_por_anio_enso(oni, fase_oni, PRIMER_ANIO, ULTIMO_ANIO - 1)   # el último año ENSO completo empieza en julio de 2020
print(f"ONI: {oni.index.min():%Y-%m} a {oni.index.max():%Y-%m} ({len(oni)} trimestres). Se usan los años ENSO {anios.index.min()}–{anios.index.max()+1}.")
print(anios["fase"].value_counts().reindex(FASES).to_string())

# ----------------- anomalías, año ENSO y tabla anual -----------------
m = mensual.copy()
m["ano_enso"] = anio_enso(m.index)
completos = m.groupby("ano_enso").size().loc[lambda s: s == 12].index
m = m[m["ano_enso"].isin(anios.index) & m["ano_enso"].isin(completos)]
assert sorted(m["ano_enso"].unique()) == list(anios.index), "Los años ENSO de la serie no coinciden con los del ONI"

anom, tendencia_decada = anomalias_mensuales(m[["ppt", "tmean"]])
anom["ano_enso"] = m["ano_enso"]
anual = pd.DataFrame({
    "ppt": m.groupby("ano_enso")["ppt"].sum(),            # mm por año ENSO
    "tmean": m.groupby("ano_enso")["tmean"].mean(),       # °C
    "ppt_anom_mm": anom.groupby("ano_enso")["ppt"].sum(),
    "t_anom": anom.groupby("ano_enso")["tmean"].mean(),   # °C, sin tendencia
}).join(anios)
anual["ppt_anom_pct"] = 100 * anual["ppt_anom_mm"] / anual["ppt"].mean()
rng = np.random.default_rng(SEMILLA)
tab_ppt = resumen_por_fase(anual, "ppt_anom_pct", rng)
tab_t = resumen_por_fase(anual, "t_anom", rng)
anual.head(3)
''')

md(r'''
### 3.5 Estaciones del IDEAM

Para saber cuán respaldada por observaciones está la zona se cuenta el catálogo de estaciones del IDEAM dentro del departamento, con el patrón de consulta del cuaderno de {cite:t}`ladino2025atmoscol`. En el conjunto que se descargó, los campos anidados `ubicaci_n.latitude` y `ubicaci_n.longitude` traen la latitud y la longitud **intercambiadas** (la «latitud» vale unos −72); el cuaderno de referencia las usa así. Por eso aquí se usan las columnas planas `latitud` y `longitud`, y una verificación confirma que caen dentro de Colombia. Además, el servicio devuelve **cada estación dos veces** (idénticas); se elimina el duplicado por `codigo` antes de contar.
''')

code(r'''
meta = requests.get(URL_CATALOGO_META, timeout=60).json()
actualizado = pd.to_datetime(meta["rowsUpdatedAt"], unit="s")
cat = pd.DataFrame(requests.get(URL_CATALOGO, params={"$limit": 50000}, timeout=120).json())
n_filas = len(cat)
cat = cat.drop_duplicates(subset="codigo")   # el servicio devuelve cada estación dos veces
cat[["latitud", "longitud", "altitud"]] = cat[["latitud", "longitud", "altitud"]].apply(pd.to_numeric, errors="coerce")
nested_lat = cat["ubicaci_n"].apply(lambda d: float(d["latitude"]) if isinstance(d, dict) else np.nan)
print(f"Catálogo IDEAM actualizado el {actualizado:%Y-%m-%d}: {n_filas} filas, {len(cat)} estaciones distintas. "
      f"Campo anidado «latitude» ≈ columna «longitud» en {np.isclose(nested_lat, cat['longitud']).mean():.0%} de las filas.")
assert cat["latitud"].between(-5, 14).mean() > 0.98 and cat["longitud"].between(-82, -66).mean() > 0.98, "Coordenadas fuera de Colombia"

est = cat[cat["departamento"].map(normalizar) == normalizar(DEPARTAMENTO)].copy()
est = est[est["latitud"].between(-5, 14) & est["longitud"].between(-82, -66)]
print(f"En {DEPARTAMENTO}: {len(est)} estaciones.")
display(pd.crosstab(est["categoria"], est["estado"], margins=True, margins_name="Total"))
''')

md(r'''
### 3.6 Análisis de ondículas (wavelet)

La comparación por fases promedia 64 años y supone que la relación con el ENSO es estable. Para comprobarlo se usa una **transformada de ondículas continua** de la anomalía mensual de lluvia: descompone la serie en periodos (de 6 meses a 16 años) y en el tiempo, de modo que se ve **cuándo** hay variabilidad en la banda del ENSO (2 a 7 años). El procedimiento sigue el cuaderno «Nino 3 SST Index» del Wavelet Cookbook de Project Pythia {cite:p}`schneck2024wavelet`, con la ondícula compleja de Morlet (ancho de banda 1,5, frecuencia central 1,0) de PyWavelets {cite:p}`lee2019pywavelets`, y la guía de {cite:t}`torrence1998practical`. Se añaden tres elementos que el cuaderno de referencia no trae y sin los cuales el escalograma no permite concluir:

1. **Significancia.** Se compara la potencia con la de 300 series de ruido rojo (AR(1)) que tienen la misma varianza y la misma autocorrelación a un mes que la serie real; se marca lo que supera el percentil 95. Un pico sin esta prueba puede ser solo la memoria de la serie.
2. **Cono de influencia.** Cerca de los bordes, la ondícula no cabe completa en la serie y la potencia no es confiable. El cono se calcula numéricamente: el tiempo que tarda en caer a e⁻² la potencia de un impulso en el borde, como en Torrence y Compo.
3. **Una serie de referencia.** Se hace el mismo análisis con el ONI, para ver si la potencia en la banda ENSO de la lluvia sube y baja cuando lo hace la del océano.

La serie se estandariza (media 0, desviación 1) y la potencia se divide por la escala para que los periodos largos no pesen más solo por su escala.
''')

code(r'''
import pywt
from importlib.metadata import version

ONDICULA = "cmor1.5-1.0"           # Morlet complejo: ancho de banda 1,5; frecuencia central 1,0
N_SUSTITUTOS = 300                 # series de ruido rojo para el umbral de significancia
BANDA_ENSO = (2.0, 7.0)            # años
PERIODOS = np.geomspace(6, 192, 56)   # meses (de 0,5 a 16 años)
print("PyWavelets", version("PyWavelets"))

def potencia_wavelet(x, periodos=PERIODOS, ondicula=ONDICULA):
    """Potencia wavelet de una serie mensual (matriz periodos × tiempo), dividida por la escala.

    `periodos` está en meses (paso de la serie = 1 mes). Con el método FFT, la serie se extiende con ceros en los bordes.
    """
    escalas = pywt.frequency2scale(ondicula, 1.0 / np.asarray(periodos))
    coef, _ = pywt.cwt(np.asarray(x, dtype=float), escalas, ondicula, method="fft")
    return np.abs(coef) ** 2 / escalas[:, None]

def cono_influencia(n, periodos=PERIODOS, ondicula=ONDICULA):
    """Meses desde cada borde en los que el efecto de borde es relevante (potencia de un impulso en el borde cae a e^-2)."""
    impulso = np.zeros(n); impulso[0] = 1.0
    p = potencia_wavelet(impulso, periodos, ondicula)
    return np.array([np.argmax(fila <= fila[0] * np.exp(-2)) if (fila <= fila[0] * np.exp(-2)).any() else n for fila in p])

def umbrales_ruido_rojo(x, rng, k=N_SUSTITUTOS, nivel=95):
    """Umbral de significancia contra ruido rojo AR(1) con la autocorrelación de `x`.

    Devuelve (alfa, umbral puntual por periodo, umbral del espectro global por periodo). El puntual es el percentil
    `nivel` de la potencia de las `k` series sustitutas en todos los instantes; el global, el del promedio temporal.
    """
    alfa = float(np.corrcoef(x[:-1], x[1:])[0, 1])
    n = len(x)
    sus = np.empty((k, n)); sus[:, 0] = rng.standard_normal(k)
    ruido = rng.standard_normal((k, n)) * np.sqrt(1 - alfa ** 2)
    for t in range(1, n):
        sus[:, t] = alfa * sus[:, t - 1] + ruido[:, t]
    p = np.stack([potencia_wavelet(s) for s in sus])           # k × periodos × tiempo
    return alfa, np.percentile(p, nivel, axis=(0, 2)), np.percentile(p.mean(axis=2), nivel, axis=0)

def analisis_wavelet(serie, rng):
    """Estandariza `serie` (pandas, mensual) y devuelve un diccionario con potencia, umbrales, cono y potencia en la banda ENSO."""
    x = ((serie - serie.mean()) / serie.std()).to_numpy()
    P = potencia_wavelet(x)
    alfa, umbral, umbral_glob = umbrales_ruido_rojo(x, rng)
    en_banda = (PERIODOS / 12 >= BANDA_ENSO[0]) & (PERIODOS / 12 <= BANDA_ENSO[1])
    coi = cono_influencia(len(x))
    pos = np.arange(len(x)); margen = coi[en_banda].max()      # solo se usan los meses donde TODA la banda queda fuera del cono
    valido = (pos >= margen) & (pos < len(x) - margen)
    banda = pd.Series(P[en_banda].mean(axis=0), index=serie.index)
    return {"P": P, "alfa": alfa, "umbral": umbral, "umbral_glob": umbral_glob, "global": P.mean(axis=1),
            "coi": coi, "banda": banda, "banda_valida": banda.where(valido), "en_banda": en_banda}
''')

md(r'''
## 4. Resultados e interpretación

### 4.1 Dónde está el departamento y qué estaciones lo observan
''')

code(r'''
fig, axs = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={"width_ratios": [1, 1.1]})
ax = axs[0]
for f in limites["features"]:
    dibujar_limite(ax, shape(f["geometry"]), color="#bbbbbb", lw=0.5)
dibujar_limite(ax, geom, color=ROJO, lw=1.6)
ax.set_aspect(1); ax.set_title(f"{DEPARTAMENTO} en Colombia"); ax.set_xlabel("Longitud (°)"); ax.set_ylabel("Latitud (°)"); ax.grid(False)

ax = axs[1]
colores = {"Activa": AZUL, "Suspendida": "#e08e0b", "En mantenimiento": "#8e44ad"}
dibujar_limite(ax, geom)
for estado, g in est.groupby("estado"):
    ax.scatter(g["longitud"], g["latitud"], s=14, color=colores.get(estado, GRIS), label=f"{estado} ({len(g)})", alpha=0.85, edgecolor="none")
minx, miny, maxx, maxy = geom.bounds
ax.set_xlim(minx - 0.05, maxx + 0.05); ax.set_ylim(miny - 0.05, maxy + 0.05)
ax.set_aspect(1 / np.cos(np.deg2rad((miny + maxy) / 2)))
ax.set_title("Estaciones del catálogo del IDEAM"); ax.set_xlabel("Longitud (°)"); ax.legend(fontsize=8, loc="best"); ax.grid(False)
fig.tight_layout(); plt.show()
''')

md(r'''
### 4.2 La normal 1991–2020: cuánto llueve y qué temperatura hay

Los mapas muestran la precipitación anual (suma de los 12 meses) y la temperatura media anual promediadas sobre 1991–2020. La temperatura sigue sobre todo la altitud; la precipitación depende además de la exposición a los vientos húmedos.
''')

code(r'''
sel = tc.sel(time=slice(f"{NORMAL[0]}-01-01", f"{NORMAL[1]}-12-31"))
ppt_anual_mapa = sel["ppt"].groupby("time.year").sum("time", min_count=12).mean("year")   # mm/año
t_anual_mapa = sel["tmean"].mean("time")                                                     # °C

fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.2))
mapa(axs[0], ppt_anual_mapa, mascara, geom, "YlGnBu", titulo=f"Precipitación anual, {NORMAL[0]}–{NORMAL[1]}", etiqueta="mm por año (escala de raíz cuadrada)", fig=fig,
     norm=mpl.colors.PowerNorm(0.5, vmin=float(np.nanmin(ppt_anual_mapa.where(mascara))), vmax=float(np.nanmax(ppt_anual_mapa.where(mascara)))))
mapa(axs[1], t_anual_mapa, mascara, geom, "YlOrRd", titulo=f"Temperatura media anual, {NORMAL[0]}–{NORMAL[1]}", etiqueta="°C", fig=fig)
fig.tight_layout(); plt.show()

normal = mensual.loc[str(NORMAL[0]):str(NORMAL[1])]
ppt_norm = normal["ppt"].groupby(normal.index.year).sum().mean()
t_norm = normal["tmean"].mean()
p_celda = ppt_anual_mapa.where(mascara).values[mascara.values]
t_celda = t_anual_mapa.where(mascara).values[mascara.values]
display(Markdown(
    f"**Resumen de la normal {NORMAL[0]}–{NORMAL[1]} para {DEPARTAMENTO}.** Precipitación anual media del departamento: **{fmt(ppt_norm)} mm**; "
    f"entre celdas va de {fmt(np.nanmin(p_celda))} a {fmt(np.nanmax(p_celda))} mm (percentiles 10 y 90: {fmt(np.nanpercentile(p_celda,10))} y {fmt(np.nanpercentile(p_celda,90))} mm). "
    f"Temperatura media anual: **{fmt(t_norm,1)} °C**; entre celdas va de {fmt(np.nanmin(t_celda),1)} a {fmt(np.nanmax(t_celda),1)} °C."))
''')

md(r'''
### 4.3 El ciclo anual

El gráfico muestra la precipitación mensual media (barras), su rango entre el percentil 10 y el 90 de los años de la normal (línea fina) y la temperatura media mensual. El ciclo de la lluvia indica **cuándo** son esperables los excesos y los déficits.
''')

code(r'''
g = normal.groupby(normal.index.month)
ppt_mes, t_mes = g["ppt"].mean(), g["tmean"].mean()
p10, p90 = g["ppt"].quantile(0.1), g["ppt"].quantile(0.9)

fig, ax = plt.subplots(figsize=(8.5, 4.2))
ax.bar(ppt_mes.index, ppt_mes, color=AZUL, alpha=0.8, width=0.7, label="Precipitación media")
ax.vlines(ppt_mes.index, p10, p90, color="k", lw=1.2, label="Percentiles 10 a 90")
ax.set_ylabel("Precipitación (mm por mes)"); ax.set_xticks(range(1, 13)); ax.set_xticklabels([NOMBRE_MES[i] for i in range(1, 13)])
ax2 = ax.twinx(); ax2.plot(t_mes.index, t_mes, color=ROJO, marker="o", label="Temperatura media")
ax2.set_ylabel("Temperatura (°C)"); ax2.grid(False); ax2.spines["right"].set_visible(True)
ax2.set_ylim(t_mes.min() - 1.5, t_mes.max() + 1.5)
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="upper center", ncol=3, fontsize=8, frameon=False, bbox_to_anchor=(0.5, 1.12))
fig.tight_layout(); plt.show()

orden = ppt_mes.sort_values()
display(Markdown(
    f"**Ciclo anual.** Los meses más lluviosos son {', '.join(NOMBRE_MES[i] for i in orden.index[-3:][::-1])} "
    f"({fmt(orden.iloc[-1])} mm el máximo) y los más secos, {', '.join(NOMBRE_MES[i] for i in orden.index[:3])} ({fmt(orden.iloc[0])} mm el mínimo). "
    f"La temperatura media mensual varía solo {fmt(t_mes.max()-t_mes.min(),1)} °C a lo largo del año."))
''')

md(r'''
### 4.4 ¿Ha cambiado en 1958–2021?

Serie anual (año calendario) con la media móvil de 10 años y la tendencia de Theil–Sen, que es robusta a valores extremos. La significancia se evalúa con la prueba de Mann–Kendall (aquí, la τ de Kendall contra el tiempo). Una tendencia significativa en precipitación no implica cambio climático antrópico: 64 años incluyen varias fases de la variabilidad decenal del Pacífico.
''')

code(r'''
cal = pd.DataFrame({"ppt": mensual["ppt"].groupby(mensual.index.year).sum(), "tmean": mensual["tmean"].groupby(mensual.index.year).mean()})
tend = {}
fig, axs = plt.subplots(2, 1, figsize=(10, 6.5), sharex=True)
for ax, col, color, unidad, nombre in ((axs[0], "ppt", AZUL, "mm por año", "Precipitación anual"), (axs[1], "tmean", ROJO, "°C", "Temperatura media anual")):
    y = cal[col]; x = y.index.to_numpy()
    ts = stats.theilslopes(y.to_numpy(), x); tau = stats.kendalltau(x, y.to_numpy())
    tend[col] = dict(pendiente_decada=ts.slope * 10, lo=ts.low_slope * 10, hi=ts.high_slope * 10, p=tau.pvalue)
    ax.plot(x, y, color=color, lw=1, marker="o", ms=3, alpha=0.8, label="Anual")
    ax.plot(x, y.rolling(10, center=True).mean(), color="k", lw=2, label="Media móvil de 10 años")
    ax.plot(x, ts.intercept + ts.slope * x, color=color, ls="--", lw=1.5, label="Tendencia de Theil–Sen")
    ax.axvspan(NORMAL[0] - 0.5, NORMAL[1] + 0.5, color="#f1c40f", alpha=0.12, label="Normal 1991–2020" if col == "ppt" else None)
    ax.set_ylabel(f"{nombre}\n({unidad})")
axs[0].legend(ncol=4, fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.18))
fig.tight_layout(); plt.show()

tp, tt = tend["ppt"], tend["tmean"]
signif = lambda p: "significativa (p < 0,05)" if p < 0.05 else f"no significativa (p = {fmt(p,2)})"
display(Markdown(
    f"**Tendencias 1958–2021.** Precipitación: {fmt(tp['pendiente_decada'])} mm por década (intervalo de Theil–Sen {fmt(tp['lo'])} a {fmt(tp['hi'])}), {signif(tp['p'])}. "
    f"Temperatura media: {fmt(tt['pendiente_decada'],2)} °C por década (intervalo {fmt(tt['lo'],2)} a {fmt(tt['hi'],2)}), {signif(tt['p'])}."))
''')

md(r'''
### 4.5 Años de El Niño, La Niña y neutrales

Primero, la serie del ONI con las fases que resultan del criterio de NOAA, y la lista de años ENSO por fase.
''')

code(r'''
fig, ax = plt.subplots(figsize=(11, 3.4))
o = oni.loc[f"{PRIMER_ANIO}":]                      # el ONI completo, hasta el último trimestre publicado
anios_oni = fase_por_anio_enso(oni, fase_oni, PRIMER_ANIO, o.index.max().year - 1)
ax.fill_between(o.index, 0, o, where=(o >= 0), color=ROJO, alpha=0.5, step="mid")
ax.fill_between(o.index, 0, o, where=(o < 0), color=AZUL, alpha=0.5, step="mid")
ax.axhline(UMBRAL_ONI, color="k", lw=0.6, ls="--"); ax.axhline(-UMBRAL_ONI, color="k", lw=0.6, ls="--")
for y, fila in anios_oni.iterrows():
    if fila["fase"] != "Neutral":
        ax.axvspan(pd.Timestamp(y, 7, 1), pd.Timestamp(y + 1, 7, 1), ymin=0.94, ymax=1, color=COLOR_FASE[fila["fase"]])
ax.axvline(pd.Timestamp(ULTIMO_ANIO, 12, 31), color="k", lw=1, ls="--")
ax.text(pd.Timestamp(ULTIMO_ANIO, 12, 31), ax.get_ylim()[0], "fin de los datos de lluvia\ny temperatura ", fontsize=7, va="bottom", ha="right")
ax.set_ylabel("ONI (°C)"); ax.set_xlim(o.index.min(), o.index.max())
ax.legend(handles=[Line2D([0], [0], color=COLOR_FASE[f], lw=6) for f in ("El Niño", "La Niña")], labels=["Año ENSO El Niño", "Año ENSO La Niña"], loc="lower left", fontsize=8, frameon=False)
fig.tight_layout(); plt.show()

# --- eventos posteriores a los datos climáticos (solo ONI) ---
recientes = fase_por_anio_enso(oni, fase_oni, ULTIMO_ANIO, o.index.max().year - 1)
ultimo = oni.index[-1]; fase_actual = fase_oni.iloc[-1]
racha = int((fase_oni[::-1] == fase_actual).cumprod().sum())
nombres_tri = {1: "DJF", 2: "JFM", 3: "FMA", 4: "MAM", 5: "AMJ", 6: "MJJ", 7: "JJA", 8: "JAS", 9: "ASO", 10: "SON", 11: "OND", 12: "NDJ"}
display(Markdown(
    f"**Años ENSO posteriores a los datos de lluvia (solo ONI, sin análisis climático):** "
    + ", ".join(f"{y}–{str(y+1)[-2:]}: {f['fase']} (DJF {f['oni_djf']:+.2f} °C)" for y, f in recientes.iterrows())
    + f". Último trimestre publicado: {nombres_tri[ultimo.month]} {ultimo.year} con ONI {oni.iloc[-1]:+.2f} °C; clasificado como **{fase_actual}**, con {racha} trimestres consecutivos en esa fase "
    + "(el año ENSO en curso, que empezó en julio de 2026, aún no tiene su DJF y no se clasifica)."))

tabla = anios.assign(periodo=[f"{y}–{str(y+1)[-2:]}" for y in anios.index]).groupby("fase")["periodo"].apply(lambda s: ", ".join(s)).reindex(FASES)
for f in FASES:
    display(Markdown(f"**{f}** ({(anios['fase']==f).sum()} años ENSO): {tabla[f]}"))
''')

md(r'''
Ahora la comparación. Para cada año ENSO se calcula la precipitación como **porcentaje de la media de todos los años** y la temperatura como **anomalía en °C respecto de su tendencia lineal**. Cada punto es un año; la barra horizontal es la media de la fase con su intervalo de confianza del 95 % por bootstrap. El valor p es el de la prueba de Mann–Whitney contra los años neutrales: no supone distribución normal, pero con unas 20 observaciones por fase solo detecta diferencias grandes.
''')

code(r'''
fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
for ax, col, tab, titulo, unidad in ((axs[0], "ppt_anom_pct", tab_ppt, "Precipitación anual", "Anomalía respecto de la media (%)"),
                                      (axs[1], "t_anom", tab_t, "Temperatura media anual", "Anomalía sin tendencia (°C)")):
    jit = np.random.default_rng(1)
    for i, f in enumerate(FASES):
        y = anual.loc[anual["fase"] == f, col]
        ax.scatter(i + jit.uniform(-0.18, 0.18, len(y)), y, s=22, color=COLOR_FASE[f], alpha=0.6, edgecolor="none")
        ax.hlines(tab.loc[f, "media"], i - 0.3, i + 0.3, color="k", lw=2)
        ax.vlines(i, tab.loc[f, "ic95_inf"], tab.loc[f, "ic95_sup"], color="k", lw=1.2)
        p = tab.loc[f, "p_vs_neutral"]
        ax.text(i, ax.get_ylim()[1] if False else y.max() + 0.03 * (anual[col].max() - anual[col].min()), "" if np.isnan(p) else ("p < 0,01" if p < 0.01 else f"p = {fmt(p,2)}"), ha="center", fontsize=8)
    ax.axhline(0, color="k", lw=0.6)
    ax.set_xticks(range(3)); ax.set_xticklabels([f"{f}\n(n = {int(tab.loc[f,'n'])})" for f in FASES])
    ax.set_title(titulo, fontsize=10); ax.set_ylabel(unidad)
fig.tight_layout(); plt.show()

filas = []
for f in FASES:
    sub = anual[anual["fase"] == f]
    filas.append({"Fase": f, "Años": len(sub),
                  "Precipitación (mm/año)": fmt(sub["ppt"].mean()),
                  "Anomalía P (%)": f"{fmt(tab_ppt.loc[f,'media'],1)} [{fmt(tab_ppt.loc[f,'ic95_inf'],1)}; {fmt(tab_ppt.loc[f,'ic95_sup'],1)}]",
                  "p (P)": "—" if f == "Neutral" else ("< 0,001" if tab_ppt.loc[f, "p_vs_neutral"] < 0.001 else fmt(tab_ppt.loc[f, "p_vs_neutral"], 3)),
                  "Temperatura (°C)": fmt(sub["tmean"].mean(), 2),
                  "Anomalía T (°C)": f"{fmt(tab_t.loc[f,'media'],2)} [{fmt(tab_t.loc[f,'ic95_inf'],2)}; {fmt(tab_t.loc[f,'ic95_sup'],2)}]",
                  "p (T)": "—" if f == "Neutral" else ("< 0,001" if tab_t.loc[f, "p_vs_neutral"] < 0.001 else fmt(tab_t.loc[f, "p_vs_neutral"], 3)),
                  "Años con P bajo la media": f"{(sub['ppt_anom_pct']<0).sum()} de {len(sub)}"})
tabla_fases = pd.DataFrame(filas).set_index("Fase")
display(tabla_fases)
''')

code(r'''
def frase_fase(f, tab_p, tab_t):
    dp, dt = tab_p.loc[f], tab_t.loc[f]
    sig_p = "con diferencia estadísticamente distinguible de los años neutrales" if dp["p_vs_neutral"] < 0.05 else "sin diferencia distinguible de los años neutrales"
    fp = lambda p: "< 0,01" if p < 0.01 else f"= {fmt(p,2)}"
    sig_t = "distinguible de los neutrales" if dt["p_vs_neutral"] < 0.05 else "no distinguible de los neutrales"
    return (f"- **{f}**: la precipitación anual fue en promedio {fmt(abs(dp['media']),1)} % {'por debajo' if dp['media']<0 else 'por encima'} de la media "
            f"({sig_p}, p {fp(dp['p_vs_neutral'])}); la temperatura, {fmt(abs(dt['media']),2)} °C {'por debajo' if dt['media']<0 else 'por encima'} de la tendencia ({sig_t}, p {fp(dt['p_vs_neutral'])}).")
display(Markdown("**Lectura automática de la tabla.**\n\n" + "\n".join(frase_fase(f, tab_ppt, tab_t) for f in ("El Niño", "La Niña"))
                 + f"\n\nTendencia lineal de la temperatura que se restó (mínimos cuadrados sobre las anomalías mensuales, que difiere algo de la de Theil–Sen de 4.4): {fmt(tendencia_decada,2)} °C por década."))
''')

md(r'''
### 4.6 ¿En qué meses se nota? Compuestos mensuales por fase

La respuesta anual esconde un patrón estacional. Aquí se promedian las anomalías mensuales de cada fase, ordenadas de julio a junio, para ver **cuándo** se adelantan o se retrasan las lluvias y el calor. Esto es lo que más interesa para la gestión: una anomalía de −10 % repartida en el año se absorbe; la misma concentrada en la temporada seca decide la sequía.
''')

code(r'''
comp = anom.join(anios["fase"], on="ano_enso")
comp["mes"] = comp.index.month
cp = comp.groupby(["fase", "mes"])["ppt"].mean().unstack(0).reindex(MESES_ENSO)
ct = comp.groupby(["fase", "mes"])["tmean"].mean().unstack(0).reindex(MESES_ENSO)

fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
x = np.arange(12); w = 0.38
for k, f in enumerate(("El Niño", "La Niña")):
    axs[0].bar(x + (k - 0.5) * w, cp[f], w, color=COLOR_FASE[f], label=f)
    axs[1].plot(x, ct[f], color=COLOR_FASE[f], marker="o", label=f)
axs[1].plot(x, ct["Neutral"], color=GRIS, marker="o", ls=":", label="Neutral")
axs[0].set_ylabel("Anomalía de precipitación (mm por mes)"); axs[1].set_ylabel("Anomalía de temperatura sin tendencia (°C)")
for ax in axs:
    ax.axhline(0, color="k", lw=0.6); ax.set_xticks(x); ax.set_xticklabels([NOMBRE_MES[i] for i in MESES_ENSO]); ax.legend(fontsize=8, frameon=False)
    ax.set_xlabel("Mes del año ENSO (julio a junio)")
axs[0].set_title("Precipitación", fontsize=10); axs[1].set_title("Temperatura media", fontsize=10)
fig.tight_layout(); plt.show()

en_p, ln_p = cp["El Niño"], cp["La Niña"]
display(Markdown(
    f"**Lectura automática.** En El Niño, el mes con mayor déficit de lluvia es {NOMBRE_MES[en_p.idxmin()]} ({fmt(en_p.min())} mm) y el mes más cálido respecto de la tendencia es {NOMBRE_MES[ct['El Niño'].idxmax()]} (+{fmt(ct['El Niño'].max(),2)} °C). "
    f"En La Niña, el mayor exceso de lluvia ocurre en {NOMBRE_MES[ln_p.idxmax()]} (+{fmt(ln_p.max())} mm) y el mes más frío, en {NOMBRE_MES[ct['La Niña'].idxmin()]} ({fmt(ct['La Niña'].min(),2)} °C)."))
''')

md(r'''
### 4.7 ¿Dónde dentro del departamento? Mapas de anomalías por fase

La media departamental esconde contrastes territoriales. Los mapas restan, celda por celda, la media de todos los años a la media de los años de cada fase (precipitación en %, temperatura respecto de la tendencia de cada celda). No se marca la significancia por celda: con unos 20 años por fase, buena parte de la diferencia local es ruido de muestreo. **Cuidado al leerlos:** TerraClimate toma las anomalías de conjuntos de resolución gruesa (del orden de 0,5° a 1°) y las reparte sobre la malla fina; por eso los contrastes de las anomalías *dentro* del departamento son pocos y no deben leerse como un hallazgo local, aunque los valores medios sí.
''')

code(r'''
def compuestos_espaciales(ds, anios):
    """Anomalías por celda de las fases El Niño y La Niña: precipitación (% de la media) y temperatura (°C sin tendencia)."""
    ae = (ds["time"].dt.year - (ds["time"].dt.month < 7)).values
    d = ds[["ppt", "tmean"]].assign_coords(ano_enso=("time", ae)).sel(time=np.isin(ae, anios.index))
    ppt = d["ppt"].groupby("ano_enso").sum("time", min_count=12)
    tm = d["tmean"].groupby("ano_enso").mean("time")
    tm_sin = tm - xr.polyval(tm["ano_enso"], tm.polyfit("ano_enso", 1).polyfit_coefficients)
    out = {}
    for f in ("El Niño", "La Niña"):
        ys = anios.index[anios["fase"] == f].to_numpy()
        out[f] = (100 * (ppt.sel(ano_enso=ys).mean("ano_enso") / ppt.mean("ano_enso") - 1), tm_sin.sel(ano_enso=ys).mean("ano_enso"))
    return out

esp = compuestos_espaciales(tc, anios)
lim_p = float(max(abs(esp[f][0].where(mascara)).max() for f in esp)); lim_t = float(max(abs(esp[f][1].where(mascara)).max() for f in esp))
fig, axs = plt.subplots(2, 2, figsize=(11, 10))
for j, f in enumerate(("El Niño", "La Niña")):
    mapa(axs[0, j], esp[f][0], mascara, geom, "BrBG", -lim_p, lim_p, f"{f}: precipitación anual", "Anomalía (%)", fig=fig)
    mapa(axs[1, j], esp[f][1], mascara, geom, "RdBu_r", -lim_t, lim_t, f"{f}: temperatura media anual", "Anomalía sin tendencia (°C)", fig=fig)
fig.tight_layout(); plt.show()
''')

md(r'''
### 4.8 Sensibilidad: ¿cambia el resultado si se usa el año calendario?

La elección del año ENSO (julio a junio) es una decisión del análisis. Para ver cuánto pesa, se repite la comparación con el **año calendario**, etiquetado con la fase del DJF de ese mismo año (el que termina en febrero). Si las conclusiones se invierten con un cambio así, no son robustas.
''')

code(r'''
cal_y = list(range(PRIMER_ANIO + 1, ULTIMO_ANIO + 1))
fase_cal = pd.DataFrame({"fase": [fase_oni[pd.Timestamp(y, 1, 1)] for y in cal_y]}, index=pd.Index(cal_y, name="anio"))
a_cal = anomalias_mensuales(mensual[["ppt", "tmean"]])[0]
anual_cal = pd.DataFrame({"ppt_anom_mm": a_cal["ppt"].groupby(a_cal.index.year).sum(), "t_anom": a_cal["tmean"].groupby(a_cal.index.year).mean()}).loc[cal_y]
anual_cal["ppt_anom_pct"] = 100 * anual_cal["ppt_anom_mm"] / mensual["ppt"].groupby(mensual.index.year).sum().loc[cal_y].mean()
anual_cal = anual_cal.join(fase_cal)
rng2 = np.random.default_rng(SEMILLA)
sc_p, sc_t = resumen_por_fase(anual_cal, "ppt_anom_pct", rng2), resumen_por_fase(anual_cal, "t_anom", rng2)
sens = pd.DataFrame({
    ("Precipitación (%)", "Año ENSO"): tab_ppt["media"], ("Precipitación (%)", "Año calendario"): sc_p["media"],
    ("Temperatura (°C)", "Año ENSO"): tab_t["media"], ("Temperatura (°C)", "Año calendario"): sc_t["media"]})
sens[("Años (n)", "Año ENSO")] = tab_ppt["n"]; sens[("Años (n)", "Año calendario")] = sc_p["n"]
display(sens.round(2))
''')

md(r'''
### 4.9 ¿Es estable la señal del ENSO? Análisis de ondículas

El escalograma muestra la potencia de la anomalía mensual de lluvia del departamento por periodo (eje vertical, de 6 meses a 16 años) y por fecha. Los contornos blancos encierran lo que supera el percentil 95 del ruido rojo; la zona rayada es el cono de influencia, donde no hay que interpretar. A la derecha, el espectro global (promedio temporal) con su umbral. Las líneas horizontales marcan la banda de 2 a 7 años.
''')

code(r'''
rng_w = np.random.default_rng(SEMILLA)
anom_mensual = anomalias_mensuales(mensual[["ppt", "tmean"]])[0]["ppt"]       # mm por mes, sin ciclo anual
w_ppt = analisis_wavelet(anom_mensual, rng_w)
w_oni = analisis_wavelet(oni.loc[f"{PRIMER_ANIO}-01":f"{ULTIMO_ANIO}-12"], rng_w)
assert len(oni.loc[f"{PRIMER_ANIO}-01":f"{ULTIMO_ANIO}-12"]) == len(mensual), "El ONI y la serie de lluvia no tienen el mismo número de meses"

tt = (mensual.index.year + (mensual.index.month - 1) / 12).to_numpy()
per_a = PERIODOS / 12

def figura_wavelet(w, titulo, etiqueta):
    fig = plt.figure(figsize=(11, 4.8))
    gs = fig.add_gridspec(1, 2, width_ratios=[4, 1], wspace=0.04)
    ax, axg = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    im = ax.pcolormesh(tt, per_a, w["P"], cmap="viridis", shading="auto")
    pos = np.arange(len(tt))[None, :]
    fuera = (pos >= w["coi"][:, None]) & (pos < len(tt) - w["coi"][:, None])
    ax.contour(tt, per_a, np.where(fuera, w["P"] / w["umbral"][:, None], 0.0), levels=[1], colors="w", linewidths=1.3)   # solo fuera del cono
    coi = w["coi"] / 12
    ax.fill_betweenx(per_a, tt[0], tt[0] + coi, facecolor="none", edgecolor="w", hatch="//", lw=0)
    ax.fill_betweenx(per_a, tt[-1] - coi, tt[-1], facecolor="none", edgecolor="w", hatch="//", lw=0)
    for b in BANDA_ENSO: ax.axhline(b, color="w", ls=":", lw=0.8)
    ax.set_yscale("log", base=2); ax.set_ylim(per_a.max(), per_a.min()); ax.set_xlim(tt[0], tt[-1])
    ax.set_yticks([0.5, 1, 2, 4, 8, 16]); ax.get_yaxis().set_major_formatter(mpl.ticker.ScalarFormatter()); ax.minorticks_off()
    ax.set_xlabel("Año"); ax.set_ylabel("Periodo (años)"); ax.set_title(titulo, fontsize=10); ax.grid(False)
    cb = fig.colorbar(im, ax=ax, orientation="horizontal", pad=0.18, shrink=0.5); cb.set_label(etiqueta)
    axg.plot(w["global"], per_a, color="k", label="Espectro global")
    axg.plot(w["umbral_glob"], per_a, color=ROJO, ls="--", label="Umbral 95 % (ruido rojo)")
    axg.set_yscale("log", base=2); axg.set_ylim(per_a.max(), per_a.min()); axg.set_yticks([]); axg.minorticks_off()
    axg.set_xlabel("Potencia media"); axg.legend(fontsize=7, loc="lower right", frameon=False)
    return fig

figura_wavelet(w_ppt, f"Anomalía mensual de lluvia en {DEPARTAMENTO}", "Potencia (varianza estandarizada)"); plt.show()
figura_wavelet(w_oni, "ONI (referencia del Pacífico)", "Potencia (varianza estandarizada)"); plt.show()
''')

md(r'''
La segunda figura repite el análisis con el ONI. Si el ENSO controla la variabilidad interanual de la lluvia, la potencia en la banda de 2 a 7 años de ambas series debería aumentar y disminuir en las mismas épocas. La comparación es **descriptiva**: son series autocorrelacionadas y un coeficiente de correlación entre ellas no tiene valor p confiable.
''')

code(r'''
fig, ax = plt.subplots(figsize=(10, 3.4))
b_p, b_o = w_ppt["banda_valida"] / w_ppt["banda_valida"].mean(), w_oni["banda_valida"] / w_oni["banda_valida"].mean()
ax.plot(tt, b_p.to_numpy(), color=AZUL, label=f"Lluvia en {DEPARTAMENTO}"); ax.plot(tt, b_o.to_numpy(), color=ROJO, label="ONI")
ax.axhline(1, color="k", lw=0.6); ax.set_xlim(tt[0], tt[-1]); ax.set_xlabel("Año")
ax.set_ylabel(f"Potencia {BANDA_ENSO[0]:.0f}–{BANDA_ENSO[1]:.0f} años\n(relativa a su media;\nsolo fuera del cono)"); ax.legend(frameon=False, fontsize=8)
fig.tight_layout(); plt.show()

# ---------------- lectura automática ----------------
def rangos_significativos(w):
    sig = (w["global"] > w["umbral_glob"]) & (per_a <= 8); r, ini = [], None   # más allá de ~8 años casi todo cae en el cono de influencia
    for i, v in enumerate(sig):
        if v and ini is None: ini = i
        if (not v or i == len(sig) - 1) and ini is not None:
            fin = i if v else i - 1; r.append((per_a[ini], per_a[fin])); ini = None
    return r
sig_p = rangos_significativos(w_ppt)
rango = (per_a >= 1) & (per_a <= 8)       # los periodos de menos de un año se dominan por el ruido mensual
pico = per_a[rango][np.argmax(w_ppt["global"][rango])]
fuera = np.arange(len(mensual))[None, :] >= w_ppt["coi"][:, None]
fuera &= np.arange(len(mensual))[None, :] < len(mensual) - w_ppt["coi"][:, None]
celdas = w_ppt["en_banda"][:, None] & fuera
frac_sig = ((w_ppt["P"] > w_ppt["umbral"][:, None]) & celdas).sum() / celdas.sum()
bv = w_ppt["banda_valida"].dropna()
por_decada = bv.groupby((bv.index.year // 10) * 10).agg(["mean", "size"]).query("size >= 60")["mean"]   # décadas con al menos 5 años válidos
ok = b_p.notna() & b_o.notna()
r_banda = np.corrcoef(b_p[ok], b_o[ok])[0, 1]
texto_sig = "; ".join(f"{fmt(a,1)} a {fmt(b,1)} años" for a, b in sig_p) if sig_p else "ninguno"
display(Markdown(
    f"**Lectura automática.** Periodo de mayor potencia global en la lluvia de {DEPARTAMENTO} entre 1 y 8 años: **{fmt(pico,1)} años**. Periodos de hasta 8 años cuyo espectro global supera el ruido rojo (95 %): {texto_sig}. "
    f"Dentro de la banda de {BANDA_ENSO[0]:.0f} a {BANDA_ENSO[1]:.0f} años y fuera del cono de influencia, el **{fmt(100*frac_sig)} %** de los puntos del escalograma supera el umbral puntual "
    f"(si solo hubiera ruido rojo, se esperaría cerca de 5 %, aunque los puntos vecinos no son independientes). "
    f"Entre las décadas con datos válidos, la de más potencia en esa banda fue la de {por_decada.idxmax()} y la de menos, la de {por_decada.idxmin()}, con {fmt(por_decada.max()/por_decada.min(),1)} veces más potencia en la primera. "
    f"Correlación entre la potencia en la banda de la lluvia y la del ONI: {fmt(r_banda,2)} (descriptiva)."))
''')

md(r'''
### 4.10 Interpretación para la gestión del riesgo

Las lecturas automáticas de arriba cambian con el departamento y con los datos; las siguientes son válidas como guía de lectura para cualquier caso.

- **La normal es la referencia, no la amenaza.** Un déficit de 20 % respecto de la normal de una zona húmeda del Pacífico y de una zona seca del valle del Cauca no tienen las mismas consecuencias. Para sequía e inundación, ver los capítulos [](../../03_amenazas/308_sequia.md) y [](../../03_amenazas/305_inundacion.md).
- **El ciclo anual importa más que el total.** Si El Niño quita lluvia en una temporada que ya es seca, el déficit hídrico es más grave que el mismo porcentaje en una temporada húmeda; el compuesto mensual (4.6) permite identificar esa coincidencia.
- **Intervalos antes que medias.** Una media de fase sin su intervalo de confianza induce a error: con 20 años por fase, el intervalo suele ser tan ancho como la señal. Usar la señal ENSO como pronóstico solo tiene sentido dentro de ese margen.
- **La temperatura sube independientemente del ENSO.** La tendencia (4.4) se suma a la fase del año: un año El Niño de hoy es más cálido que uno de 1960 aunque tengan la misma anomalía.
- **Con los parámetros por defecto (Valle del Cauca), la lectura es esta** (cambia si cambia el departamento). En 19 de 20 años de El Niño la precipitación anual quedó por debajo de la media, en promedio 11,5 % menos, con 0,35 °C de exceso sobre la tendencia; en La Niña, solo 2 de 20 años estuvieron por debajo, con 15 % más de lluvia y 0,42 °C menos. Los neutrales se parecen a la media. El efecto se concentra de diciembre a marzo, la temporada seca principal, de modo que un El Niño profundiza el déficit justo cuando el agua es más escasa y calienta el ambiente; La Niña refuerza la temporada lluviosa de fin de año y de comienzo del siguiente (sección 4.6). Con año calendario las diferencias se atenúan a la mitad, porque el calendario parte cada evento en dos (4.8).
- **La señal del ENSO no es estacionaria (caso por defecto).** El espectro global de la lluvia del Valle supera el ruido rojo en periodos de 2 a 4 años, y la potencia en la banda de 2 a 7 años sigue al ONI en los años 1970 y 1980. Después se separan: la potencia del ONI alcanza su máximo en 1997–98, pero la de la lluvia llega a su máximo hacia 2008–2010, con una potencia del océano modesta. Por eso la media de 64 años de la sección 4.5 resume bien la relación promedio, pero no sirve para anticipar cuánto responderá un evento concreto: la correlación descriptiva entre las dos series de potencia es baja (0,19).
- **Cada departamento necesita su propia lectura.** El orden de magnitud y hasta el signo de la respuesta cambian entre el Caribe, la región andina y el Pacífico {cite:p}`poveda2001seasonality`.
''')

md(r'''
## 5. Limitaciones y recomendaciones

**Supuestos e incertidumbres no cuantificadas.**

- **TerraClimate no es una observación.** Combina normales de WorldClim con anomalías de CRU Ts4.0 y de reanálisis JRA-55 {cite:p}`abatzoglou2018terraclimate`. En el Pacífico colombiano y en las vertientes andinas hay pocas estaciones, de modo que los extremos locales de la precipitación están subestimados o mal ubicados; **este cuaderno no ha sido validado contra estaciones del IDEAM**. La validación necesita series largas, y el conjunto abierto del IDEAM publicado en datos.gov.co no las tiene para este fin (el de temperaturas empieza en septiembre de 2019 {cite:p}`ideam2026temperaturas`).
- **La temperatura media es una aproximación** (tmax + tmin) / 2. No equivale a la media de las 24 horas y su diferencia depende del ciclo diurno de cada lugar; no se cuantificó aquí.
- **El ciclo diurno no se ve.** Un valor mensual no dice nada de las lluvias intensas de pocas horas que causan crecientes súbitas ni de las olas de calor de pocos días; para esas amenazas se necesitan datos diarios u horarios.
- **Pocas realizaciones del ENSO.** Hay unas 20 por fase. Los intervalos reflejan solo el muestreo de esos años, no las diferencias entre eventos: no todos los El Niño son iguales (el del Pacífico central no produce la misma respuesta que el del Pacífico oriental). Tampoco se separó la intensidad de los eventos.
- **Otras fuentes de variabilidad no se controlan:** el Atlántico tropical, la Oscilación Madden–Julian, la variabilidad decenal del Pacífico y las erupciones volcánicas se mezclan con la fase ENSO.
- **Ondículas con una serie corta.** Con 64 años, los periodos largos (más de unos 8 años) quedan casi siempre dentro del cono de influencia, y el umbral de ruido rojo supone un proceso AR(1), que puede subestimar la memoria de la serie. El escalograma de la lluvia se calculó con la anomalía mensual de la media departamental, que mezcla regiones con respuestas distintas. Los parámetros de la ondícula (ancho de banda 1,5; frecuencia central 1,0) se tomaron del cuaderno de referencia y no se optimizaron.
- **El año ENSO es una elección.** La sección 4.8 muestra cuánto cambia la respuesta con el año calendario. La definición por DJF no distingue eventos que empiezan o terminan tarde.
- **La resolución espacial de las anomalías es menor que la de la malla.** TerraClimate hereda las anomalías de conjuntos de resolución más gruesa, así que los mapas de la sección 4.7 muestran casi un solo valor para todo el departamento (en el caso por defecto, la respuesta es casi uniforme a pesar del contraste costa–cordillera de la normal).
- **El límite departamental es aproximado** (geoBoundaries, 2017, geometría simplificada) y la máscara por centro de celda excluye franjas de hasta 2 km en los bordes.

**Cómo ampliar el análisis.**

1. Repetir con otro departamento cambiando `DEPARTAMENTO` en la celda de parámetros (por ejemplo, «Córdoba» o «Nariño») y comparar las tablas.
2. Validar contra estaciones largas del IDEAM (precipitación y temperatura), que se piden por el Sistema de Información Ambiental o a la entidad; el catálogo de estaciones de 3.5 sirve para escoger las candidatas.
3. Sustituir TerraClimate por un conjunto más reciente (ERA5-Land, o CHIRPS para precipitación) y por uno que llegue hasta el año actual; el ONI ya llega a 2026.
4. Separar la intensidad de los eventos (débil, moderado, fuerte) y los dos tipos de El Niño.
5. Pasar de medias mensuales a datos diarios para estudiar umbrales (días secos consecutivos, días con más de 50 mm, olas de calor).
6. Calcular índices como el SPI y el SPEI y ligarlos con los registros de emergencias de la UNGRD para pasar de la línea base a la amenaza.
''')

md(r'''
## 6. Referencias

```{bibliography}
:filter: docname in docnames
```
''')
