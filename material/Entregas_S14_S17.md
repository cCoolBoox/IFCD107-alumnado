# 📅 Entregas del proyecto · S14 a S17 de un vistazo

> **Qué es:** una página con **cuándo se entrega** cada sprint del proyecto final, **qué documentos** van en cada uno y **dónde** se guardan en el repositorio del equipo (`ifcd107-equipo-…`).
> **Detalle de cada fichero** (de dónde sale, qué hacer con él y cómo se evalúa): `sprints/SNN/3_Reto/2_Entregar/entrega_y_rubrica.md`.
> **Regla de siempre:** lo que no está subido a la hora indicada, no cuenta. **Nunca** se suben claves, contraseñas ni datos personales.

![Infografía de las entregas S14 a S17](img/infografia_entregas_S14_S17.png)

*La imagen resume esta página; abajo, el detalle.*

---

## 1 · Fechas

| Sprint | Días de clase | **Entrega** | Qué se entrega |
|---|---|---|---|
| **14 · Definir** | jue 26/11 · vie 27/11 · lun 30/11 | **26/11 antes de las 14:30:** `ficha_proyecto.md` (el 27/11 el docente da *go / no-go*; si pide cambios, se sube corregida). **30/11, 14:30:** el resto en `sprint-14/` | 6 ficheros del equipo + 1 autoevaluación por persona |
| **15 · Experimentar** | mar 1/12 · mié 2/12 · jue 3/12 | **3/12, 14:30** (modelo candidato elegido) | 6 ficheros del equipo + 1 autoevaluación por persona |
| **16 · Cerrar** | vie 4/12 · mié 9/12 · jue 10/12 *(no hay clase el 7 y el 8)* | **10/12, 14:30: congelación.** Último *push* y etiqueta `v1.0-entrega`; lo que no esté subido, no cuenta | 9 ficheros del equipo + 1 autoevaluación por persona (+ coevaluación individual al docente, fuera del repo) |
| **17 · Contar** | vie 11/12 · lun 14/12 | **11/12:** versión de ensayo del PDF. **14/12 antes de las 8:30:** PDF final. **14/12:** defensa (08:30–10:30). Después de las defensas, se sube el relato y las autoevaluaciones | 2 ficheros del equipo + 1 autoevaluación por persona |

**Cuántos ficheros se suben:** un equipo de 3 sube **9** en S14, **9** en S15, **12** en S16 y **5** en S17 (los del equipo + una autoevaluación por persona).

---

## 2 · Qué documento va en cada sprint

**Sprint 14 → `sprint-14/`** *(y dos ficheros en la raíz)*

| Fichero | Para qué sirve |
|---|---|
| `ficha_proyecto.md` | Resumen del proyecto en 1 página (**el primer día**) |
| `plan_datos_licencias.md` | Fuentes, licencia, variables, calidad, linaje, partición y privacidad |
| `01_eda.ipynb` | Análisis de los datos |
| `02_baseline.ipynb` | Modelo más simple y su métrica |
| `backlog_y_sprints.md` | 10-15 historias, objetivo de cada sprint y retros |
| `riesgos_eticos.md` | Checklist, clasificación RGPD / AI Act y mínimo 5 riesgos propios |
| `autoevaluacion_nombre.md` | **Una por persona** (la coevaluación va dentro) |
| `descargar_datos.py` | Solo si no subís los datos |
| **`README.md` y `requirements.txt`** | **A la raíz del repo**, no a `sprint-14/` |
| Datos | A `data/`, solo si la licencia lo permite y pesan poco |

**Sprint 15 → `sprint-15/`**

| Fichero | Para qué sirve |
|---|---|
| `registro.csv` | Una fila por prueba, de todas las personas; el baseline, primera fila |
| `03_modelos.ipynb` | Cuaderno compartido: modelos, comparación, fugas y test; corre de arriba abajo |
| `justificacion_candidato.md` | 1 página: por qué ese candidato (rendimiento, coste, claridad) |
| `modelo_candidato.joblib` *(o `.keras` / `.pt`)* | El modelo elegido |
| `metadatos.json` | Versión, fecha, métricas y variables |
| `explicacion_modelo.png` | Importancia de variables (o Grad-CAM) |
| `autoevaluacion_nombre.md` | **Una por persona** |

