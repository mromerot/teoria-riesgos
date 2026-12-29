---
short_title: Salud y clima
title: Salud y clima
---

# Salud y clima

El clima también causa pérdidas que no son daños a edificios: enfermedades, muertes y servicios de salud interrumpidos. Este capítulo adapta el molde de siete puntos ([](_molde.md)) a esos impactos. Desarrolla el **dengue** y remite el calor a [](309_calor.md).

```{important}
**Cobertura de fuentes.** El método viene de la Organización Mundial de la Salud (OMS); la evidencia regional, del IPCC; la colombiana, de dos estudios nacionales de dengue. El capítulo es **provisional**: solo se ha probado en Sincelejo, y no reemplaza a la vigilancia epidemiológica ni al criterio de las autoridades de salud.
```

## 1. Fenómeno

El clima llega a la salud por varias vías. Esta tabla ordena las que más interesan a una ciudad colombiana (criterio de organización de este libro):

| Vía | Ejemplo | Capítulo relacionado |
|---|---|---|
| Directa | Agotamiento y golpe de calor; heridas y muertes por inundación | [](309_calor.md), [](305_inundacion.md) |
| Vectores | Dengue y malaria, por temperatura, lluvia y agua almacenada | Este capítulo |
| Agua y alimentos | Diarrea tras una inundación o por falta de agua | [](305_inundacion.md), [](308_sequia.md) |
| Aire | Humo de incendios | [](310_incendios.md) |
| Servicios | Hospital inundado, sin energía o sin acceso | [](../04_vulnerabilidad/44_infraestructura_critica.md) |

El IPCC incluye entre los riesgos clave de Centro y Suramérica el aumento de epidemias, sobre todo de enfermedades transmitidas por vectores, y lo identifica en el noroccidente del continente {cite:p}`castellanos2022central`.

En los perfiles de UNDRR ([](../01_conceptos/16_hips_undrr.md)), el dengue es BI0207 y las enfermedades transmitidas por vectores, BI0108 {cite:p}`undrr2025hips`.

## 2. Amenaza: cuándo el clima favorece al dengue

El dengue lo transmite sobre todo el mosquito *Aedes aegypti*. Una forma de medir la amenaza es el **número básico de reproducción** (R0): cuántos casos nuevos produce un caso en una población sin inmunidad. Si es mayor a 1, la transmisión puede crecer.

Para el noroccidente de Suramérica, el R0 medio por condiciones climáticas pasó de 1,85 en 1950–1954 a 2,40 en 2016–2020, un aumento de 30 % {cite:p}`castellanos2022central`. El clima se volvió más favorable, pero eso no equivale a 30 % más casos: también cuentan la inmunidad, el control del vector y las condiciones de la vivienda.

### El Niño y el dengue en Colombia

Dos estudios nacionales coinciden en la dirección del efecto:

- **2007–2017.** Los casos aumentan con El Niño y disminuyen con La Niña, sobre todo en las regiones Andina y Pacífica. El efecto se explica por más temperatura y **menos** lluvia. La asociación cambia en el tiempo y el espacio, y por eso no se puede extrapolar de un lugar a otro {cite:p}`munoz2021dengue`.
- **2013–2023.** En 1044 municipios y con 455 329 casos confirmados, un aumento de 1,24 °C en la temperatura del mar en la región El Niño 3 elevó en 6,9 puntos porcentuales la probabilidad de un exceso de casos (intervalo de confianza de 95 %: 5,6 a 8,3) {cite:p}`gutierrez2026dengue`. Las pruebas de robustez del estudio señalan sesgo residual, y los datos vienen de vigilancia pasiva, con subregistro.

La relación negativa con la lluvia es contraria a lo que se suele suponer. Una explicación posible, que hay que verificar localmente, es que la sequía lleva a guardar agua en los hogares, donde se cría el mosquito.

## 3. Exposición

La exposición es la población que vive donde el vector puede transmitir. Para una ciudad:

