# Estado del proyecto «Teoría y métodos de análisis de riesgos»

Última actualización: 2026-12-28.
**Regla:** al cerrar una rebanada, actualizar nivel, fecha y pendientes aquí. El plan está en `plan/00_plan.md`.

## Fases

- [x] **F0. Andamiaje**: 5 partes, 12 amenazas, glosario, plantilla de ciudad, skill `/nueva-ciudad`, diseño con la identidad de EVA, sitio en https://mromerot.github.io/teoria-riesgos/, enlaces desde `mromerot.github.io` y `/web`.
  - [x] Desplegar el último commit local (diseño, vendavales, cuadernos 313 a 315).
- [ ] **F1. Orden y base**
  - [x] `plan/00_plan.md` y `plan/01_estado.md` (2026-11-02)
  - [ ] `CLAUDE.md` del proyecto (escrito el 2026-11-02, falta aprobación)
  - [ ] `CITATION.cff` y `LICENSE`
  - [ ] Inventario de fuentes (matriz de la sección 3 del plan) con su estado de lectura
    - [x] OpenHVRA (software, v0.13.1): ficha interna en `fuentes/fichas/openhvra.md` (2026-11-14); código de 5 módulos leído completo, el resto sin leer
  - [x] Contrato de salida para las ciudades (2026-11-14): `plantilla/resultados/LEEME.md.tpl`, `config/corrida.yaml.tpl`, `scripts/verificar_salida.py.tpl`; probado con una ciudad de prueba. Probado en Cali (2026-11-15, `ciudades/cali`, piloto de inundación): corre de punta a punta. Ajustes que salieron: `pae.csv` con PAE sin cola, sensibilidad al costo y fuente de huellas; parámetros `osm_*` generalizados a `huellas_*` con `huellas_licencia`; carpeta `data/restringido/` para datos cuyos términos prohíben publicar; población declarada con fuente y año (`poblacion_*`); `amenaza_<clave>_validacion` para registrar el contraste con mapas oficiales. Pendiente: citar la versión del libro (R4) cuando haya etiqueta
  - [ ] Cerrar la lista de cifras por verificar (abajo)
- [ ] **F2. Literatura colombiana**: esperando tres decisiones (copia local de PDFs, niveles A, B y C, subagentes).
- [ ] **F3. Fuentes institucionales**, incluido el barrido de `mromerot.github.io/web/grd/`
- [ ] **F4. Brechas de cobertura** (salud y dengue, incendio urbano)
- [ ] **F5. Validación con ciudad real**
- [ ] **F6. Publicación y versionado**

## Madurez de los capítulos

Ninguno ha llegado a L2 (verificado) ni a L3 (validado con una ciudad).

