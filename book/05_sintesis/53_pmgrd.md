---
title: PMGRD
---

# Plan municipal de gestión del riesgo de desastres (PMGRD)

:::{image} ../../estilo/ilustraciones/pmgrd.svg
:alt: Plan municipal de gestión del riesgo: lista de acciones
:class: ilustracion
:width: 100%
:::

Este capítulo explica cómo usar los productos de un análisis hecho con este libro para formular o actualizar el PMGRD de un municipio. Se apoya en la guía metodológica de la UNGRD de 2021 {cite:p}`ungrd2021pmgrd`, que organiza el plan en once pasos. La guía no define métodos para cada amenaza: remite a las guías técnicas nacionales, y ahí es donde entra este libro.

```{note}
Se resume y se interpreta la guía; para elaborar un plan hay que seguir el texto oficial. La correspondencia con los capítulos del libro es un criterio de este libro, no algo que la guía declare.
```

## Los once pasos y qué aporta el libro

| Paso de la guía {cite:p}`ungrd2021pmgrd` | Qué pide | Qué aporta este libro |
|---|---|---|
| 1. Misión, visión y objetivos | Definir el rumbo del plan | Nada directo |
| 2. Autodiagnóstico de capacidades mínimas | Medir la capacidad del municipio | [](../04_vulnerabilidad/43_vulnerabilidad_social.md), capacidades |
| 3. Instancias previas y descripción del municipio | Contexto territorial | [](52_lista_ciudad.md), paso de alcance |
| 4. Identificación y priorización de escenarios | Listar y ordenar escenarios de riesgo | Capítulos de amenaza ([](../03_amenazas/index.md)), sección 2 |
| 5. Caracterización de escenarios | Antecedentes, amenaza, expuestos, daños, análisis a futuro y medidas | Ver la siguiente tabla |
| 6. Componente programático | Programas y fichas de acción a 12 años, costos y fuentes de financiación | Tablas de medidas de la sección 7 de cada capítulo |
| 7. Seguimiento y evaluación | Indicadores y condiciones de actualización | Actualización periódica del análisis |
| 8. Socialización | Dar a conocer el plan | Nada directo |
| 9. Adopción | Acta y decreto municipal | Nada directo |
| 10. Armonización | Coordinar con el POT, el plan de desarrollo y planes sectoriales | [](../01_conceptos/13_marco_colombia.md) |
| 11. MCR2030 | Vincularse a la campaña de ciudades resilientes | Por verificar |

## Paso 5: caracterización de escenarios

La guía descompone el paso 5 en seis partes {cite:p}`ungrd2021pmgrd`. Cada una tiene su insumo en el libro:

| Parte | Contenido según la guía | Insumo del libro |
|---|---|---|
| 5.1 Antecedentes | Registros de emergencias (UNGRD), SIMMA, DesInventar y EDAN | Datos de la sección 7 de cada amenaza |
| 5.2 Amenaza | Cartografía secundaria o zonificación heurística (alta, media, baja), con fuentes por amenaza (SGC, IDEAM, IGAC, DIMAR, INVEMAR, UNGRD) | Sección 2 de cada capítulo de amenaza |
| 5.3 Elementos expuestos y vulnerabilidad | Quién y qué está expuesto | [](../04_vulnerabilidad/41_exposicion.md) y [](../04_vulnerabilidad/43_vulnerabilidad_social.md) |
| 5.4 Daños y pérdidas | Estimación de efectos | [](../04_vulnerabilidad/42_funciones_dano.md) y [](../02_metodologia/22_probabilista_pae.md) |
| 5.5 Análisis a futuro | Crecimiento de población, expansión urbana, escenarios climáticos, megaproyectos y migración | [](../02_metodologia/23_escenarios_climaticos.md) |
| 5.6 Medidas | Conocimiento, reducción (correctiva, prospectiva y protección financiera) y manejo | Tablas «Medidas según la Ley 1523» |

## Escenarios: lo que el libro cubre y lo que no

La guía propone nueve criterios para definir escenarios de riesgo {cite:p}`ungrd2021pmgrd`: por fenómeno amenazante, por elemento expuesto, por tipo de daño, por grupo social, por actividad económica, por actividad social, institucional, por operación de grandes obras y de origen biológico.

Este libro organiza el análisis **por fenómeno amenazante**. Los demás tipos de escenario se construyen cruzando esos resultados con las capas de exposición, o quedan fuera (por ejemplo, el origen biológico y las grandes obras). Conviene decirlo en el plan.

La priorización de la guía compara frecuencia o recurrencia con magnitud {cite:p}`ungrd2021pmgrd`. Los resultados del libro lo permiten: la PAE favorece los eventos frecuentes y la PML los raros (ver [](../02_metodologia/22_probabilista_pae.md) y [](51_sintesis_multiamenaza.md)).

## Cómo usar el recurso en una ciudad

1. Empezar por la [lista de verificación](52_lista_ciudad.md) y anotar qué pasos del PMGRD alimenta cada producto.
2. Usar los capítulos de amenaza como «guías de método» que la guía de PMGRD no desarrolla; cuando exista una guía nacional (como la de [avenidas torrenciales](../03_amenazas/316_avenidas_torrenciales.md)), seguirla.
3. Redactar las fichas de acción del paso 6 a partir de las tablas de medidas, con responsable, costo y fuente de financiación.
4. Fijar condiciones de actualización (paso 7), como nuevos estudios de amenaza o eventos mayores.
5. Mantener el horizonte de 12 años (tres periodos de gobierno) para el componente programático.

## Del análisis a la alerta basada en impacto

Un aviso meteorológico dice cuánto va a llover. Un aviso **basado en impacto** dice qué puede pasar y qué hacer. La Organización Meteorológica Mundial recomienda ese enfoque en sus directrices de 2015, y describe la herramienta central: una **matriz** que cruza la probabilidad de un peligro con la severidad de su impacto, construida en conjunto por el servicio meteorológico y la entidad de gestión de desastres {cite:p}`campbell2018impactos`.

El análisis de riesgo de la ciudad aporta la mitad de esa matriz. Un ejemplo de su uso, con **datos inventados**:

| Umbral ([](../03_amenazas/305_inundacion.md)) | Impacto esperado | Probabilidad baja | Probabilidad alta |
|---|---|---|---|
| 30 mm en una hora | Vías encharcadas | Sin aviso | Aviso: desvíos listos |
| 50 mm en una hora | Agua en viviendas del barrio A | Aviso: revisar bombas y sumideros | Alerta: avisar a los hogares |
| 80 mm en una hora | Varios barrios | Alerta: equipos en sitio | Alarma: evacuar zonas definidas |

Cada celda debe tener una **acción, un responsable y un tiempo**; sin eso, la matriz no cambia el resultado. Si las acciones y su financiación se acuerdan antes del evento, se habla de acción anticipatoria. Las falsas alarmas y los eventos sin aviso se registran para ajustar los umbrales.

```{important}
Las alertas oficiales las emiten el IDEAM y las autoridades de gestión del riesgo. Esta matriz es un insumo para el plan municipal, no un sistema de alerta.
```

## Pendiente

- Verificar la vigencia de la guía y del Marco Estratégico 2018–2022 citado en el paso 2.
- Leer la guía de respuesta municipal (en la carpeta de referencia) para completar el manejo del desastre.
- Revisar el Decreto 2157 de 2017 en su texto oficial.
