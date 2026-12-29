#!/usr/bin/env python3
"""Verifica que resultados/ cumpla el contrato de salida (resultados/LEEME.md).

Uso: python scripts/verificar_salida.py [--estricto]
Sale con código 1 si falta un parámetro obligatorio o una fuente. Los de pérdidas
(DEM, huellas, costos, curvas) solo se exigen con tipo_analisis = perdidas.
Con --estricto, los parámetros 'por_defecto' también son error.
También hace pruebas de cordura de las tablas: signos, monotonía de la curva,
PAE coherente con la curva, población y valor expuesto como límites, y medidas.
"""
import argparse
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PARAMETROS = RAIZ / "resultados" / "parametros.csv"

# Obligatorios en todo análisis.
BASE = ["version_libro", "fecha_corrida", "tipo_analisis", "poblacion_total", "poblacion_fuente", "poblacion_anio"]
# Obligatorios solo si tipo_analisis = perdidas (daño en dinero).
PERDIDAS = [
    "dem_fuente", "dem_tipo", "dem_resolucion_m", "dem_respaldo_usado",
    "huellas_fuente", "huellas_completitud_pct", "huellas_fecha_extraccion", "huellas_licencia",
    "costo_fuente", "costo_residencial_usd_m2", "costo_residencial_rango_usd_m2",
    "contenidos_pct", "curva_dano_fuente",
    "escenarios_origen", "rp_minimo_escenarios", "pae_exclusiones",
]
COLUMNAS = ["parametro", "valor", "unidad", "fuente", "nivel", "fecha_verificacion", "estado"]
ESTADOS = {"verificado", "por_verificar", "por_defecto", "supuesto", "no_aplica"}
NIVELES = {"local", "nacional", "global", "supuesto"}
ENUMS = {
    "tipo_analisis": {"perdidas", "indicadores"},
    "dem_tipo": {"superficie", "terreno"},
    "dem_respaldo_usado": {"si", "no"},
    "costo_fuente": {"gem", "jrc", "propio"},
    "escenarios_origen": {"local", "estudio", "por_defecto"},
}


def leer(ruta):
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num(fila, col):
    """Número de una celda, o None si está vacía o no existe. Un texto no numérico es error del llamador."""
    v = (fila.get(col) or "").strip()
    return float(v) if v else None


def cotas_pae(curva):
    """Cotas de la PAE de una curva [(rp, pérdida)]: sin cola abajo; con la última pérdida constante arriba."""
    c = sorted(curva)
    f = [1 / rp for rp, _ in c]
    baja = sum((f[i] - f[i + 1]) * c[i][1] for i in range(len(c) - 1))
    alta = sum((f[i] - f[i + 1]) * c[i + 1][1] for i in range(len(c) - 1)) + f[-1] * c[-1][1]
    return baja, alta


def revisar_curva(ruta, limites, errores, avisos):
    """Revisa curva_excedencia.csv o escenarios.csv. Devuelve [(rp, pérdida)] si se puede usar."""
    nombre, puntos = ruta.relative_to(RAIZ), []
    for r in leer(ruta):
        rp, per, frec, pob = (num(r, c) for c in ("rp", "perdida_usd", "frecuencia_anual", "poblacion"))
        if rp is None or rp <= 0:
            errores.append(f"{nombre}: fila sin periodo de retorno válido")
            continue
        if frec is not None and abs(frec * rp - 1) > 0.05:
            errores.append(f"{nombre}: en RP {rp:g} la frecuencia no es 1/RP")
        for v, que in ((per, "pérdida"), (pob, "población")):
            if v is not None and v < 0:
                errores.append(f"{nombre}: {que} negativa en RP {rp:g}")
        if pob is not None and limites["poblacion"] and pob > limites["poblacion"]:
            errores.append(f"{nombre}: en RP {rp:g} la población afectada supera la población total")
        if per is not None:
            if limites["valor"] and per > limites["valor"]:
                errores.append(f"{nombre}: en RP {rp:g} la pérdida supera el valor expuesto (¿unidades?)")
            puntos.append((rp, per))
    puntos.sort()
    if len({rp for rp, _ in puntos}) < len(puntos):
        avisos.append(f"{nombre}: periodos de retorno repetidos; no se revisa la monotonía")
        return []
    for (r1, p1), (r2, p2) in zip(puntos, puntos[1:]):
        if p2 < p1:
            errores.append(f"{nombre}: la pérdida baja de RP {r1:g} a RP {r2:g}; debe crecer con el periodo de retorno")
    if puntos and all(p == 0 for _, p in puntos):
        avisos.append(f"{nombre}: todas las pérdidas son cero; revisar que las capas se superpongan (CRS)")
    return puntos