| Parte | Capítulo | Nivel | Base principal | Pendiente clave |
|---|---|---|---|---|
| 1 | Marco conceptual del riesgo | L1 | CLIMAAX, CCDR-tools, Atlas, Ley 1523 | Contrastar definiciones con PreventionWeb |
| 1 | Riesgo climático | L1 | CCDR-tools, CMIP6 | Tabla de cambios esperados contra el AR6; proyecciones del IDEAM |
| 1 | Marco normativo de Colombia | L1 | Atlas, Banco Mundial 2012 | Artículos de la Ley 1523 sin contrastar con el texto oficial |
| 1 | Riesgos multiamenaza | L1 (cerca de L2) | Chen 2016, White 2025, Tiggeloven 2026, Ferrario 2026 (leídos completos) | Lo que esos artículos citan; literatura colombiana |
| 1 | HIPs de UNDRR | L1 | Página y API de PreventionWeb (CC BY 4.0) | Informe técnico y publicación 2025 sin leer; licencia de la infografía |
| 1 | Cascadas y compuestos | L1 | PreventionWeb (resúmenes), Bevacqua 2021, editorial npj | Leer los estudios que PreventionWeb resume; Awah 2024 completo |
| 2 | Flujo general | L1 | CLIMAAX, CCDR-tools, CLIMADA | Módulos de CLIMADA; guía de alcance de CLIMAAX |
| 2 | Probabilista y PAE | L1 | CCDR-tools, CLIMADA | Verificar con la documentación completa de CLIMADA |
| 2 | Escenarios climáticos | L1 | CLIMAAX, CCDR-tools | Reducción de escala para Colombia |
| 3 | Sismo | L1 | Atlas, literatura nacional | Cifra de población en zonas de amenaza |
| 3 | Volcanes | L1 | Atlas | Literatura reciente |
| 3 | Tsunami | L1 | Atlas, Guapi, Escobar 2020, Ávila-Guzmán 2026, piloto crc002 v2 | Leer completos Escobar 2020 y Páez 2021; fuente de Poveda y Pulido (2019); NSWE con inundación |
| 3 | Movimientos en masa | L1 | Atlas, SGC, literatura nacional | Artículos leídos completos |
| 3 | Inundación | L1 (ampliado 2026-11-15) | Atlas, CLIMAAX, OpenHVRA, IDESC | Artículos leídos completos; HAND solo como tamizaje; informe CVC–Univalle 2019 sin leer |
| 3 | Erosión costera | L1 **provisional** | Hoja de vigilancia | Metodología de referencia; Pacífico |
| 3 | Erosión fluvial | L1 **provisional** | Hoja de vigilancia | Metodología de referencia; puentes |
| 3 | Sequía | L1 | Atlas, CLIMAAX | Artículos leídos completos |
| 3 | Olas de calor | L1 **provisional**, con un caso aplicado (Montería, CRC001) | CLIMAAX, CCDR-tools, Esteban-Cantillo 2024, estación IDEAM y datos abiertos | Probar el percentil local en otras ciudades; vulnerabilidad por edad y función de impacto; verificar cifras de resumen |
| 3 | Incendios forestales | L1 | Atlas, CLIMAAX | Datos de área quemada recientes |
| 3 | Ciclones tropicales | L1 | Atlas, IBTrACS (datos reales) | 80 % de muertes en tierra sin fuente primaria |
| 3 | Vendavales | L1 **provisional** | DNP, Bolgiani 2020, CLIMAAX | Definición UNGRD 2017, EM-DAT, NSR-10, caso colombiano |
| 4 | Exposición | L1 (ampliado 2026-11-15) | Atlas, CLIMAAX, CCDR-tools, GHSL, Overture, IDESC, DANE | Plantilla de inventario; cifras del piloto de Cali sin publicar; conteos por manzana del DANE (censados o ajustados) |
| 4 | Funciones de daño | L1 | Atlas, CLIMAAX | Estudios de vulnerabilidad física leídos |
| 4 | Vulnerabilidad social | L1 | CCDR-tools, DNP, Atlas | Fórmula del DNP, ecuación de Moncho |
| 5 | Síntesis multiamenaza | L1 | Atlas, Chen 2016, CLIMAAX, GIZ 2023, IPCC AR6 | Probar la escala de riesgos clave con actores |
| 5 | Lista de verificación | L1 (ampliada 2026-11-15) | El libro, SIDRo y EVA, piloto de Cali | Probada con una ciudad (Cali); falta una segunda y otra amenaza |
| 5 | Medidas de adaptación | L1 (nuevo 2026-12-28) | Estudio E2050 de INGENIAR, CLIMAAX, GIZ 2023, DNP | Vigencia de la tasa del DNP; costos unitarios; cuaderno con caso real |
| R | Glosario | L1 | Ver cada término | Ampliar con PreventionWeb |

### Cuadernos (parte 3)

| Cuaderno | Datos | Estado |
|---|---|---|
| 313 Análisis multiamenaza | Inventados | Ejecutado, con salidas guardadas |
| 314 Riesgos en cascada | Inventados | Ejecutado, con salidas guardadas |
| 315 Trayectorias de ciclones | Reales (IBTrACS) | Ejecutado; descarga de 58 MB en caché local |
| 320 Sequía en Montería: SPI y SPEI (piloto) | Reales (CHIRPS por el IRI, TerraClimate por el Planetary Computer, ONI) | Ejecutado el 2026-12-16 con `climate-indices` 3.4.0; entorno `../_envs/sequia` (uv, Python 3.12); interpretación por revisar, sin validar contra estaciones IDEAM |
| CRC001 Riesgo por olas de calor en Montería (externo, `scr-ungrd`) | Reales (IDEAM, NEX-GDDP-CMIP6, Landsat 8 y 9, WorldCover, WorldPop, OpenStreetMap) | Reescrito el 2026-11-15 con datos reales (reemplaza el análisis sintético anterior y al caso de Cartagena); se cita desde el capítulo 309, no se copia al libro |

## Cobertura de las fuentes de referencia

Ver la tabla de la sección 3 de `plan/00_plan.md`. Resumen de lo que falta: el barrido de la sección GRD de tu sitio personal (ver el plan), CLIMADA más allá de `Impact`, *Investigaciones GRD* 2025, los conceptos clave de PreventionWeb, los 3 documentos E2050, el informe de ciudades, el perfil de país, la Guía PMGRD y los otros 9 libros de `libros_referencia`, y 317 PDFs de artículos.

## Pilotos y brechas

| Piloto | Amenazas que analizó | Falta en el libro |
|---|---|---|
| Leticia (EVA) | Inundación, sequía, erosión, calor, incendios, lluvias y vendavales, dengue | Dengue y salud |
| SIDRo (Los Rosales) | Sismo, incendio forestal, movimientos en masa, incendio urbano, calor | Incendio urbano |
| Sincelejo (en curso) | Arroyos y drenaje, seguridad hídrica, laderas, salud, calor, fuego, tormentas, sismo | Salud; seguridad hídrica puede cubrirse con sequía |