1. **Altitud y temperatura.** Delimitar la zona apta para el vector. El IPCC recoge estudios que proyectan el desplazamiento de *Aedes aegypti* a mayores altitudes, con más población en riesgo {cite:p}`castellanos2022central`. En una ciudad de ladera, ese límite puede cruzar la ciudad.
2. **Población por manzana**, con edad ([](../04_vulnerabilidad/41_exposicion.md)).
3. **Casos por barrio**, si la secretaría de salud los entrega agregados.

```{warning}
**Datos sensibles.** Los registros de salud son datos personales sensibles. El análisis trabaja con conteos agregados, nunca con casos individuales ni direcciones, y sus archivos no se versionan.
```

## 4. Vulnerabilidad y capacidad del sistema de salud

- **Población:** edad, embarazo, enfermedades previas, inmunidad y acceso a servicios.
- **Vivienda y servicios:** almacenamiento de agua por suministro intermitente, recolección de residuos, hacinamiento. Son las condiciones que más conectan este capítulo con [](../04_vulnerabilidad/43_vulnerabilidad_social.md).
- **Sistema de salud:** la OMS pide evaluar por separado la capacidad actual de los servicios, y advierte que la mayoría de los programas de vigilancia y control se diseñaron con un clima estable {cite:p}`who2021vaa`.

## 5. Riesgo: la evaluación en seis pasos de la OMS

La OMS propone una evaluación de vulnerabilidad y adaptación en seis pasos {cite:p}`who2021vaa`. La tercera columna los conecta con el flujo del libro (criterio propio):

