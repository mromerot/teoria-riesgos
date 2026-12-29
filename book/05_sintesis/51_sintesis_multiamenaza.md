---
title: Síntesis multiamenaza
---

# Síntesis multiamenaza

Al final de un análisis urbano hay un resultado por amenaza, cada uno con su unidad y su método. Este capítulo explica qué operaciones son válidas entre ellos.

## 1. Tres tipos de resultado

CLIMAAX distingue tres salidas de un análisis de riesgo: un índice de riesgo (por ejemplo, de sequía), un daño económico (por ejemplo, de inundación costera) y una población expuesta {cite:p}`climaax2025handbook`. Los capítulos de amenaza de este libro producen esos mismos tipos:

| Tipo de resultado | Unidad | Amenazas que lo usan en este libro | Operación válida |
|---|---|---|---|
| **Pérdida probabilista** | Dinero por año (PAE) y pérdida con periodo de retorno | Sismo, inundación, ciclones, tsunami, volcanes ([](../02_metodologia/22_probabilista_pae.md)) | Sumar entre amenazas la PAE; comparar |
| **Exposición a clases o umbrales** | Elementos o personas dentro de una clase | Movimientos en masa, erosión | Contar y comparar; no convertir en dinero |
| **Riesgo relativo (zonificación)** | Clases de riesgo dentro del área | Incendios, sequía, calor | Ordenar dentro del área; no comparar entre ciudades |

## 2. Qué se puede combinar

La clasificación anterior es criterio de método de este libro. Tres reglas se desprenden de ella.

1. **La PAE se suma entre amenazas** porque es un valor esperado en la misma unidad, y el valor esperado de una suma es la suma de los valores esperados. El Atlas presenta una pérdida anual esperada multiamenaza, en millones de pesos y en ‰ del valor expuesto {cite:p}`ungrd2019atlas`. Para usarla hay que haber estimado todas las amenazas sobre el mismo inventario de exposición y con el mismo valor de reposición ([](../04_vulnerabilidad/41_exposicion.md)). Si varias amenazas comparten el detonante y pueden dañar el mismo elemento en el mismo evento (lluvia, flujo de detritos y crecida), el estudio de Chen et al. toma la mayor pérdida por elemento y no la suma {cite:p}`chen2016integrating`; ver [](../01_conceptos/14_riesgo_multiamenaza.md).
2. **La pérdida máxima probable no se suma.** Los eventos de periodo de retorno dado de amenazas distintas no ocurren a la vez. Sumar los PML de 500 años de cada amenaza sobrestima la pérdida de un solo año. El Atlas reporta el PML por amenaza para cada departamento {cite:p}`ungrd2019atlas`, y lo hace por separado.
3. **Un índice relativo no se mezcla con dinero.** Un mapa de clases de riesgo de incendio no puede sumarse a una PAE. Lo que sí se puede hacer es superponer mapas para ver coincidencias.

## 3. Probabilidad de excedencia

Los periodos de retorno se traducen a la probabilidad de ocurrencia en la vida útil o en un horizonte. El Atlas lo ilustra con tres pérdidas probables: la de 100 años tiene 39,4 % de probabilidad de ser superada en 50 años, la de 250 años 18 % y la de 500 años 10 % {cite:p}`ungrd2019atlas`. Presentar los tres umbrales junto a la PAE ayuda a que quien decide vea que un riesgo con PAE baja puede tener pérdidas máximas grandes (ver las islas en [](../03_amenazas/311_ciclones.md)).

## 4. Cascadas y eventos compuestos

Los análisis por amenaza asumen eventos independientes. En la realidad, un detonante activa varias amenazas ([](../03_amenazas/index.md)). La síntesis debe revisar al menos estas cadenas:

| Cadena | Dónde se trata |
|---|---|
| Sismo → tsunami, movimientos en masa, licuefacción | [](../03_amenazas/301_sismo.md), [](../03_amenazas/303_tsunami.md), [](../03_amenazas/304_mov_masa.md) |
| Lluvia intensa → inundación, movimientos en masa, erosión fluvial | [](../03_amenazas/305_inundacion.md), [](../03_amenazas/307_erosion_fluvial.md) |
| Ciclón → viento, marea de tormenta y lluvia | [](../03_amenazas/311_ciclones.md) |
| Sequía y calor → incendios | [](../03_amenazas/308_sequia.md), [](../03_amenazas/310_incendios.md) |

En el capítulo de calor se cita un estudio de extremos secos y cálidos compuestos en la cuenca del Orinoco {cite:p}`arias2025compound`. Como criterio de método, cuando no hay un modelo conjunto, la síntesis debe indicar qué cascadas no se cuantificaron en lugar de dar a entender que el riesgo total está completo.

(riesgos-clave)=
## 5. Priorizar: riesgos clave

Un resultado grande no siempre es el más prioritario. CLIMAAX interpreta los resultados del cálculo en su contexto local para separar los **riesgos clave**, que pasan a la gestión, de los menos urgentes, que pasan a seguimiento {cite:p}`climaax2025handbook`. La evaluación se apoya en tres criterios que se influyen entre sí y se revisan de forma iterativa.