## Cifras y datos por verificar

- 80 % de muertes por huracanes donde tocan tierra (Atlas; sin fuente primaria en ese pasaje).
- Tabla de cambios esperados del AR6 y la cifra de 20 % del PIB en riesgo por inundación costera (CCDR-tools).
- Fórmula del índice municipal ajustado por capacidades (DNP) y ecuación de Moncho (Atlas).
- Artículos de la Ley 1523 que no vienen del Atlas ni del Banco Mundial (procesos, estructura del sistema, planes municipales, artículo 42 y análisis específicos).
- Autoría completa de tres capítulos de *Investigaciones GRD* en la bibliografía (obras costeras 2021 cap. 12; incendios de la Orinoquía 2023 cap. 5; 2021 cap. 10 con solo dos autores).
- Cifras de EM-DAT sobre tormentas convectivas; primer reporte de 1932.
- Entrada de Wakimoto (2015) sobre microrráfagas (acceso cerrado).
- NSR-10, título de cargas de viento, y su modificación de 2021.
- Las cifras de las páginas de PreventionWeb (resúmenes de estudios).
- Awah et al. (2024) sobre Limbe: solo se leyó el resumen.

## Deuda técnica

- El kernel Jupyter `python3` del usuario apunta a un entorno virtual inexistente; los cuadernos se ejecutan con `JUPYTER_DATA_DIR` vacío.
- El pie de figura sale como «Figure N» en inglés (rótulo del tema).
- Hasta desplegar, el botón de Colab del sitio publicado apunta a los nombres viejos de los cuadernos.
- `mromerot.github.io/web`: el menú de `docs/datascience` está desactualizado (entorno de Python de la renderización de Quarto).
- El enlace a «3. Amenazas» en `web/grd/teoria.qmd` y la regla del CSS usan el nombre autogenerado `index-3`.

## Registro de iteraciones

| Fecha | Rebanada | Resultado |
|---|---|---|
| 2026-12-28 | Cuaderno 317 y capítulo 301: $b$ corregido (1,06 → 1,21 ± 0,03, $M_c$ 4,4) con su sensibilidad al umbral; `__pycache__` fuera de git. Contraste con CCDR-tools, CLIMAAX y otras fuentes: `plan/02_brechas_climaticas.md` | Desplegado (`c7a6adb`) |
| 2026-12-28 | 5.1: apartado de riesgos clave (severidad, urgencia, capacidad, tolerancia). Capítulo nuevo 5.4, medidas de adaptación. Lista 5.2 y plantilla de ciudad alineadas (`priorizacion.csv` y `medidas.csv` en el contrato). Revisión de los repositorios del portal en `plan/02_brechas_climaticas.md` | Construido sin avisos. Desplegado |
| 2026-11-01 | Andamiaje, partes 1 a 3 y 4, despliegue | F0 |
| 2026-11-02 | HIPs: capítulo 1.6, subsección «Definición según los HIPs» en los 12 capítulos de amenaza, índice `fuentes/hips_281.csv`, plantilla con códigos HIP | Hecho |
| 2026-12-16 | Sequía: cuaderno piloto 320 (SPI y SPEI de Montería con `climate-indices`; fuente `scripts/cuadernos/nb320.py`), anidado bajo el capítulo 308, con subsección «Ejemplo aplicado» y 4 referencias nuevas (CHIRPS, McKee 1993, Vicente-Serrano 2010, climate-indices) | Hecho. Hallazgos: CHIRPS y TerraClimate acuerdan en menos de un tercio de los meses de sequía; el SPEI agrava 2019–2021; sequía en curso en 2026 con El Niño fuerte. Pendiente: contrastar con estaciones IDEAM (Los Garzones), extender el SPEI después de 2021 (ERA5-Land o Hargreaves con CHIRTS), recalcular cuando CHIRPS cierre 2026 |
| 2026-11-21 | Recursos → «Línea base»: cuaderno `clima_departamental.ipynb` (TerraClimate, ONI, geoBoundaries, catálogo IDEAM; fuente `scripts/cuadernos/nbLB01.py`, entorno `_envs/linea-base`) | Hecho; interpretación por revisar, sin validar contra estaciones |
| 2026-11-02 | Parte 5, glosario, 1.2 a 1.5, plantilla y skill, cuadernos 313 a 315, figura de ciclones, diseño, vendavales | F0 cerrada; plan escrito |

## Fuentes nuevas (carpeta referencia_colombia)

- Incorporadas: guía de avenidas torrenciales (SGC 2021, cap. 316), guía de comunicación sobre volcanes (SGC 2024, cap. 302), guía de PMGRD (UNGRD 2021, cap. 53), Terminología GRD 2017 (definición de vendaval verificada).
- Sin leer aún: clasificación de movimientos en masa, Estrategia Nacional de Respuesta a Emergencias, guía de respuesta municipal, modelo nacional de amenaza sísmica.

