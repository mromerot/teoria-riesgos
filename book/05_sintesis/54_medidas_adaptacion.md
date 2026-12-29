---
title: Medidas de adaptación
---

# Evaluar medidas de adaptación

El análisis de riesgo dice cuánto se puede perder. Este capítulo responde lo siguiente: qué medidas reducen esa pérdida, cuánto, a qué costo y qué riesgo queda. Parte de los [riesgos clave](#riesgos-clave) y termina en una comparación que ayuda a decidir, pero no decide.

## 1. Qué cambia cada medida

Una medida se evalúa repitiendo el cálculo del riesgo con el componente que modifica {cite:p}`ingeniar2021medidas`.

| Tipo de medida | Qué modifica en el modelo | Ejemplo |
|---|---|---|
| Reforzar o elevar | Vulnerabilidad: la función de daño | Vivienda palafítica, reforzamiento de techos |
| Reubicar u ordenar el territorio | Exposición: el inventario | Traslado, restricción de uso del suelo |
| Obra de protección | Amenaza, hasta su periodo de diseño | Dique |
| Protección financiera | Solo la pérdida neta de quien responde | Seguro, crédito contingente |
| Alerta y respuesta | Impactos durante y después del evento | Evacuación, restitución de servicios |

En Colombia las medidas se organizan además por proceso de la Ley 1523: conocimiento, reducción y manejo {cite:p}`ley1523`. Los dos ejes son compatibles: uno dice quién la gestiona y el otro, cómo entra al modelo.

Cada medida actúa sobre un tramo de la curva de excedencia. Un dique contiene los eventos menores que su diseño, pero siempre puede ser rebasado; por eso se necesita un conjunto de medidas y no una sola {cite:p}`ingeniar2021medidas`.

Para las soluciones basadas en la naturaleza en ciudades, el Banco Mundial publica una herramienta de identificación de oportunidades con datos globales {cite:p}`gfdrr2026nbsos`. Sirve para ubicar opciones en etapas tempranas; el efecto sobre la PAE hay que calcularlo aparte.

## 2. Procedimiento

1. **Partir de un riesgo clave** y de su objetivo: qué se quiere reducir y hasta dónde.
2. **Listar opciones con los actores**, incluida la de no hacer nada, que es la línea de comparación.
3. **Filtrar por factibilidad** técnica, legal, social e institucional. CLIMAAX sugiere priorizar por costo-efectividad, factibilidad, impacto y preferencias {cite:p}`climaax2025handbook`.
4. **Recalcular el riesgo** con cada medida y con combinaciones, en el clima actual y en los futuros.
5. **Comparar** beneficio, costo, riesgo residual y quién gana o pierde.
6. **Probar la decisión** contra los supuestos (sección 5).
7. **Asignar responsable, financiación e indicadores**, y llevar la medida al [plan municipal](53_pmgrd.md).

La guía de GIZ advierte que una evaluación preliminar como esta no basta para diseñar un plan: puede hacer falta modelación detallada y espacial, análisis multicriterio, de costo-beneficio o de costo-efectividad {cite:p}`zebisch2023climate`.

## 3. Beneficio y costo

El beneficio anual de una medida es la pérdida que evita:

$$
B = \mathrm{PAE}_{\text{sin medida}} - \mathrm{PAE}_{\text{con medida}}
$$

Si $B$ es constante durante la vida útil $N$ y la tasa de descuento es $r$, su valor presente es:

$$
VP(B) = B \cdot \frac{1-(1+r)^{-N}}{r}
$$

La relación beneficio-costo es $VP(B)/VP(C)$, donde $C$ incluye inversión y mantenimiento. Conviene cuando es mayor que 1.

```{warning}
CLIMADA reporta la razón inversa, costo sobre beneficio, y allí conviene cuando es **menor** que 1 {cite:p}`climada2025docs`. Hay que decir siempre cuál se usa.
```

**Tasa de descuento.** Para la inversión pública en Colombia, la Resolución 1092 de 2022 del DNP adopta una tasa social del 9 % efectiva anual en términos reales. Para proyectos ambientales fija tasas según el horizonte de evaluación: 9,5 % de 0 a 5 años, 6,4 % de 6 a 25 y 3,5 % desde 26 {cite:p}`dnp2022resolucion1092`. Conviene comprobar la vigencia y la forma de aplicarla antes de formular un proyecto, y mostrar el resultado con más de una tasa.

### Ejemplo con datos inventados

Un barrio tiene estas pérdidas por inundación, en miles de millones de pesos: 2 (periodo de retorno de 10 años), 6 (25), 12 (50), 20 (100) y 45 (500). Con la regla del trapecio, la PAE es 0,93. Se comparan tres medidas con vida útil de 30 años:

- **Dique** con diseño de 50 años: sin pérdidas hasta ese evento y pérdida completa por encima. Cuesta 4,0.
- **Elevar viviendas:** reduce 40 % la pérdida de todos los eventos. Cuesta 3,0.
- **Reubicar:** retira 25 % de la pérdida de todos los eventos. Cuesta 3,5.

| Medida | PAE residual | Reducción | Beneficio/costo, $r$ = 9 % | Beneficio/costo, $r$ = 3,5 % |
|---|---|---|---|---|
| Dique | 0,51 | 45 % | 1,08 | 1,93 |
| Elevar viviendas | 0,56 | 40 % | 1,27 | 2,28 |
| Reubicar | 0,70 | 25 % | 0,68 | 1,22 |

El ejemplo deja tres lecciones:

- **La medida que más reduce no es la que más rinde.** El dique evita más pérdida; elevar viviendas da más por peso invertido.
- **La tasa puede cambiar la decisión.** Reubicar no se paga al 9 % y sí al 3,5 %.
- **La PAE esconde el evento extremo.** Con el dique, la pérdida de 500 años sigue siendo 45. Con las viviendas elevadas baja a 27.

Si las frecuencias aumentan 50 % con el clima futuro, la PAE sin medidas sube a 1,40 y el dique, diseñado para 50 años, pasa a proteger solo hasta 33.

### Lo que el costo-beneficio no ve

Reubicar puede ser la única opción que evita muertes aunque pierda en la tabla. La PAE de daño directo no incluye vidas, salud, ingresos perdidos ni ecosistemas ([](../02_metodologia/22_probabilista_pae.md)), y como suma dinero favorece proteger lo que más vale, no a quien es más vulnerable. Por eso la comparación debe mostrar también personas protegidas, distribución de beneficios y efectos secundarios. El IPCC reporta evidencia creciente de *mala adaptación*, es decir, respuestas que aumentan el riesgo o lo trasladan a otros {cite:p}`oneill2022key`.

## 4. Límites de la adaptación y riesgo residual

El estudio de adaptación para la Estrategia E2050 de Colombia calculó la PAE frente a montos crecientes de inversión, para el clima base y cinco futuros {cite:p}`ingeniar2021medidas`. Las curvas se aplanan en un **límite de adaptación** con dos rasgos: las variaciones del clima futuro dejan de cambiar de forma sensible el riesgo, y gastar más ya no reduce la pérdida. Lo que queda es el **riesgo residual**. El límite depende de las medidas consideradas: con otras, cambia.

El IPCC distingue dos tipos de límite {cite:p}`oneill2022key`:

- **Blando:** puede moverse si aparecen más opciones. Sus principales causas son financieras, institucionales y de política.
- **Duro:** ya no hay acciones adicionales posibles.

### El caso colombiano: inundación en vivienda de bajos ingresos

| Dato del estudio {cite:p}`ingeniar2021medidas` | Valor |
|---|---|
| Viviendas en riesgo consideradas | Cerca de 450.000 |
| PAE en el clima base | 106.519 millones de pesos |
| PAE según el clima futuro | De 85.330 (RCP 8.5) a 117.289 (RCP 4.5) |
| Límite de adaptación | Inversión del orden de 6,5 billones de pesos |
| Meta propuesta (mitad del beneficio máximo) | 2,8 billones: 190.000 viviendas palafíticas, 15.000 protegidas y 3.500 reubicadas |

El riesgo por inundación no sube en todos los futuros: baja en tres de los cinco. El estudio advierte que el efecto del cambio climático no puede generalizarse como nocivo para todas las amenazas, y también que el riesgo actual ya es alto y justifica intervenir hoy {cite:p}`ingeniar2021medidas`. Los autores llaman «esencialmente arbitrario» a su procedimiento para fijar metas, porque no incluye un proceso completo de decisión.

```{note}
**Cálculo propio, no del estudio.** Aunque la inversión de 2,8 billones eliminara *toda* la PAE del clima base durante 50 años, el beneficio valdría hoy cerca de 1,2 billones con una tasa del 9 % y 2,5 billones con una del 3,5 %. Contando solo esa pérdida, no se paga. No es un argumento contra la medida: muestra que su justificación depende de lo que la PAE no cuenta, como vidas, salud, ingresos y equidad, y que hay que documentarlo.
```

## 5. Decidir con incertidumbre profunda

Hay incertidumbre profunda cuando no se puede asignar una probabilidad confiable a los futuros posibles. En ese caso no se busca la medida óptima para un futuro, sino la que funciona de forma aceptable en la mayoría.

La **toma robusta de decisiones** organiza el problema en cuatro elementos: incertidumbres (X), acciones (L), modelo (R) y métricas de éxito (M). Sus pasos son enmarcar, simular, explorar, comparar e iterar {cite:p}`lempert2019robust,ingeniar2021medidas`. El estudio E2050 la combina con la ingeniería de control del riesgo, que prueba muchas combinaciones de medidas y conserva las que más reducen el riesgo a menor costo {cite:p}`bernal2021dealing,ingeniar2021medidas`.

Una ciudad sin capacidad para esa modelación puede aplicar la misma idea con una matriz pequeña (criterio de método de este libro):

1. Elegir de tres a cinco futuros distintos, sin promediarlos ([](../02_metodologia/23_escenarios_climaticos.md)).
2. Calcular el beneficio-costo y el riesgo residual de cada estrategia en cada futuro.
3. Marcar en cuántos futuros cumple la meta y cuál es su peor resultado.
4. Preferir la que cumple en más futuros y evita un peor caso inaceptable.
5. Anotar qué señal obligaría a cambiar de estrategia, y vigilarla.

Con frecuencia ganan las opciones de **bajo arrepentimiento**, que sirven sea cual sea el futuro {cite:p}`climaax2025handbook`, y las que se implementan **por etapas**.

## 6. Protección financiera del riesgo residual

La protección financiera no evita el daño directo: da liquidez y limita la pérdida neta {cite:p}`ingeniar2021medidas`. La práctica usual es ordenar los instrumentos por capas de la curva de excedencia:

| Capa | Instrumento habitual |
|---|---|
| Eventos frecuentes, pérdidas bajas | Reducción del riesgo y presupuesto propio |
| Eventos intermedios | Fondos de reserva y crédito contingente |
| Eventos raros, pérdidas altas | Transferencia: seguros y reaseguros |
| Eventos extremos | Riesgo residual, declarado |

Para practicar cómo se estructura un fondo entre varias amenazas o territorios, el Insurance Development Forum y el Banco Mundial ofrecen una herramienta educativa abierta {cite:p}`idfpooling`.

## 7. Qué debe entregar este paso

- Lista de opciones consideradas, incluidas las descartadas y la razón.
- Por medida: qué componente modifica, PAE con y sin ella, costo, vida útil, tasa y relación beneficio-costo.
- Resultado en cada futuro analizado, no solo en uno.
- Riesgo residual en PAE y en pérdida extrema.
- Beneficios y perjuicios no monetarios, y a quién le corresponden.
- Responsable, fuente de financiación, indicador y señal de revisión.

## Pendiente

- Leer completos Lempert (2019) y Bernal et al. (2021), que aquí se citan a través del estudio E2050.
- Confirmar en el DNP la vigencia de la Resolución 1092 y si las tasas ambientales se aplican por tramos o por horizonte total.
- Añadir costos unitarios de medidas en Colombia con fuente y año.
- Convertir el ejemplo en un cuaderno ejecutable y probarlo con la inundación de Cali.
- CLIMADA anuncia una reescritura de su módulo de medidas: revisar la versión antes de usarlo.
