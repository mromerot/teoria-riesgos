# Estado del análisis de ${nombre}

Creado: ${fecha}. Marcar `[x]`, poner fecha y notas al cerrar cada paso. Los pasos siguen la lista de verificación del libro de teoría: <https://mromerot.github.io/teoria-riesgos/lista-ciudad>.

## 1. Alcance
- [ ] Área de estudio y escala (`config/aoi.yaml`)
- [ ] Decisiones que apoyará el análisis y actores (`book/01_alcance.md`)
- [ ] Horizonte y escenarios

## 2. Inventario de amenazas
- [ ] Llenar `config/amenazas.yaml` (aplica, respaldo, historia de eventos)
- [ ] Cascadas relevantes

## 3. Datos
- [ ] Exposición (población, edificaciones, líneas vitales, suelo)
- [ ] Funciones de daño por tipo de elemento y amenaza
- [ ] Vulnerabilidad social y capacidades
- [ ] Amenaza (mapas oficiales o modelación propia)
- [ ] Tablas transcritas sumadas y comparadas con el total de su fuente
- [ ] Catálogo `config/sources.yaml` con nivel de respaldo y fecha de verificación

## 4. Línea base
${pasos_amenazas}

- [ ] Servicios (agua, energía): robustez, recuperación y punto débil, si aplica (`servicio.csv`)
- [ ] Pruebas de cordura, contraste con eventos observados y sensibilidad (`resultados/06_sintesis/sensibilidad.csv`)

## 5. Escenarios
- [ ] Escenarios y periodos elegidos y justificados
- [ ] Exposición y vulnerabilidad: ¿cambian o se fijan?
- [ ] Amenazas sensibles al clima recalculadas

## 6. Síntesis y medidas
- [ ] Combinar la PAE sin sumar PML ni mezclar índices con dinero
- [ ] Riesgos clave: severidad, urgencia, capacidad y tolerancia (`resultados/06_sintesis/priorizacion.csv`)
- [ ] Medidas por amenaza y proceso de la Ley 1523, con PAE con y sin medida (`medidas.csv`)
- [ ] Cascadas no cuantificadas y capítulos provisionales usados, declarados

## 7. Seguimiento
- [ ] Versión de datos, inventario, escenarios y fecha guardados
- [ ] `config/corrida.yaml` y `resultados/parametros.csv` completos; `python scripts/verificar_salida.py` sin errores
- [ ] Lo aprendido para el libro anotado en `resultados/retroalimentacion.md`
- [ ] Fecha y criterio para repetir el análisis