*Si el modelo pesa más de 25 MB no se sube por el navegador: se avisa al docente y `metadatos.json` explica cómo regenerarlo.*

**Sprint 16 → `sprint-16/`**

| Fichero | Para qué sirve |
|---|---|
| `README.md` | Versión final (también al día en la raíz) |
| `notebooks/04_evaluacion.ipynb` | Test, gráficos, análisis de errores, subgrupos y mitigación |
| `demostrador/logica.py`, `app.py`, `requirements.txt` | La app que prueba el modelo |
| `demostrador/tests/test_logica.py` | Pruebas de sentido común (`pytest`) |
| `docs/riesgos_eticos.md` | Riesgos cerrados, con estado y evidencia |
| `docs/model_card.md` | Ficha del modelo, máximo 2 páginas |
| `docs/memoria_tecnica.pdf` | 10-15 páginas |
| `docs/demo.mp4` | Vídeo plan B; solo si pesa menos de 25 MB (si no, enlace en el README) |
| `autoevaluacion_nombre.md` | **Una por persona** |

*Extras opcionales:* `demostrador/api.py` y `demostrador/modelo/`. **No se suben:** `checklist_congelacion.md` (se rellena en papel o en el tablero) y la coevaluación individual (se entrega al docente).

**Sprint 17 → `sprint-17/`**

| Fichero | Para qué sirve |
|---|---|
| `presentacion_defensa.pdf` | Máximo 12 diapositivas (ensayo el 11/12; la final sustituye a la del ensayo) |
| `plantilla_storytelling.md` | Relato preparado y «Revisión con la rúbrica» |
| `autoevaluacion_nombre.md` | **Una por persona** |
| `guion_defensa.md`, `presentacion_reserva.pdf` | Opcionales |

*No se suben:* el vídeo plan B (lo lleváis en el ordenador) ni la memoria y el demostrador, que ya están congelados desde el 10/12.

---

## 3 · Estructura final del repositorio del equipo

```
ifcd107-equipo-…/
├── README.md                      # puerta de entrada (versión final en S16)
├── requirements.txt               # versiones fijas
├── data/                          # solo si la licencia permite subir los datos
├── sprint-14/                     # DEFINIR
│   ├── ficha_proyecto.md
│   ├── plan_datos_licencias.md
│   ├── 01_eda.ipynb
│   ├── 02_baseline.ipynb
│   ├── backlog_y_sprints.md
│   ├── riesgos_eticos.md
│   ├── descargar_datos.py         # solo si no subís los datos
│   └── autoevaluacion_<nombre>.md # una por persona
├── sprint-15/                     # EXPERIMENTAR
│   ├── registro.csv
│   ├── 03_modelos.ipynb
│   ├── justificacion_candidato.md
│   ├── modelo_candidato.joblib
│   ├── metadatos.json
│   ├── explicacion_modelo.png
│   └── autoevaluacion_<nombre>.md
├── sprint-16/                     # CERRAR
│   ├── README.md
│   ├── notebooks/04_evaluacion.ipynb
│   ├── demostrador/               # logica.py, app.py, requirements.txt, tests/
│   ├── docs/                      # memoria_tecnica.pdf, model_card.md, riesgos_eticos.md, demo.mp4
│   └── autoevaluacion_<nombre>.md
└── sprint-17/                     # CONTAR
    ├── presentacion_defensa.pdf
    ├── plantilla_storytelling.md
    └── autoevaluacion_<nombre>.md
```

---

## 4 · Antes de cada entrega

- [ ] Cada persona ha subido **con su propia cuenta** (todas aparecen en el historial).
- [ ] Los ficheros están en la carpeta de su sprint (y `README.md` y `requirements.txt` en la raíz).
- [ ] Hay **una autoevaluación por persona**, no una por equipo.
- [ ] Alguien que no escribió esa parte la ha revisado con la rúbrica.
- [ ] En S16: la lista de congelación está pasada y la etiqueta `v1.0-entrega` creada **antes de las 14:30**.

**Más:** [Cómo entregar en GitHub](5.%20Como_entregar_en_GitHub.md) · [Calendario completo](calendario_sprints.md) · [Reglas y rúbrica del proyecto](../proyecto-final/briefs_y_rubrica.md) · [Manual del proyecto de IA](Manual_del_proyecto_de_IA.md)