## Vigilancia CTeI → libro (2026-11-02)

- `scripts/vigilancia/`: `crossref.py` (metadatos por DOI, caché `fuentes/vig/crossref.json`), `bibliografia.py` (genera «Bibliografía recomendada» APA 7 por capítulo desde `AMENAZA_ESPECIFICA`), `emparejar_pdfs.py` (PDFs de la carpeta ↔ filas; 258 de 317 emparejados, 243 filas), `descargar_oa.py` (Unpaywall → `_descargados_acceso_abierto/`, solo PDFs reales), `resumen.py`, `bibkey.py`, `insertar.py`.
- Bibliografía recomendada: 13 capítulos (sismo 194, inundación 102, mov. en masa 80, erosión costera 52, incendios 41, …). Amenazas de la hoja sin capítulo: Natech, choque financiero, agentes biológicos, perturbación geomagnética, contaminación del aire, dengue, etc.
- «Síntesis de evidencia» (narrativa, resúmenes leídos, cifras por verificar): hechas 301, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 316. **Pendientes**: 302 volcanes (lahares: 2 PDFs etnográficos sobre Armero), PDFs de Natech/choque financiero/biológicos, los 60 PDFs «POR DETERMINAR», y verificar cifras contra texto completo. Los PDFs descargados por acceso abierto (carpeta `_descargados_acceso_abierto`, registro en `fuentes/vig/descargas.json`) aún no se han leído.
- Errores de la hoja: fila 884 (SUDS Ibagué) tiene un DOI que en Crossref es otro artículo; varios DOI mal formados o no resueltos (se marcan en la bibliografía); 49 filas con DOI sin metadatos en Crossref.
- Un «metaanálisis» cuantitativo con efectos agrupados no es viable con estos estudios (diseños heterogéneos); se usa síntesis narrativa por tipo de evidencia.

## Segundo lote de PDFs con el RAG (2026-11-02)

- Las 561 PDFs de `NUEVO-CONOCIMIENTO-GRD-2020-2026` se renombraron («Autor - Año - Título - DOI») y se consolidaron; el índice RAG ya los tiene (503 emparejados con la hoja). La hoja ganó la columna W «PDF disponible» (496 Sí, 454 No); copia en `fuentes/vig/disp.csv`.
- Incorporados como evidencia (cifras de resumen por verificar): avenidas torrenciales (Mocoa, Cali, cascadas publicadas en NHESS), erosión fluvial/suelo, inundación (no estacionariedad), calor (olas de calor marinas), volcanes (Galeras, nueva síntesis), sequía, ciclones, erosión costera, incendios, vendavales (Soledad), claves duplicadas del bib unificadas.
- Siguen sin leer con el RAG: texto completo de estos estudios (verificar cifras con `ragrd evidencia`), tsunami (2 PDFs), Natech, choque financiero y los 60 «POR DETERMINAR».
- Al final: aplicar `/topic-sentence` a las «Lecturas conjuntas» y párrafos introductorios.

## Frontend y cuaderno de sismicidad (2026-11-02)

- Sidebar de la sección 3 agrupado como en la sección GRD del sitio personal (tipos de amenaza de los HIPs): geológicas, hidrológicas y meteorológicas, ambientales, más «Análisis integrados»; la sección tiene ahora flecha de despliegue como las 1 y 2. No hay capítulos de amenazas biológicas, tecnológicas, sociales ni extraterrestres.
- Ilustraciones de cabecera (SVG planos, `estilo/ilustraciones/`, generadas con `python estilo/construir_ilustraciones.py`): 13 amenazas y 5 partes (conceptos, metodología, vulnerabilidad, síntesis, PMGRD). Se insertan con la directiva `image` y la clase `ilustracion`.
- Cuaderno 317 (sismicidad de Colombia: USGS, NOAA, completitud, cortes y vista 3D), adaptado de `scr-ungrd/cuadernos-reproducibles-crc003` (CC BY 4.0; antes crc004, renumerado el 2026-11-16) y de `scr-ungrd/sismicidad-colombia` (cuaderno de sismicidad histórica y completitud, CC BY 4.0; secciones 5 a 9 añadidas el 2026-11-16, catálogo ampliado con fecha fija 2026-11-15; animación a ritmo constante en la 6.1 como video H.264 embebido de unos 200 KB; alineado con CRC003 el 2026-11-16: sin la figura de Mc en el tiempo y con la sección 9 «Análisis departamental»), anidado bajo Sismos. No usa el catálogo del SGC (sin servicio abierto ni licencia confirmada). Se construye con `JUPYTER_DATA_DIR` vacío y el entorno `_envs/crc001`, que ahora incluye plotly.