| Paso de la OMS | Qué hace | Paso del libro |
|---|---|---|
| 1. Planear | Alcance, actores, resultados de salud prioritarios | Alcance ([](../02_metodologia/21_flujo_general.md)) |
| 2. Vulnerabilidad | Carga actual, relación entre clima y enfermedad, población vulnerable, línea base | Datos y línea base |
| 3. Capacidad | Qué puede hacer hoy el sistema de salud | Riesgos clave: capacidad ([](#riesgos-clave)) |
| 4. Riesgo futuro | Carga adicional por el clima, cualitativa o cuantitativa | Escenarios ([](../02_metodologia/23_escenarios_climaticos.md)) |
| 5. Adaptación | Priorizar medidas, recursos, costos de actuar y de no actuar | Medidas ([](../05_sintesis/54_medidas_adaptacion.md)) |
| 6. Síntesis | Integrar en planes y repetir | Seguimiento |

**No hace falta un modelo para empezar.** La OMS acepta estimaciones cualitativas con juicio experto cuando los datos no alcanzan {cite:p}`who2021vaa`. Su ejemplo muestra el razonamiento: si un programa de control reduciría 20 % los casos de malaria y el calentamiento los aumentaría 10 %, la reducción real será menor que la esperada {cite:p}`who2021vaa`. Se debe comparar siempre con la tendencia **sin** cambio climático.

### Un análisis mínimo para una ciudad

Es criterio de método de este libro. Se probó en Sincelejo en diciembre de 2026 y se corrigió con lo aprendido.

1. **Serie.** Casos por semana, de al menos diez años, por municipio de **ocurrencia**. Mostrar al lado los totales por residencia y por notificación: una ciudad que atiende a sus vecinos notifica muchos más casos de los que ocurren en ella.
2. **Contraste.** Comparar un corte de la serie con una cifra que haya publicado la autoridad de salud, antes de seguir.
3. **Clima.** Temperatura, lluvia y ONI del mismo periodo.
4. **Canal endémico.** Por defecto, el percentil 75 del mismo mes en los **demás** años, sin el que se evalúa. Es un criterio retrospectivo para analizar, no el canal oficial con el que se declara un brote.
5. **Correlación con rezagos**, después de restar el promedio de cada mes. En Colombia, los rezagos de lluvia y temperatura con los casos son de meses y cambian por región {cite:p}`munoz2021dengue`: se calculan, no se copian.
6. **Exceso por fase.** Proporción de meses sobre el canal en El Niño, neutros y La Niña.
7. **Significancia.** Los meses de un brote no son independientes. Usar una prueba que conserve esa inercia, como desplazar una serie frente a la otra, y decir **cuántos brotes** hay además de cuántos meses.
8. **Sensibilidad.** Quitar por turnos **cada** año de brote, no solo el mayor, y cambiar el rezago.

**Si no aparece relación.** Se informa como «no se detecta con estos datos», que no es lo mismo que «no existe». Un solo municipio rara vez reúne brotes suficientes, y los estudios nacionales promedian cientos. Un resultado nulo también decide: impide anunciar un brote solo porque llegó El Niño.

```{note}
**Observación propia ([Sincelejo, 2007–2025](https://mromerot.github.io/sincelejo/book/analisis/dengue/f-clima)).** En 228 meses hubo solo cinco años de brote, repartidos entre El Niño, La Niña y meses neutros. Ninguna de las 39 combinaciones de variable y rezago resultó distinguible del azar. En 2022, la serie por notificación tenía 3458 casos, y por ocurrencia, 1812.
```

El resultado es un **riesgo relativo**, no una pérdida en dinero. No se suma a la PAE de otras amenazas ([](../05_sintesis/51_sintesis_multiamenaza.md)).

## 6. Clima

El IPCC recoge una estimación para Colombia de **97 400 a 317 000 casos adicionales** de dengue, según el nivel de calentamiento (1,5 o 3,7 °C) y el periodo {cite:p}`castellanos2022central`. La cifra no considera vacunas ni cambios socioeconómicos, así que sirve para dar escala y no como pronóstico.

Las proyecciones de temperatura son más confiables que las de lluvia ([](../02_metodologia/23_escenarios_climaticos.md)). Un análisis futuro de dengue debe apoyarse primero en la temperatura y mostrar la lluvia como fuente de incertidumbre.

## 7. Datos y medidas

### Datos

| Fuente | Qué ofrece | Límite |
|---|---|---|
| SIVIGILA (Instituto Nacional de Salud) {cite:p}`ins2026sivigila` | Microdatos abiertos por año y evento (210 dengue, 220 dengue grave), en archivos `Datos_<año>_<código>.xlsx`. Se conservan **solo conteos** por municipio y semana | Vigilancia pasiva: subregistro, y más confirmación en años de brote {cite:p}`gutierrez2026dengue` |
| IDEAM | Temperatura y lluvia por estación | Vacíos y pocas estaciones urbanas |
| NOAA, índice ONI {cite:p}`noaa2026oni` | Fase de El Niño y La Niña | Escala del Pacífico, no local |
| Secretaría de salud municipal | Casos por barrio, índices de infestación | Por convenio; solo agregados |

### Medidas según la Ley 1523

| Proceso | Medida | Fuente |
|---|---|---|
| Conocimiento | Integrar clima y vigilancia epidemiológica; sistemas de alerta y observatorios de clima y salud | {cite:p}`castellanos2022central` |
| Reducción | Suministro de agua continuo, gestión de residuos, mejora de vivienda, control del vector | criterio de método |
| Manejo | Activar control vectorial y capacidad hospitalaria cuando se anuncia El Niño | criterio de método, a partir de {cite:p}`munoz2021dengue,gutierrez2026dengue` |

Para el calor, el Plan Decenal de Salud Pública 2022–2031 pide que los territorios creen alertas tempranas frente a amenazas que el cambio climático agrava {cite:p}`salazarceballos2025sistema`. Un umbral de alerta debe definirse con datos locales: ver [](309_calor.md).

### Incertidumbres

- Correlación no es causa: urbanización, inmunidad y campañas de control cambian al mismo tiempo que el clima.
- El cambio de serotipo dominante produce brotes que el clima no explica.
- Un promedio municipal oculta las diferencias entre barrios y entre altitudes.

## Pendiente

- Repetir el análisis mínimo en una ciudad andina, donde los estudios nacionales ubican la señal más fuerte.
- Definir el canal con el protocolo oficial del INS y comparar.
- Verificar en la fuente primaria la cifra de casos adicionales que cita el IPCC (Colón-González et al., 2018).
- Desarrollar la malaria, la leptospirosis y las enfermedades de origen hídrico.
- Conseguir una función de mortalidad por calor estimada para ciudades de Colombia.
