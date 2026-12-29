---
title: Validación y sensibilidad
---

# Validación y sensibilidad

Un modelo de riesgo siempre entrega un número. Este capítulo dice cómo comprobar que ese número es posible, cuánto depende de los supuestos y con qué palabras se comunica. Se aplica a todas las amenazas, después de la línea base y antes de la síntesis ([](../05_sintesis/52_lista_ciudad.md)).

CCDR-tools ordena la validación en tres partes que se repiten: revisar las **entradas**, interpretar las **salidas** y cuantificar la **incertidumbre** {cite:p}`ccdr2025tools`. El capítulo sigue ese orden.

## 1. Revisar las entradas

| Componente | Qué revisar {cite:p}`ccdr2025tools` | Error típico |
|---|---|---|
| **Amenaza** | Sistema de coordenadas, resolución, unidad, histograma y valores extremos; coherencia con el relieve | Profundidad en centímetros leída como metros; amenaza alta de deslizamiento en terreno plano |
| **Exposición** | Lo mismo, más el contraste con un mapa base y con otra fuente | Población concentrada en pocas celdas fuera de lo construido, como en el ejemplo de WorldPop en Nepal |
| **Vulnerabilidad** | Que la función exista para esa amenaza y ese elemento, su origen y su contexto | Función de Europa o Norteamérica aplicada a vivienda informal |

La vulnerabilidad es el componente que menos se revisa y puede ser la mayor fuente de incertidumbre estructural {cite:p}`ccdr2025tools`. Si hay varias funciones para el mismo caso, se calcula con cada una y se comparan los resultados.

Para la exposición, los errores de una capa de población pesan poco en amenazas extensas, como el calor, y mucho en las localizadas, como la inundación o los movimientos en masa {cite:p}`ccdr2025tools`. Con las huellas pasa algo parecido: una comparación de siete productos globales en 135 áreas encontró diferencias entre ellos según el indicador, y uno con sesgo fuerte hacia un área mayor {cite:p}`balogun2026comparative` (preprint, sin revisión por pares). El chequeo de completitud está en [](../04_vulnerabilidad/41_exposicion.md).

**Los totales de la fuente también se revisan** (criterio de método). Al transcribir una tabla se suman sus filas y se comparan con el total declarado. Si no coinciden, se usa la suma, se conserva el total y se informa la diferencia. En Sincelejo, los siete tanques de un informe oficial sumaban 17.021 m³ y el informe declaraba 17.373 {cite:p}`superservicios2015sabana`.

## 2. Pruebas de cordura de las salidas

Son comprobaciones rápidas que descartan errores evidentes. Pasarlas no demuestra que el resultado sea bueno.

| Prueba | Regla | Fuente |
|---|---|---|
| Límite físico | La pérdida no supera el valor expuesto; si pasa de 100 %, hay un error técnico | {cite:p}`ccdr2025tools` |
| Magnitud | Un impacto relativo mayor a 10–15 % de lo expuesto en un solo periodo de retorno se investiga | {cite:p}`ccdr2025tools` |
| Monotonía | La pérdida crece con el periodo de retorno | {cite:p}`ccdr2025tools` |
| Ceros | Un resultado de cero con amenaza y exposición presentes apunta a capas que no se superponen | {cite:p}`ccdr2025tools` |
| Patrón espacial | El riesgo se concentra donde se espera: planicies, laderas, costa baja | {cite:p}`ccdr2025tools` |
| Signo y frecuencia | Sin pérdidas negativas; la frecuencia es la inversa del periodo de retorno | criterio de método |
| Coherencia de la PAE | La PAE cabe entre las cotas de su propia curva ([](22_probabilista_pae.md)) | criterio de método |
| Medidas | La pérdida con la medida no es mayor que sin ella; si lo es, hay error o maladaptación | criterio de método |

La plantilla de ciudad automatiza las que se pueden leer en una tabla: `python scripts/verificar_salida.py`. La magnitud relativa y el patrón espacial los revisa una persona con el mapa delante.

## 3. Contrastar con evidencia externa

1. **Eventos observados.** Comparar la extensión y las pérdidas modeladas con eventos registrados: el consolidado de emergencias de la UNGRD, los inventarios del SGC, las imágenes de un evento reciente ([](../recursos/fuentes_colombia.md)).
2. **Mapas oficiales.** Medir el acuerdo con el mapa oficial de amenaza donde exista: qué parte de lo oficial capta el modelo, y qué parte de lo que marca queda fuera.
3. **Referencias globales.** CCDR-tools sugiere ThinkHazard, el visor de GIRI, el atlas GAR y EM-DAT como contraste {cite:p}`ccdr2025tools`. Sirven a escala de país o de unidad administrativa, no de barrio.
4. **Cifras publicadas.** Para series de salud o de servicios, comparar un corte con el que haya publicado la autoridad. Es rápido y descubre errores de filtro, de criterio territorial o de unidades.
5. **Conocimiento local.** Presentar el mapa a quienes viven y trabajan en la zona, y anotar dónde no lo reconocen ([](21_flujo_general.md)).