## Natech, tsunami, verificación y oraciones temáticas (2026-11-02)

- Nuevo capítulo provisional `319_natech.md` (grupo «Amenazas tecnológicas»; HIP TL0309; 3 estudios con PDF + Atlas 2019), con ícono, ilustración, tarjeta en la portada y entrada en `scripts/nueva_ciudad.py`. Faltan 4 trabajos de la hoja sin PDF.
- Tsunami: subsección «Ejemplo aplicado: Tumaco 1979» y cuaderno 318 (`318_tsunami_tumaco_1979.ipynb`) con las observaciones del cuaderno piloto crc002 de la UNGRD (MIT). Hallazgo: el arribo de Salinas (35 min a unos 460 km) implica una profundidad equivalente de unos 4 900 m; contrastar con Herd et al. (1981) y NOAA. El cuaderno piloto está sin validar (la versión 1 usaba una amplitud de calibración de 8 m; la versión 2 usa una fuente de Okada).
- `ragrd evidencia` sobre 14 capítulos: ninguna cifra «no encontrada», «parcial» ni «dispersa». Las filas «sin_pdf» son fuentes que no son PDF (handbooks, HIPs). Solo cubre cifras de las tablas de evidencia.
- Skill `/topic-sentence` aplicado a las «Lectura conjunta» de 301–312, 316 y 319 (oración temática con calificador de confianza).
- Pendiente: choque financiero, los 60 «POR DETERMINAR», PDFs sin copia local (454 filas) y leer el texto completo de los estudios cuyas cifras vienen de resúmenes.

## Tsunami: versión 2 del piloto crc002 (2026-11-02)

- El cuaderno piloto de la UNGRD (`cuadernos-reproducibles-crc002`) pasa a la **versión 2**: fuente de Okada (1985) en lugar de una onda en N calibrada, malla escalonada en lugar de Lax-Friedrichs, dominio ampliado, estaciones leídas en celdas de mar de ≥ 10 m, sensibilidad y contraste con la literatura. Se corrigieron la animación espejada, la fuente desligada del epicentro y la atribución del DEM (era un mosaico de NOAA, no GEBCO).
- `303_tsunami.md`: «Ejemplo aplicado» reescrito como «Qué enseña la simulación de un escenario» (generación con Okada, propagación y esquema numérico, lectura en la costa, resultados y su lectura); se agrega el tiempo de arribo a Tumaco (22–23 min) a la vulnerabilidad por evacuación, la sensibilidad a la fuente a las incertidumbres y dos pendientes. Se agregan `okada1985` y `avila2026` a `references.bib`.
- `318_tsunami_tumaco_1979.ipynb`: se actualiza el texto (Mw 8,3; estaciones que no caen en el mar; contraste con 1,88–2,30 m de Escobar et al. y 22 min de Ávila-Guzmán et al.). La tabla de observaciones **sigue sin verificar** contra Herd et al. (1981) y NOAA/NGDC.
- Lección de método incorporada al libro: verificar un solver con onda plana y reposo exacto, la fuente con una implementación independiente, y declarar que un modelo lineal da confianza en el **tiempo de arribo** y poca en la **amplitud**.
- Cifras del piloto que el libro cita y aún no tienen respaldo en una fuente primaria propia: la geometría de la falla (supuesto), el epicentro y la profundidad (según el artículo del piloto).

## Olas de calor: caso Cartagena (2026-11-02; cuaderno retirado el 2026-11-15)

- Este cuaderno se retiró el 2026-11-15 y su análisis se unificó con el de Montería en CRC001 (ver la sección siguiente); el repositorio `crc002` pasó a alojar el cuaderno del tsunami. Lo que sigue es el registro de la versión 2 de Cartagena.
- El cuaderno de Cartagena (entonces `scr-ungrd/cuadernos-reproducibles-crc002`) pasó a la **versión 2** con datos abiertos reales (estación IDEAM, cinco modelos de NEX-GDDP-CMIP6 bajo SSP2-4.5, SSP3-7.0 y SSP5-8.5, Landsat 8 y 9, WorldCover, WorldPop, OpenStreetMap), y se reescribió su marco teórico con el RAG-GRD y este libro.
- Auditoría de la versión 1 (datos sintéticos): umbral nocturno de 24 °C que no discrimina (92 % de los días), generador con ~46 días/año de Tmáx ≥ 35 °C frente a ~14 observados, mapa de isla de calor circular y climatología base no verificable (el conjunto abierto del IDEAM empieza en septiembre de 2019).
- Cambios en este libro: 309 gana la definición por percentil local, las tres rutas de datos abiertos para Colombia (IDEAM en datos.gov.co, NEX-GDDP-CMIP6 por OPeNDAP, advertencia sobre ERA5-Land en la costa), la sección «Caso aplicado: Cartagena» y la evidencia de Esteban-Cantillo et al. (2024) y Ávila-Díaz et al. (2023); 23 gana «Del modelo a la estación: sesgo y umbral relativo» y la advertencia de Arias et al. (2022) sobre promediar RCP; 41 gana una advertencia práctica sobre WorldPop. Entradas nuevas en el bib: cantillo2024historical, avila2023current, arias2022tercera, bubeck2025mortality, munoz2021era5land, zippenfenig2023openmeteo, zanaga2022worldcover, worldpop2020, ideam2026temperaturas, masterton1979humidex y romero2026crc002 (hoy `romero2026crc001`, el caso de Montería).
- Pendiente de verificar: las cifras de los resúmenes de Esteban-Cantillo y Ávila-Díaz contra el texto completo, las categorías del Humidex de Environment Canada contra Masterton y Richardson (1979), y las menciones de Bubeck et al. (2025) y Giraldo-Charria et al. (2025), que solo se conocen por el título.
- Pendiente de la ciudad: datos sociales por manzana (censo DANE 2018), función de impacto del calor validada y humedad proyectada (`hurs`) para el Humidex futuro.


