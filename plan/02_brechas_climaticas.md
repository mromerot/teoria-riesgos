# Qué falta para completar el sistema de análisis de riesgo climático

Fecha: 2026-12-28. Contrasta el libro con marcos de referencia. Es un documento de trabajo; no se publica.

**Cómo se hizo.** Se leyeron índices y páginas de método de CCDR-tools y CLIMAAX, se recorrió la sección Desastres del portal como mapa de fuentes (los enlaces se siguieron solo en parte) y se comparó con el texto de los capítulos, sin sus bibliografías. Estado de lectura de cada fuente: última tabla.

## Conclusión

El libro cubre bien la **amenaza** y el cálculo básico del riesgo. Lo que falta está sobre todo **después del cálculo** (priorizar, evaluar medidas, decidir y hacer seguimiento) y en los **impactos que no son daño a edificios** (salud, agua, servicios esenciales, medios de vida).

## Prioridad 1: sin esto el análisis climático queda incompleto

| # | Brecha | Qué hay hoy | Qué incluir | Fuente base | Dónde |
|---|---|---|---|---|---|
| 1 | **Evaluación de medidas de adaptación** | Tablas de medidas por proceso de la Ley 1523, sin efecto ni costo. «Costo-beneficio» aparece una vez en el libro | PAE con y sin medida, costo-beneficio, curva PAE–inversión, límite de la adaptación, riesgo residual, soluciones basadas en la naturaleza | Estudio E2050 de modelación de la adaptación (inundación, huracán, deslizamientos, sequía e incendios en Colombia); CLIMADA (`MeasureSet`, `CostBenefit`); CLIMAAX, gestión del riesgo climático | Capítulo nuevo 5.4 |
| 2 | **Riesgos clave: severidad, urgencia y capacidad** | 5.1 tiene cuatro preguntas propias y declara el pendiente; «urgencia» no aparece en el libro | Protocolo de puntuación, riesgo actual y futuro, capacidad, tablero de prioridades | CLIMAAX, *Key Risk Assessment*; GIZ 2023, módulo de evaluación; IPCC AR6 GTII cap. 16 (ocho riesgos clave representativos) | Ampliar 5.1 |
| 3 | **Escenarios oficiales de Colombia** | Pendiente en 1.2 y 2.3; el libro usa CMIP6 global y NEX-GDDP | Escenarios del IDEAM con CMIP6 (cuatro SSP, 0,1°, percentiles 5 y 95). **Límite:** la nota técnica de temperatura usa datos **mensuales**, así que no basta para extremos diarios | IDEAM NT 2023-001; IPCC AR6 GTI cap. 12 (región noroccidental de Suramérica) | 2.3 y 1.2 |
| 4 | **Lluvia extrema e inundación pluvial** | 3.5 define la inundación pluvial y cita estudios, sin un procedimiento; las curvas IDF solo están en 304 y 316 | Umbrales de lluvia por impacto, IDF actuales y futuras, cambio de magnitud y frecuencia, base de eventos e impactos | CLIMAAX, *Extreme precipitation*; estudios colombianos de IDF por verificar | Sección en 305 y cuaderno |
| 5 | **Salud y clima (dengue, calor)** | «Dengue» aparece una vez, en la tabla HIPs; ya la necesitan Leticia y Sincelejo | Evaluación de vulnerabilidad y adaptación en seis pasos, idoneidad para el vector, mortalidad por calor | OMS/OPS 2021; IPCC AR6 GTII cap. 12 (tabla 12.1 y riesgo clave 4) | Capítulo nuevo 3.21 |
| 6 | **Validación y sensibilidad** | Mencionadas por capítulo; no hay un procedimiento común | Pruebas de cordura (unidades, monotonía, límites físicos), contraste con pérdidas observadas y con GIRI o ThinkHazard, sensibilidad de amenaza, función y umbral | CCDR-tools, *Validation*; CLIMADA (`unsequa`) | Capítulo nuevo 2.4 y `verificar_salida.py` |

## Prioridad 2: completa la cobertura