| Criterio | Qué mira {cite:p}`climaax2025handbook` | De dónde sale en este libro |
|---|---|---|
| **Severidad**, actual y futura | Magnitud o frecuencia, consecuencias irreversibles, potencial de cascada | PAE, pérdida máxima y personas expuestas; cascadas de la sección 4; cálculo repetido con [](../02_metodologia/23_escenarios_climaticos.md) |
| **Urgencia** | Rapidez del cambio, inicio súbito o lento, persistencia, momento en que ocurre | Diferencia entre severidad actual y futura; estacionalidad de la amenaza |
| **Capacidad** | Recursos financieros, humanos, físicos, naturales y sociales para afrontar, adaptarse o transformar; medidas existentes o planeadas | [](../04_vulnerabilidad/43_vulnerabilidad_social.md), plan municipal vigente y consulta con los actores |

El IPCC usa una lógica parecida para reconocer un riesgo clave: magnitud de las consecuencias, probabilidad, características temporales y capacidad de responder. No fija pesos: su influencia relativa depende del caso, pero en general el riesgo es mayor cuantos más criterios se cumplen {cite:p}`oneill2022key`.

### Procedimiento

1. **Listar los riesgos** con la forma «consecuencia para un sistema por una amenaza» (por ejemplo, pérdida de vivienda por inundación fluvial). Una misma amenaza puede dar varios riesgos.
2. **Revisar que no falte ninguno.** Los ocho riesgos clave representativos del IPCC sirven de lista de control: costas bajas, ecosistemas, infraestructura y servicios críticos, nivel de vida, salud, seguridad alimentaria, seguridad hídrica, y paz y movilidad {cite:p}`oneill2022key`. Los que no se analizaron se declaran.
3. **Calificar la severidad** actual y la futura por separado, con personas expertas y los resultados del análisis.
4. **Calificar la urgencia y la capacidad**, y anotar la razón de cada calificación.
5. **Contrastar con la tolerancia de la comunidad.** La guía de GIZ separa riesgos *aceptables* (no se piden medidas adicionales), *tolerables* (se piden, pero no a cualquier costo) e *intolerables* (se piden con urgencia aunque el costo sea alto), con un grupo representativo de actores {cite:p}`zebisch2023climate`. Este paso no lo reemplaza el cálculo.
6. **Asignar la prioridad.** Para GIZ son urgentes los riesgos que las personas expertas consideran severos y que la comunidad percibe como intolerables {cite:p}`zebisch2023climate`.

### Escala y regla de decisión

CLIMAAX ofrece un protocolo y una plantilla de tablero para la calificación {cite:p}`climaax2025handbook`. Si se prefiere una versión corta, este libro propone la siguiente, que es criterio de método propio y debe acordarse con los actores antes de calificar:

| Nivel | Severidad | Urgencia | Capacidad |
|---|---|---|---|
| 1 | Daño menor y recuperable | Sin cambio esperado en el horizonte | Alta: medidas en marcha y con recursos |
| 2 | Daño moderado, un solo sector | Cambio lento | Media: medidas planeadas o parciales |
| 3 | Daño alto o varios sectores | Aumento claro en el horizonte del plan | Baja: planes sin recursos |
| 4 | Muertes, daño irreversible o en cascada | Ya ocurre o aumenta rápido | Muy baja: sin medidas |

- **Prioridad muy alta:** severidad 4 (actual o futura) con urgencia o capacidad en 3 o 4.
- **Prioridad alta:** severidad 3 o 4 que no cumple lo anterior.
- **Seguimiento:** severidad 1 o 2 con urgencia 3 o 4.
- **Prioridad baja:** el resto.
- Un riesgo calificado como intolerable en el paso 5 sube al menos a prioridad alta.

No se promedian los tres criterios: son escalas ordinales, y un promedio escondería un riesgo mortal detrás de una buena capacidad.

### Ejemplo con datos inventados

| Riesgo | Severidad actual | Severidad futura | Urgencia | Capacidad | Tolerancia | Confianza | Prioridad |
|---|---|---|---|---|---|---|---|
| Muertes por avenida torrencial | 4 | 4 | 4 | 3 | Intolerable | Media | Muy alta |
| Daño a vivienda por inundación | 3 | 3 | 3 | 2 | Tolerable | Alta | Alta |
| Estrés por calor en el trabajo | 2 | 2 | 4 | 3 | Tolerable | Media | Seguimiento |
| Pérdida de playa por erosión | 1 | 2 | 2 | 3 | Aceptable | Baja | Baja |

La columna **confianza** indica qué tanto depende la calificación de datos globales o de un solo modelo. Una confianza baja no rebaja la prioridad: señala dónde conviene invertir primero en conocimiento. Las medidas para los riesgos de prioridad alta y muy alta se evalúan en [](54_medidas_adaptacion.md).

## 6. Comunicar y monitorear

CLIMAAX señala que estimar primero el riesgo actual sirve de línea base para seguir las tendencias en el paso de monitoreo y evaluación {cite:p}`climaax2025handbook`. Por eso cada informe debe guardar: la versión de los datos, el inventario de exposición, el escenario usado y la fecha. Los resultados de matriz o de zonificación son relativos al área estudiada ({cite:p}`climaax2025handbook`; ver [](../04_vulnerabilidad/43_vulnerabilidad_social.md)), y los informes deben decirlo.

## Pendiente

- Verificar cómo el Atlas agrega la PAE multiamenaza (suma directa o ajustes por traslape de eventos).
- Probar la escala de riesgos clave con actores de una ciudad y compararla con el tablero de CLIMAAX, cuya plantilla no se ha revisado.
- Documentar el método de CLIMADA para combinar riesgos de varias amenazas sobre una misma exposición.
