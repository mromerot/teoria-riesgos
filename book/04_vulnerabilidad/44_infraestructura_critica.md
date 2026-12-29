---
title: Infraestructura crítica y servicios
---

# Infraestructura crítica y servicios

Una subestación inundada deja sin luz a barrios que nunca se mojaron. Este capítulo explica cómo analizar las redes y las instalaciones de las que depende la ciudad: su daño físico y, sobre todo, la **interrupción del servicio**.

## 1. Qué es

La infraestructura crítica son los activos y servicios esenciales para que funcionen la sociedad y la economía. El marco abierto GlobalInfraRisk, de la Universidad Libre de Ámsterdam con apoyo del GFDRR, los agrupa en siete sistemas: transporte, energía, agua, residuos, telecomunicaciones, educación y salud {cite:p}`globalinfrarisk`. La clasificación viene de una base mundial de 39 tipos de infraestructura tomados de OpenStreetMap {cite:p}`nirandjan2022spatially`.

Para una ciudad se distinguen dos preguntas (criterio de este libro):

| Pregunta | Unidad de análisis | Resultado |
|---|---|---|
| ¿Cuánto cuesta repararla? | El activo: un tramo de vía, un hospital | Daño físico y PAE |
| ¿A quién deja sin servicio y por cuánto tiempo? | La red: nodos, enlaces y dependencias | Personas sin servicio, horas o días |

La segunda suele importar más para decidir, y es la que falta en la mayoría de los análisis basados en edificios.

## 2. Daño físico

El procedimiento es el mismo de las edificaciones ([](42_funciones_dano.md)), con tres diferencias {cite:p}`globalinfrarisk`:

1. **Geometría.** Una vía es una línea y una planta es un área. El daño se calcula sobre la longitud o la superficie afectada, según la intensidad de cada tramo.
2. **Funciones propias.** Hay una base de más de 1250 curvas de vulnerabilidad y fragilidad para infraestructura, ante inundación, sismo, viento y deslizamiento {cite:p}`nirandjan2024physical`. Buena parte viene de países de ingreso alto {cite:p}`globalinfrarisk`: en Colombia se usan con análisis de sensibilidad.
3. **Valor máximo.** No hay valores universales; se recomienda definirlos con datos locales {cite:p}`globalinfrarisk`.

El riesgo se integra igual, como área bajo la curva de excedencia ([](../02_metodologia/22_probabilista_pae.md)).

A escala mundial, cerca de 27 % de los activos viales y férreos está expuesto a al menos una amenaza, y las inundaciones superficiales y fluviales explican alrededor de 73 % del daño anual esperado {cite:p}`koks2019global`. Para una ciudad, el dato sugiere empezar por la inundación, y comprobarlo con su propia historia.

## 3. Interrupción del servicio

Este procedimiento es criterio de método del libro. Es un tamizaje, no un modelo de ingeniería de la red:

1. **Inventario.** Instalaciones y redes por sistema, con su operador. Marcar las que no tienen reemplazo.
2. **Exposición.** Qué elementos caen en cada escenario de amenaza, incluidos los **accesos**: un hospital seco sin vía también deja de atender.
3. **Umbral de falla.** Con qué intensidad deja de funcionar cada elemento. Puede ser menor que la que causa un daño costoso: una vía se cierra con poca agua.
4. **Área de servicio.** Cuántas personas dependen de cada elemento. Si el operador no la entrega, se aproxima por cercanía y se declara.
5. **Dependencias.** Qué necesita cada elemento para operar: el bombeo necesita energía; el hospital, agua, energía y acceso. Buscar la **falla común**: el elemento que, al caer, apaga varios que parecían independientes.
6. **Propagación.** Quitar los elementos que fallan y recorrer las dependencias. El cuaderno [](../03_amenazas/314_riesgos_cascada.ipynb) lo muestra con una red inventada.
7. **Duración.** Estimar con el operador el tiempo de recuperación, que incluye reparar **y volver a arrancar**: un acueducto debe llenar tanques y presurizar redes después de que vuelve la energía. El resultado se expresa en **personas-día sin servicio**.

8. **Punto débil.** Informar el peor resultado por zona junto al promedio. Los indicadores de robustez y recuperación del agua están en [](../03_amenazas/308_sequia.md).

GlobalInfraRisk también propone medir en unidades distintas del dinero: capacidad de generación perdida, población afectada por la interrupción {cite:p}`globalinfrarisk`.

| Sistema | Qué mirar primero en una ciudad (criterio de método) |
|---|---|
| Agua | Bocatoma, planta, bombeo y tanques; energía de respaldo; horas de autonomía ([](../03_amenazas/308_sequia.md)) |
| Energía | Subestaciones y respaldo de los servicios esenciales |
| Transporte | Puentes y accesos únicos |
| Salud | Hospitales, su acceso, agua y energía ([](../03_amenazas/322_salud_clima.md)) |
| Educación | Escuelas, y su uso como albergue |
| Telecomunicaciones | Antenas y centros de emergencia con respaldo |
| Residuos | Relleno sanitario y su vía de acceso |

```{warning}
No se suma el costo de reparar con el de la interrupción sin revisar que no se cuente dos veces, y las personas-día no se suman a la PAE en dinero ([](../05_sintesis/51_sintesis_multiamenaza.md)).
```

## 4. Datos

| Fuente | Qué ofrece | Límite |
|---|---|---|
| Operadores de servicios | Red real, áreas de servicio, historia de fallas | Por convenio; información sensible |
| OpenStreetMap | Vías, hospitales, escuelas, subestaciones, torres | Voluntaria: los países de ingreso bajo aportan solo 3,3 % de los elementos mundiales {cite:p}`globalinfrarisk`. Revisar la completitud ([](41_exposicion.md)) |
| Entidades nacionales | Inventarios de vías, prestadores de salud y sedes educativas | Por verificar: vigencia, coordenadas y términos de uso |
| GIRI (CDRI y PNUMA) | Riesgo de infraestructura por país | Escala nacional; citado por CCDR-tools como contraste {cite:p}`ccdr2025tools`, sin leer su metodología |

```{caution}
**No publicar el detalle.** Un mapa de puntos débiles de la red eléctrica o de agua puede usarse para hacer daño. Se publican resultados agregados, y el detalle queda en el operador y en la autoridad de gestión del riesgo.
```

## 5. Clima

El clima cambia la infraestructura por dos vías: el evento extremo que la rompe y el cambio lento que reduce su desempeño (calor en redes eléctricas, menos agua en las fuentes, nivel del mar en los desagües). El diseño de una obra que durará cincuenta años debe probarse con varios futuros ([](../05_sintesis/54_medidas_adaptacion.md)), no solo con la lluvia del pasado.

## 6. Medidas según la Ley 1523

Criterio de método de este libro:

| Proceso | Medida |
|---|---|
| Conocimiento | Inventario con dependencias; ejercicio de falla con los operadores |
| Reducción | Reubicar o elevar equipos críticos, redundancia, proteger accesos, mantenimiento del drenaje |
| Manejo | Respaldo de energía y agua, orden de restablecimiento acordado, rutas alternas |

## Pendiente

- Aplicar el tamizaje de interrupción a una ciudad, con los datos de un operador.
- Leer completos {cite:t}`nirandjan2024physical` y {cite:t}`koks2019global`, y la metodología de GIRI.
- Reunir casos colombianos de interrupción de servicios por desastre, con duración y población afectada.
- Revisar qué exige la norma colombiana a los planes de gestión del riesgo de los operadores ([](../01_conceptos/13_marco_colombia.md)).