## Olas de calor: caso Montería (CRC001, 2026-11-15)

- `scr-ungrd/cuadernos-reproducibles-crc001` se reescribió por completo: reúne en un solo análisis la proyección del cambio climático, las olas de calor y el riesgo por calor urbano de **Montería**, con datos abiertos reales (estaciones IDEAM Aeropuerto Los Garzones e INCODER-AUT, cinco modelos de NEX-GDDP-CMIP6 bajo SSP2-4.5, SSP3-7.0 y SSP5-8.5, Landsat 8 y 9, WorldCover, WorldPop y OpenStreetMap). Reemplaza el análisis anterior (escalamiento por patrón sobre la GMST de CLIMADA, sintético) y al cuaderno de Cartagena.
- Resultados de referencia: la Tmáx supera 35 °C en 37 % de los días y la Tmín supera 24 °C en 60 % (los umbrales absolutos de uso común no discriminan); con percentiles locales, los días calurosos pasan de 10 % a 48 %, 64 % y 77 % hacia 2061–2080; la superficie construida es 6,1 °C más caliente que la referencia rural; el Humidex observado supera 45 en 71 % de los días; el riesgo relativo se concentra en el sur y el sureste.
- Cambios en este libro: el caso aplicado de 309 pasó de Cartagena a Montería; se actualizaron 23 y 41 y la entrada del bib (`romero2026crc001` reemplaza a `romero2026crc002`). El código nuevo de descarga fuerza IPv4 para el servidor THREDDS de la NASA (Python tardaba 75 s por catálogo) y usa el servicio de subconjuntos NCSS en lugar de OPeNDAP.
- Pendiente de verificar: las categorías del Humidex contra Masterton y Richardson (1979), y las cifras de los resúmenes de Esteban-Cantillo y Ávila-Díaz contra el texto completo.
- Pendiente de la ciudad: datos sociales por manzana (censo DANE 2018), función de impacto del calor validada, humedad proyectada (`hurs`) y completar los vacíos de Los Garzones.

## Pendientes consolidados (2026-11-02)

Resumen de todo lo abierto al cierre de la sesión. Estado: todo lo hecho está desplegado (último commit `8b3bcd6`).

### A. Contenido del libro
1. **Verificar cifras de resúmenes contra el texto completo.** Las «Síntesis de evidencia» de 301–312, 316 y 319 salen de resúmenes. `ragrd evidencia` solo cubre cifras de tablas con cita; extenderlo al texto corrido y a las «Lecturas conjuntas». Prioridad: avenidas torrenciales (Mocoa, Cali), sismos y movimientos en masa.
2. **Capítulos provisionales por reforzar:** erosión costera (306), erosión fluvial (307), olas de calor (309), vendavales (312) y Natech (319). Faltan resultados completos de Soledad (vendavales) y de los estudios de calor.
3. **Tsunami:** contrastar la tabla de observaciones de 1979 (en especial el arribo de Salinas, 35 min a unos 460 km) con Herd et al. (1981) y la base de la NOAA. El cuaderno piloto crc002 de la UNGRD sigue sin validar.
4. **Natech:** conseguir los cuatro trabajos sin PDF (oleoductos y deslizamientos 2021, sistema de calificación 2022, revisión sistemática de 2024, derrames por fenómenos hidrológicos extremos 2025) y buscar casos colombianos con fuente primaria; medir qué fracción de los 3 466 eventos tecnológicos de la UNGRD (1998–2017) fue Natech.
5. **Amenazas de la hoja sin capítulo:** choque financiero (8 filas), agentes biológicos (7), perturbación geomagnética (7), contaminación del aire (6), enfermedades transmitidas por vectores, dengue y leptospirosis, residuos, falla de puente y de represa, entre otras. Decidir cuáles merecen capítulo (la web GRD ya tiene grupos biológicas, tecnológicas, sociales y extraterrestres).
6. **Los 249 registros «POR DETERMINAR»** de `AMENAZA_ESPECIFICA` (60 con PDF): clasificar con el skill `vigilancia-cti-clasificacion-hips` y decidir si alimentan algún capítulo.
7. **Parte 4 (vulnerabilidad):** curvas de daño con ejemplos de Colombia (4.2) y curvas por IDF para avenidas torrenciales.
8. **PMGRD (5.3):** verificar la vigencia de la guía y del Marco Estratégico 2018–2022; leer el Decreto 2157 de 2017 y la guía de respuesta municipal.
9. **Guías nacionales sin leer** en `referencia_colombia`: clasificación de movimientos en masa, Estrategia Nacional de Respuesta a Emergencias, guía de respuesta municipal y modelo nacional de amenaza sísmica. Del documento de avenidas torrenciales solo se leyeron las secciones clave (cap. 3, 5, 6 y 8.2 a medias).
10. **Marco normativo (1.3):** contrastar con el texto oficial los artículos de la Ley 1523 y sus decretos (ya listado en «Cifras y datos por verificar»).
11. **Estilo del texto:** `/topic-sentence` se aplicó a las «Lecturas conjuntas». Falta aplicarlo a los párrafos introductorios de cada capítulo y de las partes 1, 2, 4 y 5.