| # | Brecha | Qué incluir | Fuente base | Dónde |
|---|---|---|---|---|
| 7 | **Infraestructura crítica y servicios** (dos menciones) | Exposición y daño en redes, interrupción del servicio, efecto en cadena | GlobalInfraRisk (IVM-VU); GIRI (CDRI/UNEP); CLIMAAX, aeropuertos | Capítulo nuevo 4.4 |
| 8 | **Seguridad hídrica** | Oferta frente a demanda, caudal futuro, estacionalidad, retroceso glaciar | WRI Aqueduct; AR6 GTII cap. 12 (riesgo clave 3); datos del IDEAM | Ampliar 308 |
| 9 | **Sequía agrícola** | Pérdida de rendimiento e ingreso; mapas de estrés (FAO ASI) | CLIMAAX, *Agricultural drought*; E2050 (maíz y arroz) | Ampliar 308 y 4.2 |
| 10 | **Inundación costera** | El método está dentro de 306; falta el flujo completo de amenaza a daño, con ascenso del nivel del mar | CLIMAAX, *Coastal flooding*; CCDR-tools (Deltares, Aqueduct, UNEP/CDRI) | Sección propia en 306 y cuaderno |
| 11 | **Riesgo y pobreza** | Mapas bivariados de riesgo y pobreza; equidad | CCDR-tools, *Risk and poverty*. Preferir pobreza multidimensional del DANE al índice de riqueza de Meta | Ampliar 4.3 |
| 12 | **Participación y cadenas de impacto** | Actores por paso, dueños del riesgo, género y grupos marginados, cadenas de impacto | CLIMAAX, *Participatory processes*; GIZ 2023; ISO 14091 | 2.1 y `01_alcance.md.tpl` |
| 13 | **Decisión bajo incertidumbre profunda** | Toma robusta de decisiones, trayectorias de adaptación, matriz de escenarios | E2050, sección 3; CLIMAAX, escenarios propios | 2.3 y 5.4 |
| 14 | **Alerta basada en impacto y acción anticipatoria** | Paso del análisis a umbrales de alerta | OMM-N.º 1150 | 5.4 o 5.3 |
| 15 | **Seguimiento y evaluación** | Indicadores por amenaza y periodo de reevaluación | CLIMAAX, *Monitoring and evaluation* | Ampliar 5.2 |
| 16 | **Marco de cambio climático de Colombia** | Ley 1931 de 2018 y planes territoriales de cambio climático; Decreto 1807 de 2014 (estudios de riesgo en ordenamiento). No aparecen en 1.3 | Texto oficial, por leer | Ampliar 1.3 |

## Prioridad 3: útil, no bloquea

- **Metadatos RDLS** (Risk Data Library) para las salidas de cada ciudad: añadir al contrato de salida.
- **Contaminación del aire** (PM2,5): CCDR-tools la trata como factor ambiental, no como amenaza climática en sí. Sirve como compuesto con incendios.
- **Ola de calor marina, acidificación y granizo:** figuran entre los factores climáticos de impacto del AR6. Solo si una ciudad los necesita.
- **Atribución de eventos extremos, y pérdidas y daños:** conceptos para la parte 1.

## Qué no incluir

- Nieve, ventiscas y tormentas de viento invernales (CLIMAAX): no aplican a ciudades de Colombia.
- Datos precalculados europeos de CLIMAAX (EURO-CORDEX, EFFIS, E-HYPE): se toma el método, no los datos.
- Fathom: licencia comercial. Usar JRC, Aqueduct, UNEP/CDRI o Deltares, que CCDR-tools marca como abiertos.
- Del portal, como fuentes del libro: prensa, videos y repositorios individuales sin respaldo institucional.

## Repositorios del portal