Una diferencia no prueba un error: los modelos usan datos y definiciones distintas. Sí obliga a buscar la explicación y a escribirla {cite:p}`ccdr2025tools`. Lo normal es que la mortalidad anual estimada supere el promedio histórico, porque los catálogos solo recogen lo registrado en una ventana corta {cite:p}`ccdr2025tools`.

## 4. Sensibilidad: qué supuestos mandan

CCDR-tools pide probar al menos tres elecciones: el conjunto de datos de amenaza, la función de daño y los umbrales {cite:p}`ccdr2025tools`. Para una ciudad conviene sumar el costo de reposición y el escenario climático. Hay dos niveles de trabajo.

**Nivel 1, comparación de alternativas.** Se cambia un supuesto por otro valor defendible y se anota cuánto cambia la PAE y si cambia la **prioridad**. Se puede hacer con una hoja de cálculo. El ejemplo usa **datos inventados**:

| Supuesto | Valor base | Valor probado | Cambio de la PAE | ¿Cambia la prioridad? |
|---|---|---|---|---|
| Función de daño | Global | Nacional | −35 % | No |
| Costo de reposición | 400 USD/m² | 900 USD/m² | +125 % | No |
| Modelo de elevación | Superficie | Terreno | +60 % | **Sí** |
| Periodo de retorno más frecuente | 10 años | 2 años | +40 % | No |

En este ejemplo, el costo es el que más mueve la cifra, pero el modelo de elevación es el que cambia la decisión, y ahí conviene invertir en mejores datos.

**Nivel 2, análisis global.** Cambiar un factor a la vez no ve las interacciones entre supuestos. La documentación de CLIMADA desaconseja esa estrategia y propone un análisis global: asignar una distribución a cada entrada, muestrearlas juntas con Monte Carlo y repartir la variación del resultado entre ellas {cite:p}`kropf2022uncertainty,climada2025docs`. El módulo `unsequa` lo hace para el impacto y para el costo-beneficio.

```{warning}
Cuantificar la incertidumbre puede dar una confianza falsa. El resultado vale lo que valgan las distribuciones que se le dieron, y hay incertidumbres que no se pueden cuantificar {cite:p}`climada2025docs`. El nivel 1 se debe presentar como una comparación de alternativas, no como un intervalo de confianza.
```

**Series de tiempo.** En datos mensuales de brotes, sequías o caudales, los meses vecinos se parecen. Las pruebas que los suponen independientes exageran la confianza. Se usa una prueba que conserve la inercia y se informa el número de **eventos**, no solo el de datos. El ejemplo está en [](../03_amenazas/322_salud_clima.md) (criterio de método).

## 5. Comunicar la incertidumbre

Reglas de CCDR-tools para el informe {cite:p}`ccdr2025tools`:

- **Evitar la precisión falsa.** «Entre 1000 y 1500 personas al año» dice más que «1247 personas al año». Los resultados son órdenes de magnitud.
- **Usar lenguaje de dirección** cuando la confianza es limitada: «la zona A tiene más riesgo que la B».
- **Graduar la confianza.** Alta, si coinciden varias fuentes independientes; «estimación indicativa», si hay un solo modelo global sin validación local.
- **Decir qué no está.** Pérdidas indirectas, cascadas y amenazas no analizadas.
- **Decir qué dato mejoraría el resultado.**

Los límites de una zona de amenaza tampoco son exactos: un hospital justo fuera de la línea puede tener el mismo riesgo que uno dentro {cite:p}`ccdr2025tools`.

## 6. Qué debe entregar este paso

- La salida del validador, sin errores.
- Una tabla de sensibilidad con los supuestos probados (`resultados/06_sintesis/sensibilidad.csv`).
- El contraste con al menos un evento observado o un mapa oficial, o la razón por la que no se pudo hacer.
- Una frase de confianza por cada cifra que pase a la síntesis.

## Pendiente

- Preparar un cuaderno con un análisis global de sensibilidad en CLIMADA.
- Leer completo {cite:t}`kropf2022uncertainty`; aquí se usó la documentación del módulo.
- Reunir eventos colombianos con extensión e inventario de daños que sirvan como casos de contraste.