### B. Fuentes y datos
1. **PDFs sin copia local:** 454 filas de la hoja con «PDF disponible = No». Descarga de acceso abierto: 300 con versión abierta sin enlace directo (abrir los enlaces de `fuentes/vig/descargas.json`), 174 sin acceso abierto (acceso institucional o pedir a los autores), 22 con error de red por reintentar. No se evaden bloqueos de los sitios.
2. **Errores de la hoja Vigilancia_CTeI** (reportar al responsable):
   - fila 884 (SUDS en Ibagué): el DOI corresponde a otro artículo (2018);
   - DOI mal formados o que no resuelven (varios en sismos, incendios y erosión costera) y 49 filas con DOI sin metadatos en Crossref;
   - 48 grupos de DOI repetidos (51 filas de más) y registros que mezclan preprint y versión publicada;
   - 47 registros sin DOI y 48 filas reservadas vacías;
   - dos años 2027 (IDs 942 y 950).
3. **Metadatos APA:** las entradas sin DOI en «Bibliografía recomendada» no tienen autores; completarlos a mano o con OpenAlex.
4. **Claves del bib:** hay claves poco legibles (por ejemplo `departamento2023analysis`, `facultad2021flood`, `universidad2020modelacion`) porque Crossref devolvió la afiliación como autor; renombrarlas.

### C. RAG-GRD (`../../RAG-GRD`)
1. Indexar los PDFs nuevos cada vez que se agreguen (`python3 -m ragrd indexar`); los 454 sin copia siguen fuera.
2. Consultas bilingües: el acierto@5 cae a 64–69 % en las tandas con documentos en inglés; valorar traducción automática de la consulta con `consultas/sinonimos.yml` o embeddings.
3. Un archivo (`Cadena - 2022 … Galeras volcano.pdf`) es una página HTML guardada como `.pdf`: conseguir el PDF real por vía institucional.
4. Extraer una tabla estructurada por artículo (diseño, lugar, método, resultado, cifra) para acelerar la síntesis de evidencia.

### D. Frontend y publicación
1. Rótulo «Figure N» en inglés en los pies de figura (rótulo del tema).
2. Las ilustraciones de cabecera existen para 14 amenazas y 5 partes; faltan para «Recursos» y para las páginas de los cuadernos (313 a 318). Revisar contraste y lectura en modo oscuro y en celular.
3. Botones de Colab: los cuadernos 317 y 318 apuntan a rutas del repositorio `mromerot/teoria-riesgos`; comprobar que abren tras el despliegue.
4. `mromerot.github.io/web`: actualizar el enlace a «3. Amenazas» (usa `index-3`), el menú de `docs/datascience` y la sección GRD (grupos y capítulos nuevos: avenidas torrenciales, Natech, PMGRD).
5. El kernel `python3` del usuario apunta a un entorno inexistente; los cuadernos se ejecutan con `JUPYTER_DATA_DIR` vacío (`scripts/cuadernos/construir.py 313 314 315 317 318`).

### E. Decisiones pendientes del usuario
- ¿Qué amenazas sin capítulo (A5) se incorporan y en qué orden?
- ¿Se extiende la verificación del RAG al texto corrido (A1) antes de pasar a nuevas ciudades?
- `eva-core` (aplazado): ¿se extrae como paquete común para Leticia, SIDRo y Sincelejo?
- Aplicar el libro a una ciudad piloto (Sincelejo en curso) y registrar qué falta en el libro.

