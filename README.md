![IFCD107 · Especialista en Inteligencia Artificial](material/img/banner.png)

# 🧠 IFCD107 · Especialista en Inteligencia Artificial

> **230 horas · 16 de octubre – 14 de diciembre de 2026 · de 08:30 a 14:30**
> Acción 25-38/012242 · Servicio Canario de Empleo

Este documento es tu **mapa del curso**. En 10 minutos sabrás qué vamos a hacer, en qué orden, cómo se trabaja y cómo se evalúa.

## 🚀 Empieza aquí (9 pasos)

| Paso | Qué haces | Dónde |
|---|---|---|
| **1** | Entiende cómo funciona el curso | [`material/00_Como_funciona_el_curso.pdf`](material/00_Como_funciona_el_curso.pdf) |
| **2** | Crea tu cuenta de GitHub (si no tienes) | [`material/01_Primeros_pasos_con_GitHub.pdf`](material/01_Primeros_pasos_con_GitHub.pdf) |
| **3** | Tus dos primeros días, hora a hora | [`material/guia_primeros_dos_dias.md`](material/2.%20Guia_primeros_dos_dias.md) |
| **4** | Sigue tu ruta, sprint a sprint | [`material/mi_ruta_del_curso.md`](material/1.%20Mi_ruta_del_curso.md) |
| **5** | Consulta qué toca cada día | [`material/guia_dia_a_dia.md`](material/3.%20Guia_dia_a_dia.md) |
| **6** | Aprende cómo se trabaja un reto (léelo antes del Sprint 0) | [`material/4. Como_se_trabaja_un_reto.md`](material/4.%20Como_se_trabaja_un_reto.md) |
| **7** | Aprende a subir tus respuestas a GitHub (cada entrega) | [`material/5. Como_entregar_en_GitHub.md`](material/5.%20Como_entregar_en_GitHub.md) |
| **8** | Elige modelo con el atlas de algoritmos (S7–S12) | [`material/6. Atlas_de_algoritmos.md`](material/6.%20Atlas_de_algoritmos.md) |
| **9** | Mira qué vas a construir: el proyecto final y cada sprint | [`material/7. Que_construiras_en_el_curso.md`](material/7.%20Que_construiras_en_el_curso.md) |

> 💡 **Consejo sobre los PDF:** dentro de GitHub, la vista previa de un PDF **no abre sus enlaces**. Pulsa **Download** (descargar) y ábrelo con tu lector de PDF (Chrome, Edge, Adobe o el del móvil): ahí todos los enlaces funcionan.

**No necesitas instalar nada ni saber programar.** Todo se hace desde el navegador. Más abajo tienes el mapa completo del curso, para cuando quieras el detalle.