Revisión del 2026-12-28 de la [lista del portal](https://mromerot.github.io/desastres/repositorios/): descripción, licencia y actividad en GitHub. **No se ejecutó ni se leyó el código de ninguno.** Los marcados con * no están en la lista; son de las mismas organizaciones.

### Usar

| Repositorio | Licencia | Para qué | Dónde |
|---|---|---|---|
| `gem/treq-riesgo-urbano` (Cali) | CC BY-SA 4.0 | Modelo sísmico urbano completo en formato OpenQuake; exposición por tipología | 301 y 4.1; primer caso colombiano reproducible |
| `gem/oq-engine`* | AGPL-3.0 | Motor de amenaza y riesgo para correr TREQ | 301 |
| `CLIMAAX/FLOODS`, `HEAVY_RAINFALL`, `DROUGHTS`, `HEATWAVES`, `FIRE`, `MULTI`* | Apache-2.0 | Cuadernos por amenaza; se toma el método, no los datos europeos. `MULTI` trata calor y lluvia en aeropuertos | Brechas 4, 7, 9 y 10 |
| `GFDRR/CCDR-tools` | GPL-3.0 (o comercial) | Tamizaje, pobreza, validación | 2.4 y 4.3 |
| `GFDRR/urban_validation`* | MIT | Compara siete productos de huellas y construcción en 135 áreas (preprint arXiv 2609.28154) | 4.1: elegir fuente de huellas |
| `GFDRR/urban_nbsos`* | Por revisar | Oportunidades de soluciones basadas en la naturaleza | 5.4 (ya citado) |
| Disaster Risk Pooling (IDF y Banco Mundial) | Por revisar | Fondos y capas de financiación, con fin educativo | 5.4 (ya citado) |
| Tutoriales C3S (ECMWF) | Por revisar | GloFAS, índice de incendio FWI, CMIP6, pronóstico estacional; enlaza `ibicus` para corregir sesgo | 2.3, 305 y 310 |
| `GFDRR/rdl-standard`* | CC BY-SA 4.0 | Metadatos de riesgo | Contrato de salida |

### Consultar con reservas

| Repositorio | Reserva |
|---|---|
| `Niyam-Projects/sphere` (MIT) y `nhrap-hazus/FAST` (GPL-3.0) | Funciones de daño de Hazus, hechas para Estados Unidos; FAST sin cambios desde 2022 |
| SimCenter: `R2DTool`, `pelicun`*, `BrailsPlusPlus`* | Biblioteca de daño amplia, pero inventarios de Estados Unidos |
| `riesgos/dlr-riesgos-frontend` | Demostrador andino de riesgos encadenados. El módulo de redes críticas* cubre Chile, Perú y Ecuador, no Colombia, y no tiene licencia |
| `ccew-unibw/ccvi-data` (GPL-3.0) | Clima, conflicto y vulnerabilidad en celdas de 0,5° (unos 55 km): contexto regional, no urbano |
| `fulton-ring/nri-future-risk` | Rescate del índice de riesgo futuro de FEMA: solo condados de Estados Unidos |
| `em-dat/python_tutorials` y `em-test`* (MIT) | Útiles para contrastar pérdidas nacionales; el dato no baja a ciudad |
| `bakerjw/seismic-hazard-and-risk` (MIT) | Cálculos de un libro de texto; sirve para enseñar en 301 |
| `opengeos/geoai`, `eu-cdse/copernicus-browser`, Pythia, Pangeo, PO.DAAC, Earthdata | Herramientas y formación; no son métodos de riesgo |

### No usar como fuente

`invcble/Disaster-Risk-Analysis-Platform`, `Pray-d/Disaster-Risk-Monitoring…` y `adeel-iqbal/flood-probability-prediction-ann`: sin licencia y sin respaldo institucional. `ccusa/Disaster_Vulnerability_Map`: solo Estados Unidos, sin cambios desde 2021.

### Por corregir en la página del portal (no se tocó)

- TOMRAP: el enlace del Servicio Geológico Británico da 404. Hay copias en `dvalters/TOMRAP` y `patkyu/TOMRAP` (GPL-3.0, 2023); no se comprobó si son equivalentes.
- «Mapeo de Asentamientos Informales» (MAIIA) se atribuye al Banco Mundial, pero el enlace es del BID.
- «Perfil Colombia» del GEM no tiene enlace.
- Un `<iframe>` de la sección «Data science para desastres» está escapado y puede verse como texto.
- Risk Profiler (Canadá) no respondió. FEMA, USGS y BID rechazaron la consulta automática (403): comprobarlos en el navegador.

## Orden propuesto (una rebanada por sesión)

1. ~~Riesgos clave en 5.1 (brecha 2)~~: escrito el 2026-12-28; falta probar la escala con actores.
2. ~~Medidas de adaptación, 5.4 (brechas 1 y 13)~~: escrito el 2026-12-28; faltan el cuaderno y los costos unitarios.
3. ~~Escenarios del IDEAM en 2.3 y 1.2 (brecha 3)~~: escrito el 2026-12-28; falta saber qué reducción de escala usó el IDEAM.
4. ~~Validación, 2.4 (brecha 6), y validador~~: escrito y probado el 2026-12-28 con el piloto de Cali y con tablas defectuosas; falta el cuaderno de sensibilidad.
5. ~~Lluvia extrema en 305 y cuaderno 321 (brecha 4)~~: 2026-12-28, Montería, cinco modelos; falta contrastar con estación.
6. ~~Salud (brecha 5)~~: capítulo 322 (el 321 es el cuaderno), provisional; falta probarlo en Leticia o Sincelejo.
7. ~~Prioridad 2 (brechas 7 a 12 y 14 a 16)~~: escritas el 2026-12-28 en 4.4, 308, 306, 4.3, 2.1, 5.3, 5.2 y 1.3. Son texto de método: ninguna se ha aplicado a una ciudad. Pendientes: función agrícola en 4.2 y cuaderno de inundación costera.

## Estado de lectura de las fuentes

| Fuente | Estado |
|---|---|
| [CCDR-tools](https://gfdrr.github.io/CCDR-tools/home.html) | Leídas: riesgo, amenazas hidrometeorológicas, pobreza, aire, recursos externos y validación |
| [CLIMAAX](https://handbook.climaax.eu/intro.html) | Leídas: riesgos clave, gestión, seguimiento, incertidumbre, resumen de flujos, lluvia extrema. En parte: participación, escenarios, costa, sequía agrícola |
| [IPCC AR6 GTI cap. 12](https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_Chapter12.pdf) | Tabla 12.1 y sección 12.4.4 (Centro y Suramérica) |
| [IPCC AR6 GTII cap. 12](https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_Chapter12.pdf) y [cap. 16](https://www.ipcc.ch/report/ar6/wg2/downloads/report/IPCC_AR6_WGII_Chapter16.pdf) | Cap. 12: resumen ejecutivo, salud, tablas 12.1 y 12.6 en parte. Cap. 16: parte del resumen ejecutivo y criterios de la sección 16.5.1 |
| [IDEAM NT 2023-001](https://bart.ideam.gov.co/meteorologia/NOTAS_TECNICAS/NT_IDEAM-2023-001_METODOLOGIA_ESCENARIOS_CC.pdf) | Resumen, datos de entrada y resultados. El documento de escenarios de la Cuarta Comunicación (Armenta, 2024; publicado en 2026) se leyó en método, resultados anuales y conclusiones; faltan los capítulos trimestral y mensual |
| [ENA 2022, resumen](https://ideam.gov.co/sites/default/files/prensa/publicaciones/resumen_ejecutivo_estudio_nacional_del_agua_2022.pdf) | Secciones de glaciares, uso del agua y desabastecimiento |
| Ley 1931 de 2018 y Decreto 1807 de 2014 | Leídos los artículos citados en 1.3 |
| [OMS/OPS 2021](https://www.paho.org/sites/default/files/2021-10/2021-cde-cliamte-change-vulnerability-assessment.pdf) | Los seis pasos; anexos sin leer |
| E2050, modelación de la adaptación (`Modelacion_Adaptacion_Riesgo_Colombia.pdf`) | Resumen y secciones 3, 5.1, 6.1 y 7; el resto, en parte |
| GIZ 2023, *Climate Risk Sourcebook* (`libros_referencia`) | Módulo de evaluación del riesgo e inicio del de adaptación |
| [CLIMADA](https://climada-python.readthedocs.io/en/stable/user-guide/index.html) | Solo índice de módulos |
| [GIRI](https://giri.unepgrid.ch/), [GlobalInfraRisk](https://vu-ivm.github.io/GlobalInfraRisk/), [Aqueduct](https://www.wri.org/aqueduct/tools) | GlobalInfraRisk: páginas de introducción y método. Aqueduct: extractos. GIRI: el sitio no respondió; sin leer |
| [ISO 14091:2021](https://www.iso.org/standard/68508.html) | Solo resumen; el texto es de pago |
| [UNDRR, guía técnica de evaluación integral del riesgo (2022)](https://www.undrr.org/publication/technical-guidance-comprehensive-risk-assessment-and-planning-context-climate-change) | Sin leer (el sitio bloquea la descarga automática); abrir en el navegador |
| [OMM-N.º 1150](https://library.wmo.int/records/item/60078-directrices-de-la-omm-sobre-servicios-de-prediccion-y-aviso-multirriesgos-que-tienen-en-cuenta-los-impactos) | A través de un artículo del Boletín de la OMM (2018); el texto completo no se pudo descargar |