## Rebanada R5 (2026-11-15): lo aprendido en Cali vuelve al libro

- Capítulos editados: `41_exposicion` (chequeo de completitud, fuentes de huellas, términos de uso, población), `305_inundacion` (HAND como tamizaje y contraste con la amenaza oficial) y `52_lista_ciudad` (pasos nuevos y contrato de salida).
- `references.bib`: 7 entradas nuevas (GHSL, Overture, IDESC catastro, IDESC amenaza fluvial, términos de la IDESC, DANE InfoDane Cali, OpenHVRA), cada una con su estado de lectura.
- Skill `nueva-ciudad` actualizado con las reglas del contrato, de las huellas y de los términos de uso.
- **Regla aplicada:** las cifras del piloto de Cali derivadas del catastro NO se publican en el libro (términos de la IDESC) y el piloto no está publicado: se resumen de forma cualitativa en recuadros «Observación propia, sin publicar (por verificar)». Cuando la Alcaldía autorice, se reemplazan por las cifras y por una cita al piloto.
- Libro construido con `myst build --html` sin avisos. Sin commit ni despliegue.

## Línea base: clima departamental (2026-11-21)

- Cuaderno en `book/recursos/linea_base/`; se reconstruye con `python scripts/cuadernos/construir.py LB01` (entorno `_envs/linea-base`, `JUPYTER_DATA_DIR` vacío). La caché de TerraClimate (`datos/terraclimate_*.nc`) no se versiona.
- Hallazgos: el catálogo del IDEAM (hp9r-jxuu) devuelve cada estación duplicada y con latitud y longitud intercambiadas en el campo anidado; el THREDDS de TerraClimate devolvía respuestas vacías, por lo que se usa la copia Zarr del Planetary Computer (hasta 2021).
- Pendiente: validar contra estaciones largas del IDEAM; revisión de la interpretación por el autor; probar con otros departamentos; versión con ERA5-Land o CHIRPS hasta el año actual.

- 2026-11-21 (2): se añadió el análisis de ondículas (3.6 y 4.9; adaptado del Wavelet Cookbook de Project Pythia, con significancia contra ruido rojo y cono de influencia) y el ONI completo hasta ASO 2026 (años ENSO 2021–22 a 2025–26 solo descritos; ASO 2026 = +2,46 °C, El Niño en curso). **Pendiente:** TerraClimate termina en 2021; el plan es pasar a ERA5 mensual (CDS, 1940–2026), a la espera de la clave de API del CDS (se guarda en `~/.cdsapirc`, fuera del repo).

## Brechas climáticas, segunda ronda (2026-12-28)

- Capítulos nuevos: 2.4 validación y sensibilidad, 4.4 infraestructura crítica, 322 salud y clima (provisional). Cuaderno nuevo: 321 lluvia extrema en Montería, con 450 series anuales de NEX-GDDP-CMIP6 resumidas en `scripts/cuadernos/indices_lluvia_monteria.csv`.
- Ampliados: 1.2, 1.3, 2.1, 2.3, 305, 306, 308, 4.3, 5.2 y 5.3. Detalle y lo que falta en `plan/02_brechas_climaticas.md`.
- **Interfaz (R4):** cambian la lista de verificación, el contrato de salida (`sensibilidad.csv`, `valor_expuesto_usd` opcional), el validador (pruebas de cordura) y la clave `salud` de `nueva_ciudad.py`. Las ciudades ya creadas conservan su copia anterior.
- Revisión humana pendiente: interpretación del cuaderno 321, capítulo de salud y procedimiento de interrupción de servicios.

## Rebanada R5: lo aprendido en Sincelejo vuelve al libro (2026-12-29)

- Se aplicaron las 17 lecciones de `sincelejo/resultados/retroalimentacion.md`: capítulos 2.4, 304, 308, 312, 322, 4.4 y 5.2.
- Indicadores de servicio nuevos (308): robustez, recuperación en horas y punto débil. Los dos primeros se adaptan de Muñoz Pinzón et al. (2026, IDRiM Journal), leído completo salvo las ecuaciones del anexo, que se leyó solo en texto. Reservas anotadas: la tabla 2 es incoherente, y anuncia 20 escenarios pero el artículo describe 15.
- Contrato: `tipo_analisis` (`perdidas` o `indicadores`), estado `no_aplica` y tabla `servicio.csv`. Los proyectos sin `tipo_analisis` (Cali) siguen funcionando, con un aviso.
- `nueva_ciudad.py --completar` agrega los archivos de gestión que faltan en un proyecto existente.
- Pendiente: revisión humana del capítulo de salud; probar los indicadores con el registro de un operador y en una ciudad con embalses (Bogotá).
- Publicado el 2026-12-29, antes que Sincelejo.