**Índice del mapa:** [1. La idea en una frase](#1-la-idea-en-una-frase) · [2. El viaje completo](#2-el-viaje-completo) · [3. Calendario](#3-calendario-de-un-vistazo) · [4. Cómo es un sprint](#4-cómo-es-un-sprint) · [5. Los 18 sprints](#5-los-18-sprints) · [6. El cliente](#6-el-cliente-turisdata-canarias) · [7. El proyecto final](#7-el-proyecto-final) · [8. Evaluación](#8-cómo-se-evalúa) · [9. Herramientas](#9-herramientas) · [10. Este repositorio](#10-cómo-usar-este-repositorio)

---

## 1. La idea en una frase

**No vas a "ver" inteligencia artificial: vas a trabajar como consultor de IA para un cliente real (ficticio) durante 39 sesiones.**

Cada equipo de 3–4 personas es una **consultora**. Cada semana el cliente plantea un problema, aprendes lo necesario para resolverlo y entregas algo que funciona. Al final, cada equipo defiende un proyecto completo.

```mermaid
flowchart LR
    A["📚 Teoría<br/>entiendes"] --> B["🛠️ Práctica<br/>pruebas con guía"]
    B --> C["🎯 Reto del cliente<br/>lo aplicas en equipo"]
    C --> D["🔁 Review y retro<br/>enseñas y mejoras"]
    D --> A
```

---

## 2. El viaje completo

El curso tiene **tres etapas**. La primera no usa Python: primero entiendes qué es la IA y cómo trabajar. La segunda es el bloque técnico. La tercera es tu proyecto.

```mermaid
flowchart TD
    subgraph A["🟦 ETAPA A · Entender (sin Python) · 66 h · Sprints 0-3"]
        A1["Trabajar en equipo<br/>Scrum y Design Thinking"] --> A2["Qué es la IA,<br/>cómo aprende y cómo usarla bien"]
        A2 --> A3["Matemáticas y estadística<br/>que hay detrás"]
        A3 --> A4["Datos y AutoML:<br/>primer modelo sin programar"]
    end
    subgraph B["🟩 ETAPA B · Construir (todo Python) · 102 h · Sprints 4-13"]
        B1["Python para IA"] --> B2["Datos limpios<br/>y preparados"]
        B2 --> B3["Machine Learning<br/>regresión, árboles, clustering"]
        B3 --> B4["Redes neuronales<br/>imagen, texto, series"]
        B4 --> B5["Contar y visualizar<br/>los resultados"]
    end
    subgraph C["🟧 ETAPA C · Demostrar · 62 h · Sprints 14-17"]
        C1["Elegir reto<br/>y datos"] --> C2["Modelar<br/>y experimentar"]
        C2 --> C3["Evaluar, IA responsable<br/>y entregar"]
        C3 --> C4["Storytelling<br/>y defensa"]
    end
    A --> B --> C
```

### Qué aprenderás, en un mapa

```mermaid
mindmap
  root((IA aplicada))
    Fundamentos
      Qué es la IA
      Tipos de aprendizaje
      CRISP-DM
      Ética, sesgo y normativa
    Base técnica
      Matemáticas
      Estadística
      Python
      SQL y NoSQL
    Machine Learning
      Regresión
      Clasificación
      Árboles y ensembles
      Clustering y recomendación
    Deep Learning
      Redes densas
      Visión CNN
      Series temporales
      Lenguaje y LLM
    Profesional
      Scrum
      Design Thinking
      Visualizar resultados
      Storytelling
```

### Las horas, por módulo

| Etapa | Módulo | Horas | Para qué sirve |
|---|---|---|---|
| 🟦 A | **M1a** Fundamentos de IA | 20 | Entender qué es y qué no es la IA |
| 🟦 A | **M6a** Bases de datos SQL/NoSQL | 4 | Guardar y consultar datos |
| 🟦 A | **M7** Auto Machine Learning | 10 | Primer modelo sin programar |
| 🟦 A | **M8** IA responsable | 5 | Usarla con criterio ético y legal |
| 🟦 A | **Softskills** Scrum + Design Thinking | 7 | Trabajar en equipo |
| 🟩 B | **M1b** Python + mates aplicadas | 22 | Tu herramienta de trabajo |
| 🟩 B | **M6b** CRUD desde Python | 1 | Conectar Python con datos |
| 🟩 B | **M2** Exploración de datos | 5 | Conocer y limpiar el dato |
| 🟩 B | **M3** Machine Learning | 40 | Los algoritmos clásicos |
| 🟩 B | **M4** Redes neuronales | 50 | Imagen, texto, series y LLM |
| 🟩 B | **M5** Visualización de resultados | 3 | Contar lo que hace el modelo |
| 🟧 C | **M9** Caso práctico (proyecto) | 60 | Tu proyecto final |
| 🟧 C | **Softskills** Storytelling | 3 | Defender tu trabajo |

Detalle completo, unidad por unidad, en [`material/temario.md`](material/temario.md).

---

## 3. Calendario de un vistazo

```mermaid
gantt
    title Los sprints del curso (el 13 va dentro del 12)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m
    section Etapa A · Entender
    S0 Arranque ágil                  :a0, 2026-10-16, 4d
    S1 Qué es la IA                   :a1, 2026-10-20, 2d
    S2 Mates y estadística            :a2, 2026-10-22, 2d
    S3 Del dato al modelo             :a3, 2026-10-26, 5d
    section Etapa B · Construir
    S4 Python para IA                 :b4, 2026-11-03, 2d
    S5 Mates en código                :b5, 2026-11-04, 2d
    S6 Datos listos para modelar      :b6, 2026-11-06, 4d
    S7 ML supervisado                 :b7, 2026-11-10, 2d
    S8 Árboles, ensembles y SVM       :b8, 2026-11-11, 2d
    S9 Segmentar y recomendar         :b9, 2026-11-13, 4d
    S10 Redes neuronales              :b10, 2026-11-17, 2d
    S11 Visión por computador         :b11, 2026-11-19, 2d
    S12 Lenguaje, series y S13           :b12, 2026-11-23, 3d
    section Etapa C · Demostrar
    S14 Reto, equipo y datos          :c14, 2026-11-26, 5d
    S15 Modelado y experimentos       :c15, 2026-12-01, 3d
    S16 Evaluación y entrega          :c16, 2026-12-04, 7d
    S17 Storytelling y defensa        :c17, 2026-12-11, 4d
```

**Días sin clase:** 2/11, 7/12 y 8/12. **Última sesión:** 14/12, 2 h de defensas finales (08:30–10:30) más un cierre de unos 30 min. Calendario con horas exactas: [`material/calendario_sprints.md`](material/calendario_sprints.md). **Calendario interactivo online** (marca el sprint en curso y enlaza los tests): <https://ccoolboox.github.io/IFCD107-alumnado/material/calendario_sprints.html>.

---

## 4. Cómo es un sprint

Un sprint dura entre 1 y 6 días lectivos. Todos tienen la misma forma:

```mermaid
flowchart LR
    P["📋 Planning<br/>30 min<br/>qué haremos"] --> T["📚 T · Teoría<br/>conceptos y demos"]
    T --> PR["🛠️ P · Práctica<br/>laboratorios guiados"]
    PR --> PBL["🎯 PBL<br/>reto del cliente<br/>en equipo"]
    PBL --> R["🔁 Review + retro<br/>última hora"]
```

| Tipo de hora | Qué haces | Cómo lo hacemos |
|---|---|---|
| **T · Teoría** | Entiendes el concepto | Presentación, demostraciones, ejemplos |
| **P · Práctica** | Lo pruebas con guía | Notebooks, solo o en parejas |
| **PBL** | Resuelves un reto del cliente | En equipo, con entregable |

**Rituales de cada sesión**
- **Daily (10 min)** al empezar: qué hice, qué haré, qué me bloquea.
- **Review (5 min por equipo)** al cerrar el sprint: enseñas tu entregable.
- **Retrospectiva:** qué mantenemos y qué cambiamos.
- **Roles rotativos:** cada sprint cambia quién es *Scrum Master* y quién es responsable técnico.

**Definition of Done (vale para todos los retos):** entregable reproducible (notebook o documento) + README + subido a Git + autoevaluación y coevaluación rellenadas.

---

## 5. Los 18 sprints

Cada sprint responde a **una pregunta del cliente** y termina en **un reto**.

### 🟦 Etapa A · Entender

| # | Fechas | Pregunta del cliente | Reto que entregas |
|---|---|---|---|
| **0** | 16–19/10 | ¿Cómo vamos a trabajar y con quién? | Constituir la consultora |
| **1** | 20–21/10 | ¿Dónde puede ayudar la IA y qué riesgos tiene? | Auditoría de oportunidades de IA |
| **2** | 22–23/10 | ¿En qué se apoyan los modelos y cuándo no fiarnos de un dato? | ¿Nos fiamos de este informe? |
| **3** | 26–30/10 | ¿Podemos tener un primer modelo funcionando sin programar? | Primer modelo en producción |

### 🟩 Etapa B · Construir

| # | Fechas | Pregunta del cliente | Reto que entregas |
|---|---|---|---|
| **4** | 3–4/11 | ¿Cómo automatizamos lo que hicimos a mano? | Herramientas internas |
| **5** | 4–5/11 | ¿Podemos demostrar con código lo que vimos en teoría? | ¿La ocupación depende de esto? |
| **6** | 6 y 9/11 | ¿Están los datos en condiciones de entrenar algo fiable? | Datos sucios, cliente impaciente |
| **7** | 10–11/11 | ¿Podemos predecir el precio o la cancelación? | Precio y cancelación |
| **8** | 11–12/11 | ¿Cuál es el mejor modelo y cuánto cuesta mantenerlo? | Duelo de modelos |
| **9** | 13 y 16/11 | ¿Qué tipos de cliente tenemos y qué les ofrecemos? | Conocer al huésped |
| **10** | 17–18/11 | ¿Una red neuronal mejora al ML clásico y a qué precio? | ¿Vale la pena la red? |
| **11** | 19–20/11 | ¿Podemos aprovechar las imágenes del cliente? | Visión artificial para el cliente |
| **12** | 23–25/11 | ¿Qué dicen los clientes y qué pasará mañana? | Escuchar al cliente |
| **13** | 25/11 (dentro del 12) | ¿Cómo enseñamos y defendemos los resultados? | Informe visual para dirección |

### 🟧 Etapa C · Demostrar (proyecto final)

| # | Fechas | Foco | Entregable |
|---|---|---|---|
| **14** | 26–30/11 | Reto, equipo y datos | Ficha de proyecto (antes de las 14:30 del 26/11) |
| **15** | 1–3/12 | Modelado y experimentos | Baseline y modelos comparados |
| **16** | 4–10/12 | Evaluación, IA responsable y entrega | Demostrador + memoria técnica |
| **17** | 11 y 14/12 | Storytelling, ensayos y defensa | Defensa ante el tribunal |

---

## 6. El cliente: TurisData Canarias

Durante todo el curso trabajas para **TurisData Canarias**, una empresa **ficticia** de alojamiento y experiencias turísticas que quiere incorporar IA. Sus datos y problemas son inventados, pero realistas.

```mermaid
flowchart LR
    Q1["Reservas y<br/>cancelaciones"] --> M1["Predecir<br/>cancelaciones"]
    Q2["Precios y<br/>ocupación"] --> M2["Predecir precio<br/>y demanda"]
    Q3["Perfiles de<br/>huéspedes"] --> M3["Segmentar y<br/>recomendar"]
    Q4["Fotos de<br/>alojamientos"] --> M4["Clasificar<br/>imágenes"]
    Q5["Reseñas y<br/>políticas"] --> M5["Analizar texto<br/>y asistente RAG"]
```

Cada reto añade una pieza. Al llegar al proyecto final ya habrás resuelto problemas de datos, modelos clásicos, imagen y texto.

---

## 7. El proyecto final

Las últimas jornadas (26/11 – 14/12) son para un proyecto de equipo. Eliges entre **cuatro briefs** o propones uno libre:

| Brief | Tipo de problema |
|---|---|
| 1 · Demanda turística | Previsión de llegada de visitantes por isla y mes (series temporales) |
| 2 · Cultivos | Clasificación de imágenes con CNN y *transfer learning* |
| 3 · Orientación de FP | Asistente con LLM y RAG que cita sus fuentes |
| 4 · Demanda eléctrica | Series temporales e integración de renovables |

**Qué debe tener tu proyecto (resumen):** problema con métricas de éxito · datos con fuente y licencia · baseline + al menos 3 modelos · una red neuronal (o RAG) · gráficos de evaluación · análisis ético y de riesgo · demostrador ejecutable · repositorio Git reproducible · evidencia Scrum · memoria técnica · defensa de **todo** el equipo.

```mermaid
flowchart LR
    F14["26/11 Arranca<br/>el proyecto"] --> F27["27/11 Ficha<br/>go / no-go"]
    F27 --> F10["10/12 Congelación<br/>del código"]
    F10 --> F14D["11–14/12 Defensa"]
```

Toda la información en [`proyecto-final/briefs_y_rubrica.md`](proyecto-final/briefs_y_rubrica.md). ¿Cuántos sprints tiene? Son 4 (14–17); en [esta guía](sprints/S13/3_Reto/1_Trabajar/plantillas/guia_cuantos_sprints_tiene_el_proyecto.md) aprendes a decidir qué cabe en ellos.

---

## 8. Cómo se evalúa

El resultado final es **Apto / No Apto**. Se evalúa con cuatro instrumentos:

| Instrumento | Cuándo | Peso orientativo |
|---|---|---|
| Tests de conocimientos | Al cierre de M1a, M3 (en dos partes), M4 y del bloque M6–M8 | **30 %** |
| Ejercicios y entregas prácticas | Continua (cada reto) | **30 %** |
| Participación y trabajo en equipo | Continua y en el proyecto | **10 %** |
| Proyecto final: entrega + defensa | 11–14/12 | **30 %** |

**Los 5 tests (se pueden abrir en cualquier momento; en clase se hacen el día indicado; el enlace está también en el README del sprint):**

| Test | En clase | Sprint | Enlace |
|---|---|---|---|
| M1a · Fundamentos de IA | vie 23/10 | S02 | [abrir](https://ccoolboox.github.io/IFCD107-alumnado/sprints/S02/tests/test_M1a.html) |
| Bloque M6–M8 · SQL, AutoML e IA responsable | mar 27/10 | S03 | [abrir](https://ccoolboox.github.io/IFCD107-alumnado/sprints/S03/tests/test_M6-M8.html) |
| M3 · parte 1 (UD 3.1–3.4) | mié 11/11 | S07 | [abrir](https://ccoolboox.github.io/IFCD107-alumnado/sprints/S07/tests/test_M3_parte1.html) |
| M3 · parte 2 (UD 3.5–3.8) | jue 12/11 | S08 | [abrir](https://ccoolboox.github.io/IFCD107-alumnado/sprints/S08/tests/test_M3_parte2.html) |
| M4 · Redes neuronales | mié 25/11 | S12 | [abrir](https://ccoolboox.github.io/IFCD107-alumnado/sprints/S12/tests/test_M4.html) |


- La **evaluación inicial** de la primera sesión no puntúa: sirve para saber desde dónde partimos.
- Para ser *Apto* hay que superar cada instrumento con **al menos el 50 %** y cumplir la asistencia mínima de la acción.
- Los pesos y umbrales son orientativos y se confirmarán con los requisitos oficiales.

---

## 9. Herramientas

| Herramienta | Para qué |
|---|---|
| **Google Colab / Jupyter** | Escribir y ejecutar código |
| **Python 3.11+** | Lenguaje principal |
| **Git y GitHub** | Guardar y compartir el trabajo del equipo |
| **Trello (o similar)** | Tablero Scrum |
| **VS Code** | Editor de código |

Todo lo que usamos tiene un nivel gratuito. **Nunca subas datos personales ni claves a un repositorio.**

👉 **Lista completa, explicada fácil y sprint a sprint:** [`material/Herramientas_del_curso.md`](material/Herramientas_del_curso.md). Si tu proyecto usa un modelo de lenguaje: [`material/Acceso_modelos_de_lenguaje.md`](material/Acceso_modelos_de_lenguaje.md).

---

## 10. Cómo usar este repositorio

> ### 📖 Cómo consultar este repositorio
> Es **público**: no hace falta invitación ni iniciar sesión para leerlo.
> 1. **Por la web (lo más cómodo):** [ccoolboox.github.io/IFCD107-alumnado](https://ccoolboox.github.io/IFCD107-alumnado/). No instalas nada.
> 2. **En GitHub:** [github.com/cCoolBoox/IFCD107-alumnado](https://github.com/cCoolBoox/IFCD107-alumnado). Navega por las carpetas y abre los archivos.
> 3. **Sin conexión:** botón verde **Code → Download ZIP** y descomprime. Es una copia: si el material cambia, tendrás que volver a descargarla.
>
> No hace falta «clonar» ni hacer *Fork*. Tu repositorio **de equipo** es otro y se crea en la actividad del Sprint 0.
>
> 📱 **Desde el móvil:** escanea el código con la cámara.
>
> <img src="material/img/qr_curso.png" alt="Código QR a la web del curso IFCD107" width="220">

| Carpeta | Qué encontrarás |
|---|---|
| [`material/`](material) | **Mi ruta del curso**, **cómo se trabaja un reto**, cómo funciona el curso, primeros pasos con GitHub, plantilla del repo de equipo, calendario y temario |
| [`sprints/`](sprints) | **Todo lo de cada sprint en su carpeta**: guía (README y PDF), presentaciones, notebooks y plantillas del reto |
| [`datos/`](datos) | Datos sintéticos de TurisData Canarias |
| [`proyecto-final/`](proyecto-final) | Briefs, requisitos y rúbrica |
| [`entregas/`](entregas) | Cómo entrega tu equipo y la tabla con el repositorio de cada equipo |

**Consejos para sacarle partido**
1. Antes de cada sprint, abre su carpeta en [`sprints/`](sprints) (empieza por el `README.md`) y lee su sección en [`material/calendario_sprints.md`](material/calendario_sprints.md). Para seguir el curso día a día, abre el [calendario interactivo online](https://ccoolboox.github.io/IFCD107-alumnado/material/calendario_sprints.html) (también en [`material/calendario_sprints.html`](material/calendario_sprints.html)): marca el sprint en curso con la fecha de tu dispositivo.
2. Tras cada sesión, revisa el notebook del laboratorio y vuelve a ejecutarlo tú.
3. Trabaja el reto con tu equipo desde el primer día del sprint, no el último.
4. Haz commits a menudo: todos los integrantes deben aparecer en el historial.
5. Para el proyecto final (S14–S17) y para cualquier proyecto futuro: el [**Manual del proyecto de IA**](material/Manual_del_proyecto_de_IA.md) explica de la idea a la defensa qué hacer en cada fase, y su [infografía](material/img/infografia_manual_proyecto.png) lo resume en una imagen. Fechas de entrega, documentos y carpetas de cada sprint, de un vistazo: [infografía](material/img/infografia_entregas_S14_S17.png) y [detalle](material/Entregas_S14_S17.md).
6. Si algo no funciona, abre un *issue* (**Issues → New issue → 🆘 Tengo una duda o un problema**) o pregunta en clase.

*Las soluciones de los retos no se publican; las de los ejercicios de práctica se publican al terminar cada jornada.*

---
📄 **Licencia:** material bajo [CC BY-NC-SA 4.0](LICENSE): puedes compartirlo y adaptarlo citando a Soultech Labs, sin uso comercial y con la misma licencia.