def revisar_tablas(filas, errores, avisos):
    """Pruebas de cordura. No dicen que el resultado sea bueno: solo descartan errores evidentes."""
    def limite(clave):
        try:
            return float(filas.get(clave, {}).get("valor", ""))
        except ValueError:
            return None

    limites = {"poblacion": limite("poblacion_total"), "valor": limite("valor_expuesto_usd")}
    res, n = RAIZ / "resultados", 0
    for paso in ("04_linea_base", "05_escenarios"):
        for ruta in sorted((res / paso).rglob("*.csv")):
            nombre = ruta.relative_to(RAIZ)
            try:
                if ruta.name in ("curva_excedencia.csv", "escenarios.csv"):
                    n += 1
                    revisar_curva(ruta, limites, errores, avisos)
                elif ruta.name == "servicio.csv":
                    n += 1
                    for r in leer(ruta):
                        cob, horas = num(r, "cobertura"), num(r, "horas_sin_servicio")
                        if cob is not None and not 0 <= cob <= 1:
                            errores.append(f"{nombre}: cobertura fuera de 0 a 1 en «{r.get('escenario')}»")
                        if horas is not None and horas < 0:
                            errores.append(f"{nombre}: horas sin servicio negativas en «{r.get('escenario')}»")
                        if not (r.get("fuente") or "").strip():
                            errores.append(f"{nombre}: «{r.get('escenario')}» no tiene fuente")
                elif ruta.name == "pae.csv":
                    n += 1
                    for r in leer(ruta):
                        pae = num(r, "pae_usd")
                        if pae is None:
                            continue
                        if pae < 0:
                            errores.append(f"{nombre}: PAE negativa")
                        curva = ruta.with_name("curva_excedencia.csv")
                        puntos = [(num(x, "rp"), num(x, "perdida_usd")) for x in leer(curva)] if curva.exists() else []
                        puntos = [p for p in puntos if p[0] and p[1] is not None]
                        if len(puntos) > 1:
                            baja, alta = cotas_pae(puntos)
                            if not baja * 0.99 <= pae <= alta * 1.01:
                                avisos.append(f"{nombre}: la PAE ({pae:.4g}) está fuera de las cotas de su curva "
                                              f"({baja:.4g} a {alta:.4g}); explicar la diferencia")
            except ValueError as e:
                errores.append(f"{nombre}: valor no numérico ({e})")
    ruta = res / "06_sintesis" / "medidas.csv"
    if ruta.exists():
        n += 1
        for r in leer(ruta):
            m = r.get("medida") or "sin nombre"
            try:
                sin, con, costo = (num(r, c) for c in ("pae_sin_usd", "pae_con_usd", "costo_usd"))
                bc = num(r, "beneficio_costo")
            except ValueError as e:
                errores.append(f"medidas.csv, «{m}»: valor no numérico ({e})")
                continue
            if any(v is not None and v < 0 for v in (sin, con, costo)):
                errores.append(f"medidas.csv, «{m}»: PAE o costo negativo")
            if sin is not None and con is not None and con > sin:
                avisos.append(f"medidas.csv, «{m}»: la PAE con la medida es mayor que sin ella; error o maladaptación")
            if bc is not None and not costo:
                errores.append(f"medidas.csv, «{m}»: hay beneficio-costo sin costo")
    return n


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--estricto", action="store_true")
    a = p.parse_args()

    if not PARAMETROS.exists():
        print(f"ERROR: no existe {PARAMETROS.relative_to(RAIZ)}")
        return 1
    with PARAMETROS.open(encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        faltan_cols = [c for c in COLUMNAS if c not in (lector.fieldnames or [])]
        if faltan_cols:
            print(f"ERROR: faltan columnas en parametros.csv: {faltan_cols}")
            return 1
        filas = {r["parametro"].strip(): r for r in lector if r["parametro"].strip()}

    errores, avisos = [], []
    tipo = filas.get("tipo_analisis", {}).get("valor", "").strip()
    if "tipo_analisis" not in filas:      # contratos anteriores a diciembre de 2026
        tipo = "perdidas"
        avisos.append("falta «tipo_analisis»: se supone «perdidas»")
    con_perdidas = tipo != "indicadores"
    for k in BASE + (PERDIDAS if con_perdidas else []):
        if k == "tipo_analisis" and k not in filas:
            continue
        if k not in filas or not filas[k]["valor"].strip():
            errores.append(f"falta el parámetro obligatorio «{k}»")
    if not con_perdidas:
        for paso in ("04_linea_base", "05_escenarios"):
            for nombre in ("pae.csv", "curva_excedencia.csv"):
                for ruta in (RAIZ / "resultados" / paso).rglob(nombre):
                    errores.append(f"{ruta.relative_to(RAIZ)}: hay pérdidas, pero «tipo_analisis» es «indicadores»")
    for k, r in filas.items():
        if not con_perdidas and k in PERDIDAS and not any(r[c].strip() for c in ("valor", "fuente")):
            continue                      # fila vacía de la plantilla que este análisis no usa
        if r["estado"].strip() == "no_aplica" and r["valor"].strip():
            errores.append(f"«{k}»: «no_aplica» no lleva valor; la razón va en la fuente")
        if not r["fuente"].strip():
            errores.append(f"«{k}» no tiene fuente")
        if r["estado"].strip() not in ESTADOS:
            errores.append(f"«{k}»: estado «{r['estado']}» no válido ({sorted(ESTADOS)})")
        if r["nivel"].strip() not in NIVELES:
            errores.append(f"«{k}»: nivel «{r['nivel']}» no válido ({sorted(NIVELES)})")
        if k in ENUMS and r["valor"].strip() and r["valor"].strip() not in ENUMS[k]:
            errores.append(f"«{k}»: valor «{r['valor']}» no válido ({sorted(ENUMS[k])})")
        if r["estado"].strip() == "por_defecto":
            (errores if a.estricto else avisos).append(f"«{k}» se dejó por defecto: no citar su resultado")
        if r["estado"].strip() == "por_verificar":
            avisos.append(f"«{k}» está por verificar")

    if filas.get("dem_respaldo_usado", {}).get("valor", "").strip() == "si":
        avisos.append("se usó un DEM de respaldo: declararlo en el capítulo de datos")
    try:
        c = float(filas.get("huellas_completitud_pct", {}).get("valor", ""))
        if c < 80:
            avisos.append("completitud de las huellas menor a 80 %: las cuentas de edificios y población quedan bajas")
        elif c > 120:
            avisos.append("completitud de las huellas mayor a 120 %: posibles duplicados o sobreestimación")
    except ValueError:
        pass
    for k in filas:
        if k.startswith("amenaza_") and k.endswith("_calibrado") and filas[k]["valor"].strip() == "no":
            avisos.append(f"«{k[:-10]}» no está calibrada: no combinar con dinero")

    tablas = revisar_tablas(filas, errores, avisos)
    for m in avisos:
        print(f"AVISO: {m}")
    for m in errores:
        print(f"ERROR: {m}")
    print(f"{len(errores)} errores, {len(avisos)} avisos, {len(filas)} parámetros, {tablas} tablas revisadas.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
