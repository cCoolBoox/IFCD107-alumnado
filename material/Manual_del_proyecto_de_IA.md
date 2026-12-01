# 🧭 Manual del proyecto de IA · de la idea a la defensa

> **Para quién:** para vosotros, cuando el curso haya terminado y tengáis que hacer otro proyecto de IA (en un trabajo, en un máster o por vuestra cuenta).
> **Qué es:** el camino completo de los sprints 14 a 17, explicado en genérico: **qué hacer, en qué orden, cómo saber que está bien hecho y qué errores evitar**. No cuenta ningún proyecto concreto: vale para cualquier idea.
> **Cómo se lee:** de arriba abajo la primera vez; después, **solo la fase en la que estéis**. Cada fase acaba con una lista «Hecho cuando…» y con los ficheros que deberíais tener.

![Infografía del manual: las cuatro fases en una imagen](img/infografia_manual_proyecto.png)

*Versión de una imagen para tener a mano; abajo, el detalle.*

---

## 0. El mapa en una página

Un proyecto de IA son **cuatro fases**. Cada una prepara la siguiente, y **lo que decidís en la primera condiciona todo lo demás**.

| Fase | Pregunta que responde | Qué dejáis hecho | En el curso |
|---|---|---|---|
| **1 · Definir y preparar** | ¿Qué problema resolvemos, con qué datos y contra qué punto de partida? | Ficha del proyecto, plan de datos, análisis de los datos (EDA), baseline, backlog, plan ético y repositorio | S14 · 3 jornadas |
| **2 · Experimentar** | ¿Qué modelo recomendamos y cómo sabemos que no es suerte? | Registro de experimentos, cuaderno de modelos, modelo candidato guardado y su justificación | S15 · 3 jornadas |
| **3 · Cerrar** | ¿Funciona con datos nuevos, para todos, y lo puede usar y repetir otra persona? | Evaluación final, análisis de sesgos, demostrador, model card, memoria técnica y repositorio congelado | S16 · 3 jornadas |
| **4 · Contar** | ¿Entiende el cliente qué hemos hecho y de qué no debe fiarse? | Presentación, relato, demo con plan B y defensa | S17 · 2 jornadas |

**El hilo que lo une todo** (si os perdéis, volved aquí):

```
Decisión del cliente → pregunta → datos con licencia → métrica y partición (antes de ver nada)
→ baseline → modelos comparados con la misma partición → candidato elegido con validación
→ test UNA vez → sesgos y límites → demostrador → memoria → relato honesto
```

### Las 8 reglas de oro

1. **Empieza por la decisión, no por el modelo.** Si no sabéis decir *quién hace qué distinto gracias al modelo*, todavía no tenéis proyecto.
2. **Si no sabéis de dónde viene un dato y con qué licencia, no lo uséis.**
3. **Métrica, baseline y partición se escriben antes de ver resultados.** Elegirlas después es hacer trampa sin darse cuenta.
4. **El test se mira una sola vez**, con el modelo ya elegido. Todo lo demás se decide con validación.
5. **Todo se anota.** Una prueba que no está en el registro no existe. Una cifra que está en dos sitios tiene que coincidir.
6. **Todo se puede repetir.** Otra persona, en otro ordenador, sigue el README y obtiene lo mismo.
7. **Un resultado honesto vale más que uno bonito.** «Apenas mejora», «no compensa» o «falla con este grupo» son conclusiones válidas y muy valoradas. Inventar o esconder, no.
8. **Todas las personas hacen y entienden todo.** Los roles cuidan de que algo se haga bien; no significa hacerlo solo. Se nota en el historial del repositorio y en las preguntas.

### Cuánto tiempo necesita

Con el ritmo del curso (jornadas de unos 250 minutos de trabajo) las fases 1 a 3 son **9 jornadas, unas 37 horas de trabajo**, hasta la memoria; la fase 4 añade 2 jornadas más (relato, ensayos y defensa). Si lo hacéis por vuestra cuenta, **reservad una cuarta parte para la fase 1**: es la que más barato corrige errores y la que más se recorta por prisa.

> **¿Es demasiado grande?** Test: ¿cabe en unas 37 horas de trabajo? Si dudáis, recortad el alcance **ahora**, no en la fase 3.

---

## 1. Fase 1 · Definir y preparar

> **Objetivo:** tener claro **qué** hacéis y **cómo demostraréis que funciona**, antes de entrenar nada. En esta fase **todavía no se busca el mejor modelo**: se piensa.

**Tiempo orientativo en el curso:** día 1 (planning y taller 75 min · elegir proyecto 15 · datos 60 · ficha 50) · día 2 (EDA y baseline, 200) · día 3 (backlog, plan ético y repositorio 140 · revisión, review y retro 60).

### 1.1 Montar el equipo y el tablero

- **Tablero** (Trello o similar) con tres columnas mínimas: *Por hacer · En curso · Hecho*. Si no existe, es lo primero que se crea.
- **Roles** (se rotan en cada fase; con 3 personas, una asume dos):

| Rol | Cuida de que… |
|---|---|
| **Scrum Master** | se hagan las ceremonias y nadie esté bloqueado |
| **Responsable técnico** | el código y el modelado estén bien |
| **Responsable de datos** | fuentes, licencias y calidad estén documentadas |
| **Responsable de IA responsable** | el plan ético, los sesgos y los riesgos estén al día |

- **Repositorio** de equipo desde el primer día y **cada persona sube con su propia cuenta**.

### 1.2 De una idea vaga a una pregunta con decisión

Un proyecto bien formulado responde a **cuatro cosas**; si falta una, falla algo más adelante:

| Pieza | Pregunta | Si falta… |
|---|---|---|
| **Pregunta de negocio** | ¿Qué **decisión concreta** tomará alguien con el modelo? | Construís algo que nadie usa |
| **Datos** | ¿De dónde salen, con qué licencia, cuántos y cómo se accede? | Si no se pueden usar legalmente, no sirven |
| **Métrica** | ¿Cómo sabremos que funciona? | No sabéis cuándo parar ni si mejoráis |
| **Baseline** | ¿Qué hay que batir? | Un resultado sin comparación no significa nada |

**De idea vaga a pregunta con decisión:**

| ❌ Vaga | ✅ Con decisión |
|---|---|
| «Hacer algo con IA para el turismo» | «El responsable decidirá cada lunes qué habitaciones ofrecer con descuento, según la probabilidad de que se cancelen las reservas de la semana» |
| «Detectar enfermedades en plantas» | «El agricultor fotografía una hoja y decide si llama al técnico, según un diagnóstico orientativo con su nivel de confianza» |

**Cómo se escribe:** una sola frase, con cliente y decisión: *«¿Podemos … para que [cliente] pueda …?»*. Y debajo: **qué pasa hoy sin el modelo** (esa es la comparación del cliente).

**Si hay varias ideas**, puntuad cada una de 1 a 5 en: datos disponibles hoy, interés del equipo, valor para el cliente y tiempo que lleva. Gana la suma más alta; no os eternicéis votando.

**Dos métricas, las dos obligatorias:**

| | Métrica **técnica** | Métrica **de negocio** |
|---|---|---|
| Qué mide | Cómo de bien predice el modelo | Cuánto vale para el cliente |
| Quién la entiende | Vosotros | El cliente |
| Ejemplo | AUC 0,80 · recall 75 % | «Evitamos X habitaciones vacías al mes, unos Y €» |
| Ejemplo | MAE de 3 puntos de ocupación | «Planificamos el personal con un margen de ±3 puntos» |

Y un **umbral de éxito** escrito en términos del cliente («reducir un 30 % el tiempo», «≥ 80 % de acierto»). Sin umbral no sabéis cuándo habéis terminado.

### 1.3 Buscar y validar los datos

**Datos reales, accesibles hoy y con licencia clara.** Nada de «a la espera de datos». Para cada fuente apuntad:

| Campo | Pregunta |
|---|---|
| **Fuente** | ¿Quién los publica y dónde (enlace)? |
| **Licencia** | ¿Qué permite hacer con ellos? **Entrad en la web y leedla; no os fiéis de nadie, tampoco de una IA.** |
| **Tamaño y acceso** | ¿Cuántos son y cómo se descargan? |
| **Variables y periodo** | ¿Qué columnas tienen y de cuándo son? |
| **Datos personales** | ¿Hay? Si sí, RGPD: minimización y base legal. **Lo más sencillo es elegir datos que no los tengan.** |
| **Limitaciones** | ¿Qué **no** puede decir este dato? (¿quién falta?) |

| Licencia | Qué significa |
|---|---|
| **Dominio público / CC0** | Se puede usar casi sin condiciones |
| **CC BY** | Se puede usar **citando la fuente** |
| **CC BY-NC** | Solo uso **no comercial** (cuidado si el cliente es una empresa) |
| **Datos abiertos de administraciones** | Suelen permitir reutilizar citando la fuente; **leed los términos** |
| **Sin licencia indicada** | **No asumáis que se puede usar.** Preguntad o descartad |

> **Regla práctica:** si no podéis escribir *de dónde viene el dato y con qué licencia*, no lo uséis.

**Qué hacer con los datos descargados:**
- Guardadlos **sin tocar**; la limpieza se hace y se explica en el cuaderno.
- Si la licencia permite redistribuirlos y pesan poco, van al repositorio (`data/`). Si no, **un script `descargar_datos.py`** (o un enlace en el README) que los descargue y compruebe que son los mismos: número de filas y una **huella** (SHA-256). Lo que no se sube va a `.gitignore`.
- Nunca datos personales ni claves en el repositorio.

Todo esto se resume en el **plan de datos** (`plan_datos_licencias.md`): inventario de fuentes · diccionario de variables · informe de calidad · **linaje** (de dónde viene cada dato y qué se le ha hecho) · **partición** · privacidad · cita para la memoria.

### 1.4 La ficha del proyecto (una página) y el *go / no-go*

La ficha resume el proyecto en una página, con **nueve apartados**:

1. Equipo y roles
2. Elección y pregunta de negocio
3. Cliente y decisión que se apoyará
4. Datos (fuente, licencia, tamaño, variables, limitaciones)
5. Métrica de éxito (técnica y de negocio), umbral y baseline previsto
6. Modelos previstos (al menos 3, y una red neuronal o un LLM/RAG según el caso)
7. Demostrador previsto
8. Riesgos y mitigación
9. Backlog inicial (10-15 historias) y objetivo de cada sprint

**Se entrega pronto** (el mismo día 1) y el cliente responde **go / no-go**. Lo que mira quien decide: ¿datos accesibles hoy? ¿pregunta y métrica claras? ¿alcance realista? ¿riesgos identificados? **Que pida cambios es normal**: se corrige la ficha ese mismo día y se sigue.

### 1.5 Analizar los datos (EDA) para decidir

El EDA no es «explorar por explorar»: se explora **para decidir**. Tiene que responder a seis preguntas:

| # | Pregunta | Por qué importa |
|---|---|---|
| 1 | **¿Cuántos datos hay y qué forma tienen?** (filas, columnas, tipos, periodo) | Para saber con qué trabajáis |
| 2 | **¿Qué calidad tienen?** Nulos, duplicados, valores imposibles, valores raros | Es el **informe de calidad** del dato |
| 3 | **¿Está equilibrada la variable objetivo?** | Si solo el 3 % son positivos, la exactitud engaña: usad otra métrica |
| 4 | **¿Quién falta?** (sesgo de muestreo: ¿están todos los meses, islas, clases?) | De aquí salen los sesgos del sprint 3 |
| 5 | **¿Qué relaciones se ven?** (con prudencia: correlación no es causalidad) | Primeras pistas, no conclusiones |
| 6 | **¿Hay fuga de datos?** ¿Alguna columna que **no se conocería en el momento de decidir**? | Una fuga inutiliza el proyecto entero |

Además de las seis preguntas:
- **Mínimo:** describir los datos, contar nulos y duplicados y **tres gráficos o tablas** que respondan a la pregunta de negocio.
- **Estándar:** el informe de calidad con cada hallazgo **y la acción tomada**.
- **Extra:** análisis por subgrupos y **un hallazgo que cambia el enfoque** y queda reflejado en la ficha. Es lo más valioso del EDA: si lo que encontráis no cambia nada, probablemente no habéis mirado lo bastante.
- **Cuidado con los números.** Comprobad las **escalas** (¿0–1 o 0–255?) antes de fijar umbrales, y que las cifras que escribís en el texto salen del código y no al revés.
- **Cuidado con los datos duplicados «de otra forma».** Si hay varias fotos o registros del mismo objeto, el EDA tiene que decirlo (cuántos objetos distintos hay), porque condiciona la partición.

### 1.6 El baseline

El **baseline** es el método **más simple razonable**: el listón que hay que batir.

| Problema | Baseline típico |
|---|---|
| Clasificar | Predecir siempre la clase más frecuente |
| Predecir un número | Predecir siempre la media |
| Serie temporal | «Mañana igual que hoy» o «igual que la semana pasada» |
| Asistente con documentos | Búsqueda por palabras clave |

**Orden obligatorio:**
1. **Escribid la métrica y la partición** (en la ficha y en el plan de datos) **antes** de calcular nada.
2. Dividid los datos y reservad el **test**: **no se toca** en esta fase.
3. Calculad el baseline y anotad la cifra. Será la vara de medir de las fases 2 y 3.

**Cómo se parte, según el tipo de dato** (la partición elegida tiene que evitar fugas, y se justifica por escrito):

| Tipo de dato | Partición |
|---|---|
| Filas independientes | Aleatoria y **estratificada** (mantiene la proporción de clases) |
| **Serie temporal** | **Por fechas**: se entrena con el pasado y se evalúa con lo posterior. Nunca al azar |
| **Varias fotos o filas del mismo objeto** (hoja, cliente, parcela) | **Por grupos**: todas las del mismo objeto van al mismo conjunto |
| Texto o documentos con preguntas de evaluación | Preguntas de desarrollo y de test **distintas** (sin repetir títulos ni casos) |

> Un resultado honesto de «apenas mejora» o «con estos datos no basta» **es una conclusión válida**. Lo que no vale es no tener con qué compararse.

### 1.7 El backlog y la planificación

Una **historia de usuario** dice qué valor aporta algo y a quién:

```
Como <quién>, quiero <qué>, para <qué valor>.
```

**Un buen backlog:** entre **10 y 15 historias**, **ordenadas por prioridad** (lo que más valor da, primero), cada una **lo bastante pequeña para terminarse en un sprint**, con criterio de aceptación («está hecha cuando…»), responsable y sprint. Con 40 tareas vagas no se puede trabajar.

**Un objetivo medible por cada sprint**, en una frase («Tener la ficha aprobada, los datos documentados y un baseline»; «Elegir un candidato comparando al menos 3 modelos con validación correcta»; «Tener un demostrador funcionando y una memoria completa»; «Defender con un relato claro»).

**Las cuatro ceremonias**, siempre dentro del horario del sprint:

| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| **Planning** | Primeros 30 min | Objetivo del sprint, historias elegidas, capacidad |
| **Daily** (10 min) | Al empezar cada sesión | ¿Qué hice? ¿Qué haré? ¿Qué me bloquea? |
| **Review** | Última hora | Qué se enseñó, qué dijo el cliente, cambios al backlog |
| **Retro** (15 min) | Tras la review | Una cosa que seguir haciendo, una que cambiar y **una acción concreta** |

La retro **comprueba la acción de la anterior**: la mejora entre retros es lo que se valora.

### 1.8 El plan ético y de riesgos, desde el primer día

Se hace **ahora** el plan inicial, se **revisa** en la fase 2 y se **cierra** en la 3. Tiene tres partes:

| Parte | Qué contiene |
|---|---|
| **A · Checklist** | Seis bloques: **propósito** (¿hace falta IA? ¿quién sale perjudicado si falla?) · **datos y privacidad** · **sesgo y equidad** (¿quién falta? ¿se mide por subgrupos?) · **transparencia** (¿se sabe que es IA y cuánta confianza tiene?) · **supervisión humana y robustez** · **impacto** (¿el modelo más simple que cumple?) |
| **B · Clasificación** | RGPD (¿datos personales?) y **AI Act** (riesgo mínimo, limitado, alto o inaceptable), con justificación |
| **C · Registro de riesgos** | Mínimo 5 riesgos **específicos de vuestro proyecto**, cada uno con probabilidad, impacto, medida, responsable y **evidencia** |

**Un riesgo bien escrito:**

| Riesgo | Prob. | Impacto | Mitigación | Evidencia |
|---|---|---|---|---|
| Los datos son de laboratorio y el modelo falla con casos reales | Alta | Alto | Probar con datos reales propios y medir la caída | Cuaderno de evaluación |
| El asistente inventa un requisito | Media | Alto | Citar la fuente, responder «no consta» y evaluar con 40 preguntas | Informe de evaluación |

> **Prueba del riesgo genérico:** si el riesgo valdría para cualquier otro proyecto («cuidado con los sesgos»), no vale. Y **«hemos tenido en cuenta la ética» no es una evidencia**: la evidencia es algo que se puede abrir en el repositorio.

### 1.9 El repositorio

Un repositorio de equipo **se entiende y se ejecuta sin que nadie lo explique**:

| Pieza | Para qué |
|---|---|
| **`README.md` en la raíz** | Qué es el proyecto y cómo se ejecuta (ver plantilla: 10 apartados) |
| **`requirements.txt` en la raíz** | Versiones de las librerías (`nombre==versión`) |
| **Datos o script de descarga** | Que otra persona consiga los datos |
| **`sprint-NN/` o carpetas por función** | Los cuadernos y documentos de cada fase |
| **Commits de todas las personas** | Evidencia de que todos contribuís |
| **`.gitignore`** | Lo que no se sube: datos grandes, claves, datos personales |

Detalles que ahorran disgustos:
- **Mensajes de commit claros** («`docs: corregir tiempo de partida`», no «Add files via upload»).
- Si movéis o aplanáis carpetas, **en un solo commit** y después **actualizad las rutas** del README y de los cuadernos.
- **No dejéis copias antiguas** de README o requirements en otra carpeta: confunden. Un fichero, un sitio.
- Si el modelo o los datos pesan mucho (más de ~25 MB para subirlos desde el navegador), el README explica **cómo regenerarlos**.
- Las rutas que escribís en los textos tienen que existir. Se comprueba al revisar.

### 1.10 Revisar, enseñar y cerrar el sprint

1. **Revisión con la rúbrica** (10 minutos) **por alguien que no escribió esa parte**: ejecutar lo que dice el README en un Colab o carpeta limpios, leer la ficha como si fuera el cliente, abrir el enlace de cada fuente y leer la licencia, comprobar si los riesgos podrían valer para otro proyecto. Se pone un nivel de 1 a 4 en cada criterio **con una frase de prueba**; sin prueba, el nivel no vale. Se apunta en la sección «Revisión con la rúbrica» del README.
2. **Subir lo que falte** y que cada persona escriba su **autoevaluación y coevaluación**.
3. **Review** (5 minutos por equipo): enseñar el sprint al cliente.
4. **Retro** (15 minutos) y apuntarla en el backlog.

### ✅ Hecho cuando…

- [ ] La pregunta cabe en **una frase** y dice **quién decide qué**.
- [ ] Hay **métrica técnica y de negocio**, umbral y baseline, **escritos antes** de calcularlos.
- [ ] Cada fuente tiene **enlace y licencia leída**; no hay datos personales sin base legal.
- [ ] El EDA responde a las seis preguntas y el informe de calidad dice qué se hizo con cada hallazgo.
- [ ] El baseline **se ejecuta de arriba abajo** y da una métrica; el test está sin tocar.
- [ ] Backlog de 10-15 historias, objetivo de cada sprint y retro escrita.
- [ ] Mínimo 5 riesgos **propios** con evidencia; clasificación RGPD / AI Act justificada.
- [ ] Otra persona ha seguido el README en limpio y ha anotado qué falló.

**Ficheros de la fase 1:** `ficha_proyecto.md` · `plan_datos_licencias.md` · `01_eda.ipynb` · `02_baseline.ipynb` · `backlog_y_sprints.md` · `riesgos_eticos.md` · `README.md` y `requirements.txt` (raíz) · `descargar_datos.py` (si no subís los datos) · una autoevaluación por persona.

---

## 2. Fase 2 · Experimentar

> **Objetivo:** responder **qué modelo recomendáis y por qué**, de forma que **se pueda repetir** y que **no sea suerte**. Lo que se valora no es probar muchos modelos: es **probar con orden, anotar cada prueba y elegir con honestidad**.

**Tiempo orientativo en el curso:** día 1 (preparar y repetir el baseline, 130 min) · día 2 (modelos clásicos y neuronal 140 + fugas y tutoría 60) · día 3 (elegir candidato 70 + test, explicación y entrega 70).

### 2.1 Que el resultado se pueda repetir

- **Una semilla para todo el equipo.** El «azar» del ordenador es una fórmula que parte de un número: con la misma semilla sale lo mismo. Una función `fijar_semillas(semilla)` en las primeras celdas, y **todas las personas la usan**. El número da igual; que sea el mismo.
- **No cambiéis la semilla hasta que salga un resultado bonito** (*cherry-picking*). Si el resultado depende mucho de la semilla, **eso es información**: el modelo es inestable. Decidlo.
- **Anotad las versiones** de las librerías (`requirements.txt` o el registro): con otra versión puede salir otro resultado con el mismo código.
- **Regla de oro:** ¿el cuaderno se ejecuta **de arriba abajo en una máquina limpia** y da lo mismo? Si no, no es reproducible.

### 2.2 Una partición común

**Todos los modelos se comparan con la misma partición**, definida y guardada **antes de probar** (por fechas si hay series; por grupos si hay varias fotos o filas del mismo objeto). Comparar con particiones distintas no es comparar.

### 2.3 El registro de experimentos

**Una fila por prueba, también las que salen mal** (un «esto no funciona» ahorra a otros repetirlo). Columnas de la plantilla:

```
id, fecha, responsable, modelo, hiperparametros, datos_hash, semilla, metrica, valor_cv, desv_cv, tiempo_s, notas
```

Reglas:
- **La primera fila es el baseline** repetido.
- **Cada persona** tiene al menos una fila con su nombre (con una sola persona escribiendo, la nota individual lo refleja).
- **12 filas o más** recomendadas.
- Marcad en `notas` las pruebas hechas con **código generado por IA**.
- Si el cómputo es limitado (GPU lenta, API de pago), usad subconjuntos y **anotad el coste**.
- **Un único cuaderno compartido** (`03_modelos.ipynb`) con una sección por persona: el `registro.csv` sale de «Reiniciar y ejecutar todo». Cada uno con su copia del cuaderno produce registros que no se pueden juntar.

De un buen registro **se lee una historia**: qué se probó, en qué orden y por qué se decidió. Es la que se defiende después.

### 2.4 Qué modelos probar

- **Mínimo:** **tres modelos clásicos** (por ejemplo, regresión, bosque aleatorio y boosting; o los de la familia que corresponda a vuestros datos).
- **Estándar:** **un modelo neuronal** (vale la red de scikit-learn) o, si el proyecto es un asistente, **un LLM con recuperación de documentos (RAG)**.
- **Decididlo antes**, y explicad por qué esos y no otros.
- **Hiperparámetros:** uno o dos ajustes clave por familia, probados **solo con validación** y anotados. No se prueban «doscientas combinaciones y me quedo con la mejor».

### 2.5 Validación cruzada y «media ± desviación»

Una sola medición no basta: depende del trozo de datos que haya tocado. La **validación cruzada** evalúa varias veces con trozos distintos y da **media ± desviación**.

| Situación | Qué concluir |
|---|---|
| Diferencia **mucho mayor** que las desviaciones | Probablemente hay mejora real |
| Diferencia **del tamaño de las desviaciones** o menor | Puede ser ruido: **no declaréis ganador** |
| Dos modelos prácticamente empatados | Elegid el **más simple, rápido o explicable** |

La pregunta que os harán es: *«¿cómo sabéis que la diferencia no es ruido?»*. Con media ± desviación tenéis respuesta.

### 2.6 Fugas de datos

Hay fuga cuando el modelo **ve durante el entrenamiento algo que no sabría en la vida real**. Es el error más caro, porque da resultados **demasiado buenos**.

| Fuga típica | Ejemplo | Cómo se arregla |
|---|---|---|
| **Variable del futuro** | Predecir cancelaciones usando «fecha de devolución del dinero» (solo existe si se canceló) | Preguntar: **«¿conocería este dato en el momento de decidir?»** |
| **Preparar antes de partir** | Escalar, imputar o codificar con todos los datos | **`Pipeline`**: lo prepara dentro de cada trozo |
| **Partición que mezcla el tiempo** | Entrenar con meses futuros para predecir los pasados | Partición temporal |
| **Mismo objeto en train y test** | Tres fotos de la misma hoja repartidas | Partir por objeto, parcela o cliente |

> **Señal de alarma:** un 99 % en un problema difícil. **Sospechad, no celebréis.**

**Lista de cinco preguntas, contestadas por escrito en una celda antes de elegir:**
1. ¿Todas las variables se conocerían en el momento de decidir?
2. ¿Escalado, imputación y codificación están dentro del `Pipeline`?
3. ¿La partición respeta el tiempo (series) o los grupos (mismo objeto)?
4. ¿Se ha ajustado **algo** mirando el test? (Si sí, hay que rehacer la evaluación.)
5. ¿El resultado es demasiado bueno para ser verdad?

### 2.7 Elegir el candidato (no es «el número más alto»)

Se elige con **tres cosas a la vez**:

| Dimensión | Pregunta |
|---|---|
| **Rendimiento** | ¿Cuánto mejora el baseline? ¿Es mejora clara o ruido? |
| **Coste** | ¿Cuánto tarda en entrenar y predecir? ¿Necesita GPU? |
| **Claridad** | ¿Sabemos explicar por qué decide lo que decide? |

Ejemplo de razonamiento: *«la red es 0,01 mejor (1,4 % relativo) pero con desviación 2,5 veces mayor, 15 veces más lenta y menos explicable: puede ser ruido y no compensa. Elegimos el boosting por la mejor relación rendimiento-coste-claridad».* **Elegir un modelo «peor» en el número pero más simple es una decisión sensata**; lo que no vale es elegir **sin haberlo razonado**.

Se justifica en **una página** (`justificacion_candidato.md`): tabla comparativa, coste y beneficio, por qué gana, resultado en test y revisión con la rúbrica. **Nivel extra:** una hipótesis de *por qué* gana ese modelo, contrastada con la explicación.

### 2.8 El test, una sola vez

El test es el examen sorpresa. Si lo usáis para elegir, **ha influido en vuestra decisión**, aunque sea sin querer. Un ejemplo que lo demuestra: si 200 modelos que adivinan al azar se evalúan en el mismo test de 100 ejemplos y os quedáis con el mejor, **de media acierta cerca del 64 %**, y es pura casualidad.

| Se hace en… | Con qué datos |
|---|---|
| Probar y comparar modelos | Validación cruzada del entrenamiento |
| Elegir el candidato | Esa misma validación |
| **Evaluar el elegido** | **El test, UNA vez** |

- Es normal que el test sea algo peor que la validación. Si es **mucho** peor, algo pasa (fuga o sobreajuste a la validación).
- **Si el resultado no gusta, no se vuelve a elegir mirando el test**: se anota, se explica y se sigue. Un resultado honesto y mediocre vale más que uno bonito conseguido con trampa.

### 2.9 Guardar el modelo y una primera explicación

- Guardad el candidato (`modelo_candidato.joblib`, o `.keras` / `.pt`) **con un `metadatos.json`**: versión, fecha, métricas, variables usadas. **El demostrador de la fase 3 cargará exactamente este modelo.**
- **Primera explicación:** en datos tabulares, **importancia de variables por permutación**; en imágenes, **Grad-CAM** (qué zona miró el modelo). Escribid 2-3 frases de lectura y preguntaos **«¿tiene sentido para el negocio?»**: si lo más importante es un código sin significado, huele a fuga.

### ✅ Hecho cuando…

- [ ] Una semilla común, versiones anotadas y cuaderno que corre de arriba abajo.
- [ ] Una partición común, guardada antes de probar.
- [ ] Registro con el baseline en la primera fila, filas de **todas** las personas y notas de uso de IA.
- [ ] Al menos 3 modelos clásicos y 1 neuronal (o RAG) comparados con media ± desviación.
- [ ] Las cinco preguntas de fuga, contestadas por escrito.
- [ ] Candidato elegido **sin mirar el test**, con tabla de rendimiento-coste-claridad.
- [ ] Test evaluado **una vez**; modelo, `metadatos.json` y explicación guardados.
- [ ] Otra persona ha revisado cuaderno, registro y justificación con la rúbrica.

**Ficheros de la fase 2:** `registro.csv` · `03_modelos.ipynb` · `justificacion_candidato.md` · `modelo_candidato.joblib` · `metadatos.json` · `explicacion_modelo.png` · una autoevaluación por persona.

---

## 3. Fase 3 · Cerrar

> **Objetivo:** dejar el proyecto **listo para que otra persona lo reciba como un entregable real**: que clone el repositorio, siga el README, vea funcionar el demostrador, lea la memoria y entienda los riesgos antes de decidir si lo adopta.

**Tiempo orientativo en el curso:** día 1 (evaluar y buscar dónde falla 40 min + abrir memoria y model card 85) · día 2 (mitigar el sesgo 80 + pulir el demostrador 40 + cerrar model card y memoria 80) · día 3 (verificar en limpio 80 + plan B, lista de congelación y coevaluación 65 + revisión y congelación 55). Si hay días sin clase en medio, son buenos para avanzar la memoria.

### 3.1 Evaluación final y análisis de errores

- Evaluad el candidato en el test **una vez** (ya hecho en la fase 2: aquí se profundiza) con las métricas **y su incertidumbre**.
- **Gráficos que cuentan algo:** matriz de confusión, curvas e importancia de variables, cada uno con un **título-conclusión** («En reservas por móvil, el modelo acierta menos») y no uno descriptivo («Resultados por canal»).
- **Análisis de errores**, en cuatro pasos: (1) sacar la lista de los casos donde más falla, (2) mirar ejemplos reales uno a uno, (3) buscar qué tienen en común, (4) anotar lo aprendido. **De aquí salen las limitaciones honestas** de la memoria; es la parte más reveladora del proyecto.

### 3.2 Sesgos por subgrupos y mitigación medida

Un **sesgo** es que el modelo funcione **peor para un grupo** que para otros. No hace falta que nadie lo haya querido: sale de los datos. Un **subgrupo** es una parte con sentido (canal, isla, tipo de foto, tipo de pregunta…).

**La métrica global puede esconder el sesgo:**

| Subgrupo | Casos | Positivos | Detectados | **Recall** |
|---|---|---|---|---|
| Web | 800 | 160 | 128 | **80,0 %** |
| Móvil | 200 | 50 | 29 | **58,0 %** |
| **Total** | 1.000 | 210 | 157 | **74,8 %** |

El 74,8 % parece aceptable, pero **esconde que en móvil se detecta el 58 %**. Y con pocos casos, **hay que decir cuánta incertidumbre hay** (con 50 positivos, el 58 % tiene un margen aproximado de ± 14 puntos).

**Mitigación = una medida para reducir el sesgo, aplicada y medida.** Opciones:

| Medida | En qué consiste |
|---|---|
| **Reponderar** | Dar más peso al grupo infrarrepresentado al entrenar |
| **Ajustar el umbral por grupo** | Probabilidad mínima distinta para cada grupo |
| **Añadir datos** | Conseguir más ejemplos del grupo que falta |
| **Limitar el uso** | Avisar: «no usar el modelo para el grupo X» |

**Reglas:**
- El umbral o los pesos **se eligen con validación cruzada sobre el entrenamiento**; el test solo mide **el antes y el después**.
- **Medid antes y después, por subgrupo:** qué mejora, qué empeora y **qué cuesta** (por ejemplo, más falsas alarmas). **No existe una mitigación gratis.**
- Un resultado bueno suena así: *«Recall de móvil: 58 % → 68 %, sin perjudicar al resto (−1 punto); coste: más falsas alarmas».*
- **Si no se puede arreglar**, se documenta como limitación, se avisa en el demostrador y se limita el uso. **Esconderlo no es una opción.**

### 3.3 Cerrar el registro de riesgos

El registro de la fase 1 se cierra: cada **riesgo alto** con **estado** (abierto, mitigado o aceptado) y **evidencia**, **clasificación RGPD / AI Act justificada**, **supervisión humana** (¿quién revisa las decisiones importantes?) y **transparencia** (¿se sabe que es IA y cuánta confianza tiene?). «Hemos cuidado la privacidad» no vale; «no hay datos personales, ver `plan_datos_licencias.md`» sí.

### 3.4 El demostrador

Un **demostrador** es una app o cuaderno interactivo donde alguien **prueba el modelo**. **No reentrena**: carga el modelo guardado y su `metadatos.json` (qué campos pedir, qué rangos son válidos).

**Estructura (la lógica separada de la interfaz):**

```
demostrador/
├── logica.py            # validar + predecir (sin nada de interfaz)
├── app.py               # interfaz (Streamlit, Gradio…): capa fina
├── api.py               # opcional
├── tests/test_logica.py # pruebas de sentido común
├── requirements.txt     # versiones fijas
└── README_demostrador.md
```

Se separa porque así la lógica **se puede probar sin abrir ninguna ventana**, se reutiliza en el cuaderno, la app y la API, y cambiar la interfaz no toca la lógica (la cocina y la sala de un restaurante son cosas distintas).

**Tres rasgos de una buena lógica:**
1. **Errores en español y accionables:** «“noches” debe estar entre 1 y 30 (has escrito -3)», no «ValueError».
2. **Avisa de la incertidumbre:** «Estimación orientativa. El modelo tiene un AUC de 0,75 en datos de prueba…», más sus límites.
3. **Devuelve datos, no imprime:** la interfaz es quien los muestra.

**Probadlo a propósito con entradas malas:** 3 normales, **1 imposible** (edad 250) y **1 vacía**. Ninguna debe romperlo.

**Pruebas de sentido común (`pytest -q`):** un modelo puede fallar sin dar ningún error, devolviendo probabilidades absurdas. Ejemplo: *«una reserva flexible y sin depósito debe puntuar más riesgo que una no reembolsable con depósito total»*. Al menos **tres pruebas propias**.

**Debe lanzarse con un solo comando**, escrito en el README, y funcionar desde cero en otro equipo. Sin datos personales ni claves.

**Plan B en vídeo:** 1-2 minutos (unos 90 segundos) del demostrador funcionando, por si falla internet o la app el día de la defensa. Es un seguro barato.

### 3.5 La model card

La **etiqueta nutricional del modelo**: una ficha de **máximo 2 páginas** (`model_card.md`) que **debe coincidir con la memoria y con el aviso del demostrador**.

| Parte | Qué contiene |
|---|---|
| 1. Detalles | Nombre, versión, tipo, librería con versión, semilla, licencia |
| 2. Uso previsto | Para qué y para quién, **qué decisión sigue siendo humana**, **usos NO permitidos** |
| 3. Datos | Fuente, licencia, tamaño, partición, sesgos de muestreo |
| 4. Factores relevantes | Grupos o condiciones que cambian el rendimiento |
| 5. Métricas | Baseline frente al modelo, con incertidumbre |
| 6. Subgrupos | Rendimiento por grupo |
| 7. Ética y riesgos | AI Act / RGPD, mitigaciones, supervisión humana |
| 8. Limitaciones | **Cuándo no fiarse** y qué haría falta antes de un despliegue real |
| 9. Contacto y mantenimiento | Responsable y cada cuánto se reevalúa |

Es la parte donde más cuenta la honestidad: **un modelo con límites claros es más fiable que uno que dice valer para todo.**

### 3.6 La memoria técnica (10-15 páginas)

Se escribe para **el cliente y un compañero técnico**: **autocontenida** (se entiende sin haber seguido el proyecto) y **propia** (no copiada). Si usáis IA para redactar, **revisadla entera y declaradlo**, y **comprobad que no ha cambiado ninguna cifra**.

| Sección | Páginas |
|---|---|
| 0. Resumen ejecutivo (**se escribe al final**: una recomendación y un límite clave) | ½-1 |
| 1. Problema y valor de negocio | 1 |
| 2. Datos y análisis exploratorio | 2 |
| 3. Metodología | 1 |
| 4. Modelado y experimentos | 2 |
| 5. Evaluación y resultados | 2 |
| 6. IA responsable | 2 |
| 7. Demostrador y reproducibilidad | 1 |
| 8. Gestión del proyecto | ½-1 |
| 9. Conclusiones y recomendaciones (**qué recomendáis y qué NO debe hacerse con el modelo**) | 1 |
| Referencias, licencias y anexos (no cuentan) | — |

**Cómo escribirla sin sufrir:**
1. **Empezad por el esqueleto**, que ya trae secciones y un mapa de requisitos.
2. **Cada sección sale de algo que ya existe** (la ficha, el registro, la evaluación): se trata de **contar, no de inventar**.
3. **Borrador un día antes de congelar, revisión el último día.** El error clásico es dejarla para el final.
4. **Cifras coherentes** entre memoria, README, model card y registro. Si una cifra está en dos sitios, coincide.
5. **Figuras con pie** y numeradas; fuentes y licencias citadas.

### 3.7 El repositorio reproducible y la prueba en limpio

**La prueba definitiva:** *¿puede otra persona, en otro ordenador, seguir el README y ver todo funcionando?* Si la respuesta es «solo en mi portátil», no es reproducible; casi siempre es por dependencias sin documentar.

**El README final** lleva: problema · resultados en una tabla · estructura de carpetas · **cómo reproducir** (pasos exactos y tiempo total) · **cómo lanzar el demostrador** · datos y licencias · IA responsable · equipo y contribuciones · evidencias de metodología · créditos y licencia del código · «Revisión con la rúbrica».

**Prueba en limpio (obligatoria):** una persona **que no escribió el README** descarga el repositorio como ZIP (*Code → Download ZIP*), abre el cuaderno principal en un Colab nuevo o una carpeta limpia, sigue **solo el README** y lo anota. **Lo que falle, se corrige.** Si lo prueba quien lo escribió, no vale: ya sabe los trucos que no están anotados.

### 3.8 Congelación y coevaluación

- **Congelación.** A la hora fijada se evalúa lo que haya en la rama principal. Para dejarlo claro, **crear una etiqueta (*tag*) `v1.0-entrega` antes de la hora**. Después no se toca código ni memoria (solo la presentación y el vídeo). Un fallo crítico del demostrador solo se corrige con permiso del cliente y quedando documentado.
- **Lista de congelación**, con seis bloques, pasada **por una persona que no escribió el README**:

| Bloque | Qué se comprueba |
|---|---|
| **A · Repositorio** | Todo subido, commits de todas las personas, sin claves ni datos personales, README completo, `requirements.txt` con versiones fijas y versión de Python, datos o script de descarga, carpetas ordenadas |
| **B · Reproducibilidad** | ZIP + Colab limpio sin errores, cuadernos de arriba abajo con semilla fija, resultados de la memoria, pruebas que pasan, tiempo de reproducción indicado |
| **C · Demostrador** | Un comando, 3 entradas normales + 1 errónea + 1 vacía, incertidumbre y aviso de límites, indica que es IA y cita fuentes si es un asistente, vídeo plan B |
| **D · Evaluación e IA responsable** | Test una vez, gráficos con título-conclusión, subgrupos y mitigación evaluada, riesgos cerrados, model card completa |
| **E · Memoria** | PDF de 10-15 páginas, todas las secciones, cifras coherentes, fuentes citadas, redacción propia, conclusiones accionables |
| **F · Equipo y metodología** | Tablero exportado, retro con acción concreta, coevaluación entregada |

- **Coevaluación individual:** cada persona valora la aportación de cada integrante del equipo. Es **confidencial** (va al cliente o responsable, **no al repositorio**) y se entrega **aunque sea incómoda**: es una herramienta de justicia dentro del equipo, no una denuncia.

### ✅ Hecho cuando…

- [ ] Test evaluado una vez, con gráficos con título-conclusión y análisis de errores.
- [ ] Rendimiento **por subgrupos** y una mitigación medida antes y después (o limitación documentada).
- [ ] Registro de riesgos cerrado y clasificación RGPD / AI Act justificada.
- [ ] Demostrador con un comando, tolerante a entradas erróneas, con aviso de incertidumbre, `pytest` en verde y vídeo plan B.
- [ ] Model card (9 partes) y memoria (10-15 páginas) con **las mismas cifras** que el README y el registro.
- [ ] **Prueba en limpio** hecha por otra persona y corregida.
- [ ] Etiqueta `v1.0-entrega` creada **antes de la hora**; lista de congelación A-F pasada.
- [ ] Coevaluaciones entregadas.

**Ficheros de la fase 3:** `README.md` final · `notebooks/04_evaluacion.ipynb` · `demostrador/` · `docs/riesgos_eticos.md` · `docs/model_card.md` · `docs/memoria_tecnica.pdf` · `docs/demo.mp4` (o enlace) · una autoevaluación por persona · coevaluación individual (fuera del repositorio).

---

## 4. Fase 4 · Contar

> **Objetivo:** que alguien **que no es técnico** y decide si usa el modelo entienda **qué problema resolvéis, qué habéis encontrado, qué recomendáis y de qué no debe fiarse**. Ya no se construye nada nuevo: **solo se cuenta lo que está en la memoria congelada**. Un buen trabajo mal contado no se entiende ni se usa.

**Tiempo orientativo en el curso:** día 1 (teoría 20 min · construir el relato 85 · cuatro rondas de ensayo 145 · subir el PDF 15) · día 2 (defensa de todos los equipos, 2 horas).

### 4.1 La audiencia

Antes de escribir nada, responded: ¿quién escucha? **Alguien que decide si se usa o no.** ¿Qué le importa? **Dinero, tiempo, riesgos y qué hacer mañana.** ¿Qué sabe? Su negocio muy bien; la IA, poco. ¿Qué le asusta? Equivocarse, que le vendan humo, los riesgos legales.

**La jerga se traduce.** Cada término técnico lleva una frase:

| Hablas «para ti» | Hablas «para ellos» |
|---|---|
| «Exhaustividad de 0,70 con validación cruzada» | «De cada 10 reservas que se cancelan, detectamos 7» |
| «Hemos mitigado el sesgo con reponderación» | «Hemos corregido el modelo para que trate mejor al canal móvil» |
| «Usamos un transformer con RAG» | «El asistente busca primero en los documentos y responde citando la fuente» |

*Test:* si vuestra abuela o un vecino no entienden la frase, el tribunal tampoco la entenderá **a la primera**, y no hay segunda.

### 4.2 El mensaje único

Una sola frase que el cliente pueda repetir mañana:

> **Recomendamos [acción], porque [evidencia principal], lo que supone [beneficio cuantificado], con la precaución de [límite clave].**

Ejemplo: *«Podemos prever la ocupación con 3 meses de antelación con un error del 7 %, suficiente para planificar plantilla, pero no para fijar precios.»*

- **Único:** si solo recuerdan una frase, es esa. Con cinco mensajes no se recuerda ninguno. Todo lo demás **o lo apoya o sobra**.
- **Un resultado honesto cuenta mejor** que un número bonito sin contexto. «93 % de acierto» convence poco (¿frente a qué?); «acierta 8 de cada 10, y 6 de cada 10 en móvil: recomendamos usarlo con revisión humana en ese canal» convence mucho. **Los límites dan credibilidad.**

### 4.3 La pirámide y el arco

**Pirámide (cómo ordenar la información):** primero la conclusión, luego tres argumentos, al final las evidencias. En el colegio se enseña al revés (introducción, nudo, desenlace); en comunicación profesional, **primero la conclusión**, porque la atención es máxima al principio.

```
        ▲  CONCLUSIÓN       «Recomendamos usarlo para X, con la precaución Y»
       ▲▲▲ ARGUMENTOS       3 razones
     ▲▲▲▲▲▲ EVIDENCIAS      datos, gráficos, demo
```

**Arco narrativo (cómo se desarrolla el relato):** siete momentos.

| Momento | Pregunta |
|---|---|
| 1. Situación | ¿Cuál es el mundo actual del cliente? |
| 2. Complicación | ¿Qué problema o coste aparece? |
| 3. Pregunta | ¿Qué necesitamos saber para decidir? |
| 4. Resolución | ¿Qué hicimos y qué encontramos? |
| 5. Demostración | ¿Cómo se usa? |
| 6. Límites y riesgos | ¿De qué **no** fiarse? |
| 7. Llamada a la acción | ¿Qué proponemos que haga el cliente el lunes? |

Se empieza con el **mensaje único** (pirámide) y luego se cuenta el **arco** que lo justifica.

### 4.4 El guion y las diapositivas

**Guion base de 10 minutos, máximo 12 diapositivas** (unos 50 segundos por diapositiva):

| Min | Bloque | Diapositivas | Qué hay que hacer |
|---|---|---|---|
| 0:00-0:45 | Apertura | 1 | Gancho + mensaje único; presentar al equipo |
| 0:45-2:00 | Contexto y problema | 2-3 | Cliente, situación, decisión a tomar |
| 2:00-3:00 | Qué hicimos | 4-5 | Datos (fuente y licencia), enfoque en 3 pasos, baseline y métrica |
| 3:00-5:00 | Qué aprendimos | 6-7 | **Una cifra y un gráfico** frente al baseline |
| 5:00-7:30 | Demostración | 8 | Entrada normal → resultado con incertidumbre → entrada errónea |
| 7:30-8:30 | Límites y riesgos | 9-10 | Dónde falla y para quién; 3 riesgos y medidas |
| 8:30-10:00 | Qué proponemos | 11-12 | **3 acciones**; qué **no** hacer; cierre con el mensaje único |

**Ajustar al tiempo de vuestro turno:** reparto recomendado **60 % relato, 20 % demo, 20 % preguntas**. Si tenéis menos tiempo, **quitad diapositivas, no aceleréis** (hablar deprisa es peor que decir menos); si tenéis más, no lo rellenéis: acabad antes. A ritmo tranquilo son unas **130 palabras por minuto**: un pitch de 3 minutos son unas 400 palabras, no 1.000.

**Diapositivas que ayudan:**
- **Un título-conclusión** por diapositiva («El modelo supera al método simple en 9 de 12 meses»), no uno descriptivo («Resultados»).
- **Una sola idea** y unas 25 palabras como máximo. Si lo leéis, no hace falta que lo lean; si lo leen, no os escuchan.
- **Una cifra grande** se recuerda más que una tabla de 40 números; **un gráfico claro**, con colores con sentido.
- **Las diapositivas son apoyo, no guion.**
- **Solo lo que está en la memoria congelada.** Revisad **una por una** que cada cifra coincide con la memoria antes de exportar el PDF.
- Para que se recuerde: **una cifra, una imagen, una frase y una historia concreta** (un caso real que el modelo detectó recuerda más que cinco métricas).

### 4.5 La demostración

Guion de **2,5 minutos**:

1. Abrir la app **ya lanzada**: «Esto es lo que usaría [usuario]».
2. **Entrada típica**: «con este caso, el sistema estima… con esta incertidumbre».
3. **Entrada errónea o fuera de lo normal**: «y si alguien se equivoca, el sistema lo detecta y avisa». (Se enseña a propósito: demuestra que es robusto y que habéis pensado en los límites.)
4. **Aviso de límites**: «por eso la salida es orientativa; una persona decide».

**Antes de subir:** probad la demo el día del ensayo **y** el día de la defensa; pantalla en modo presentación con fuente grande; **no depender de internet**; datos de ejemplo preparados; **notificaciones apagadas**.

**Plan B:** si la demo falla, **calma y vídeo de 90 segundos** abierto en otra pestaña. **No pidáis perdón ni os pongáis a arreglarlo en directo.** Un fallo bien gestionado no resta.

### 4.6 Las preguntas

Se pueden dirigir **a cualquiera**; por eso **todas las personas conocen todo el proyecto** y cada una responde al menos una pregunta. Preparad las **diez preguntas más probables**, con respuesta, dato y quién contesta:

| Pregunta probable | Dato en el que apoyarse |
|---|---|
| ¿Por qué ese modelo y no otro? | Tabla comparativa de la fase 2 |
| ¿Cómo sabéis que no hay fuga de datos? | Lista de comprobación y partición |
| ¿Cuánto mejora frente a lo que se hace hoy y cuánto vale? | Baseline y métrica de negocio |
| ¿En qué casos no debemos fiarnos? | Análisis de errores y model card |
| ¿Qué sesgos encontrasteis y qué hicisteis? | Tabla por subgrupos y mitigación medida |
| ¿Qué datos personales usáis y qué riesgo AI Act tiene? | Registro de riesgos |
| ¿Qué pasaría con un suceso atípico o un dato nuevo? | Limitaciones |
| ¿Cómo lo mantendríais y monitorizaríais? | Model card, sección 9 |
| ¿Qué haríais con más tiempo o más datos? | Conclusiones |
| ¿Qué ha aportado cada persona? | Roles y commits |

**Método RESPONDE (unos 20 segundos):** **R**epite la pregunta · **E**mpieza con la respuesta directa (sí / no / depende) · **S**ustenta con un dato · **P**on el límite · **O**frece el puente («el detalle está en la sección 5 de la memoria»).

**Si no lo sabéis, N-D-E:** **N**o inventéis · **D**ecidlo · **E**xplicad cómo lo averiguaríais («no lo hemos medido; lo haríamos así…»). **Inventar una respuesta es el error más caro** y el tribunal lo detecta. Pedir un segundo para pensar es mejor que empezar sin saber adónde vais.

### 4.7 Los ensayos

| Ronda | Cómo | Qué se comprueba |
|---|---|---|
| **1 · Cronometrada** (20 min) | Solo el equipo, con demo | Tiempo, transiciones, quién habla cuándo |
| **2 · Con preguntas** (35 min) | Otro equipo hace de tribunal | Respuestas con datos, método RESPONDE |
| **Extra y cambios** (50 min) | Las tres preguntas más difíciles; ajustar diapositivas y guion | Lista de 3 cambios y responsable |
| **3 · Ensayo general** (40 min) | Exactamente como el día de la defensa | Tiempo, demo, plan B, reparto |

- **Después de cada ronda, escribid solo dos cosas que mejorar y arreglad solo eso.** Intentar cambiarlo todo empeora el siguiente ensayo.
- **La pregunta clave:** «¿cuál es el mensaje que te llevas?». Si quien escucha no repite vuestro mensaje único, **no se ha entendido**.
- **Ficha de feedback** (la rellena quien escucha): lo que mejor funcionó · el mensaje que entendí con mis palabras · un momento que no entendí o que sobra · una pregunta que haría.

### 4.8 El día de la defensa

1. Llegad **15 minutos antes**: proyector, demo y plan B abierto.
2. Hablad **para el público no técnico**.
3. **Hablan todas las personas**, con el reparto escrito y ensayado.
4. **Cuidad el tiempo**: se corta cuando se agota (una persona lleva el cronómetro y avisa).
5. Si falla la demo: **calma y plan B**.
6. Al terminar, escuchad el feedback y haced una **retro breve del proyecto**: es la más útil de todas.

### ✅ Hecho cuando…

- [ ] **Mensaje único** escrito y presente en la diapositiva 1 y en el cierre.
- [ ] Presentación de **máximo 12 diapositivas**, con título-conclusión y **cifras idénticas** a la memoria, exportada a PDF.
- [ ] Se cuentan las cuatro cosas: **problema, hallazgo, recomendación y de qué no fiarse**.
- [ ] **Tres acciones** priorizadas para «el lunes» y tres riesgos con medida.
- [ ] Tabla de **traducción de jerga** (≥ 4 términos) y las **10 preguntas** preparadas con quién responde.
- [ ] Demo ensayada y **vídeo plan B** listo; cada persona habla y responde al menos una pregunta.
- [ ] Ensayo general cronometrado dentro del turno, con 30 segundos de margen.

**Ficheros de la fase 4:** `presentacion_defensa.pdf` · `plantilla_storytelling.md` rellenada · `guion_defensa.md` (opcional) · vídeo plan B (lo lleváis en el ordenador, no se sube) · una autoevaluación por persona.

---

## 5. Lo que atraviesa las cuatro fases

### 5.1 Usar la IA sin que os use ella

La IA ayuda mucho, pero **la responsabilidad es vuestra**: escribe con seguridad cosas falsas, inventa fuentes y licencias, cambia una cifra sin avisar y da código que parece funcionar y no se entiende.

- **Nunca inventéis una fuente o una licencia.** Si la IA os da un enlace, **entrad y comprobadlo**.
- **Todo lo que dé, lo ejecutáis y lo entendéis.** Si os preguntan por una línea, sabéis explicarla.
- **El proyecto es vuestro:** idea, pregunta, métrica, memoria y discurso salen del equipo. La IA no los escribe por vosotros.
- **Las cifras mandan:** después de que la IA toque un texto, comprobad que **no ha cambiado ninguna**.
- **Declaradlo:** qué pedisteis, qué comprobasteis a mano y qué cambiasteis (README apartado de IA; memoria; registro de experimentos para el código generado).
- **Nada de datos personales ni claves** en una IA ni en el repositorio.

| Para qué sirve bien | Para qué no |
|---|---|
| Entender un error o un modelo con un ejemplo | Decidir la métrica o el alcance por vosotros |
| Proponer fuentes de datos **que luego verificáis** | Dar licencias de memoria |
| Revisar si hay fugas en vuestro pipeline (**y contrastarlo**) | Garantizar que no hay fugas |
| Ordenar ideas, simplificar frases, ensayar preguntas | Inventar cifras o resultados |

### 5.2 Trabajar en equipo de verdad

- **Todos hacen commits con su cuenta.** Una sola persona subiendo todo es mala señal y se nota en la nota individual y en las preguntas.
- **Cada persona toca todas las partes**, aunque haya roles. Rotad los roles en cada fase.
- **Quien revisa no es quien escribió.** Funciona porque detecta lo que el autor ya no ve.
- **Si no os ponéis de acuerdo:** puntuad cada opción de 1 a 5 con criterios y decidid. Decidir mal y rápido cuesta menos que no decidir.

### 5.3 Revisar con la rúbrica (en cada fase)

Cuatro criterios, cada uno de 1 a 4:

| Criterio | Pregunta |
|---|---|
| **Corrección técnica** | ¿Está bien hecho? |
| **Reproducibilidad** | ¿Lo puede repetir otra persona? |
| **Análisis y comunicación al cliente** | ¿Lo entiende quien no programa? |
| **IA responsable** | ¿Se sabe qué hizo la IA y qué riesgos hay? |

Se pone el nivel **cuyo texto se cumple entero**; si se cumple a medias, el de abajo. Cada nivel lleva **una frase de prueba** («2 · el README no dice cómo descargar los datos»). Sin prueba escrita, el nivel no vale. Orientación: lo mínimo sale en un 2, lo estándar en un 3, los extras en un 4.

---

## 6. Los errores que más se repiten

| Error | Cómo evitarlo |
|---|---|
| **Problema demasiado grande** | ¿Cabe en ~37 h? Recortad en la fase 1 |
| **Datos sin mirar la licencia** | La licencia es lo primero que se comprueba |
| **Definir la métrica después de ver resultados** | Escribirla en la ficha y no cambiarla |
| **Baseline demasiado complicado** | Lo más simple posible: es un listón |
| **Una escala o unidad mal puesta** (0–1 frente a 0–255) | Mirar mínimo y máximo antes de fijar umbrales |
| **Varias fotos o filas del mismo objeto repartidas** | Partir **por objeto**, no por fila |
| **Series mezcladas al partir** | Partir **por fechas** |
| **Elegir el modelo mirando el test** | Elegir con validación; test una vez |
| **Cambiar la semilla hasta que salga bien** | Una semilla para todo el equipo |
| **Registro con tres filas de una persona** | Una fila por prueba, de todas las personas |
| **Un registro por persona** | Un cuaderno compartido |
| **Mejor número = mejor modelo** | Rendimiento + coste + claridad |
| **Resultado «increíble» (99 %)** | Sospechad de una fuga |
| **Riesgos éticos genéricos** | Cinco riesgos de **vuestros** datos con evidencia |
| **Mitigar el sesgo sin medirlo** | Antes y después, por subgrupo, con su coste |
| **Demostrador que solo funciona si todo va bien** | Probarlo con entrada imposible y vacía |
| **README que solo funciona en tu ordenador** | Prueba en limpio por otra persona |
| **Cifras distintas en memoria, README y presentación** | Una cifra en dos sitios tiene que coincidir; revisar una a una |
| **Memoria en el último día** | Borrador antes, revisión el último día |
| **Presentación técnica para un público que no lo es** | Traducir la jerga; un mensaje único |
| **Hablar deprisa para que quepa** | Quitar diapositivas, no acelerar |
| **Inventar una respuesta en la defensa** | N-D-E: no inventar, decirlo y explicar cómo se averiguaría |
| **Cambios tras la congelación** | Etiqueta antes de la hora y no tocar |
| **Copias antiguas de ficheros en otras carpetas** | Un fichero, un sitio |

---

## 7. Anexos

### A · Una semana tipo, para planificar vuestro propio proyecto

Si no tenéis cuatro sprints, **conservad el orden y el peso relativo** de las fases (la 1 pesa un cuarto; la 2, otro cuarto; la 3, otro cuarto; la 4, lo que queda):

| Bloque | Qué se hace | Cuándo está terminado |
|---|---|---|
| **1** | Pregunta, datos y licencias, ficha, EDA, baseline, backlog, riesgos y repositorio | Ficha con *go*, baseline ejecutado, README que funciona en limpio |
| **2** | Partición, registro, modelos, fugas, candidato, test una vez, modelo guardado | Candidato justificado y test medido |
| **3** | Sesgos y mitigación, demostrador, model card, memoria, prueba en limpio y congelación | Etiqueta creada y lista de congelación pasada |
| **4** | Mensaje único, relato, diapositivas, demo y plan B, ensayos y defensa | Ensayo general dentro del tiempo |

### B · Cómo cambia según el tipo de proyecto

| Tipo | Partición | Baseline típico | Métrica de partida | Explicación | Cuidado con… |
|---|---|---|---|---|---|
| **Tabular / clasificación** | Estratificada (o por grupos) | Clase mayoritaria | F1 macro, recall, AUC | Importancia por permutación | Fugas por variables del futuro; clases desequilibradas |
| **Serie temporal** | **Por fechas** | «Igual que la semana pasada» | MAE, MAPE | Importancia + error por franja | Eventos atípicos que rompen la serie |
| **Imágenes** | **Por objeto o parcela** | Clase mayoritaria o CNN pequeña | F1 macro; caída entre datos de laboratorio y reales | **Grad-CAM** | Fondos uniformes de laboratorio; sobreconfianza |
| **Texto / asistente con documentos (RAG)** | Preguntas de desarrollo y test distintas | Búsqueda por palabras clave | Aciertos, respuestas sin fuente y **alucinaciones** sobre ≥ 40 preguntas | Citar la fuente de cada respuesta | Que invente; privacidad; que parezca que decide sobre personas |

### C · Dónde están las plantillas y la teoría detallada

| Qué | Dónde |
|---|---|
| Reglas del proyecto, requisitos R1-R11 y rúbrica de 100 puntos | [`proyecto-final/briefs_y_rubrica.md`](../proyecto-final/briefs_y_rubrica.md) |
| Apuntes de la fase 1 (cómo formular un proyecto) | [`sprints/S14/…/apuntes_formular_un_proyecto_de_ia.md`](../sprints/S14/1_Teoria/apuntes/apuntes_formular_un_proyecto_de_ia.md) |
| Ficha del proyecto | [`plantilla_ficha_proyecto.md`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_ficha_proyecto.md) |
| Plan de datos y licencias | [`plantilla_plan_datos_licencias.md`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_plan_datos_licencias.md) |
| Script de descarga con comprobación de filas y huella | [`plantilla_descargar_datos.py`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_descargar_datos.py) |
| Backlog, sprints, ceremonias y retros | [`plantilla_backlog_y_sprints.md`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_backlog_y_sprints.md) |
| Plan ético y registro de riesgos | [`plantilla_registro_riesgos_eticos.md`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_registro_riesgos_eticos.md) |
| README del repositorio | [`plantilla_README_repositorio.md`](../sprints/S14/3_Reto/1_Trabajar/plantillas/plantilla_README_repositorio.md) |
| Apuntes de la fase 2 (experimentar con método) | [`apuntes_experimentos_y_reproducibilidad.md`](../sprints/S15/1_Teoria/apuntes/apuntes_experimentos_y_reproducibilidad.md) |
| Registro de experimentos | [`registro_experimentos_plantilla.csv`](../sprints/S15/3_Reto/1_Trabajar/plantillas/registro_experimentos_plantilla.csv) |
| Cuaderno de práctica: semillas, registro, validación y test | [`S15_01_seguimiento_experimentos.ipynb`](../sprints/S15/2_Practica/para_casa/S15_01_seguimiento_experimentos.ipynb) |
| Apuntes de la fase 3 (sesgos, demostrador, model card, memoria) | [`apuntes_demostrador_sesgos_y_memoria.md`](../sprints/S16/1_Teoria/apuntes/apuntes_demostrador_sesgos_y_memoria.md) |
| Demostrador de ejemplo (lógica, app, API, pruebas) | [`demostrador/`](../sprints/S16/3_Reto/1_Trabajar/plantillas/demostrador/) |
| Model card | [`plantilla_model_card.md`](../sprints/S16/3_Reto/1_Trabajar/plantillas/plantilla_model_card.md) |
| Esqueleto de la memoria técnica | [`plantilla_esqueleto_memoria_tecnica.md`](../sprints/S16/3_Reto/1_Trabajar/plantillas/plantilla_esqueleto_memoria_tecnica.md) |
| Lista de congelación | [`checklist_congelacion.md`](../sprints/S16/3_Reto/1_Trabajar/plantillas/checklist_congelacion.md) |
| Coevaluación individual | [`plantilla_coevaluacion.md`](../sprints/S16/3_Reto/1_Trabajar/plantillas/plantilla_coevaluacion.md) |
| Apuntes de la fase 4 (storytelling y defensa) | [`apuntes_storytelling_y_defensa.md`](../sprints/S17/1_Teoria/apuntes/apuntes_storytelling_y_defensa.md) |
| Plantilla de storytelling y guion de defensa | [`plantilla_storytelling.md`](../sprints/S17/3_Reto/1_Trabajar/plantillas/plantilla_storytelling.md) · [`guion_defensa.md`](../sprints/S17/1_Teoria/actividades/guion_defensa.md) |
| Entregas de referencia (cómo queda cada fase terminada) | [S14](../sprints/S14/4_Referencia/entrega_de_referencia/README.md) · [S15](../sprints/S15/4_Referencia/entrega_de_referencia/README.md) · [S16](../sprints/S16/4_Referencia/entrega_de_referencia/README.md) · [S17](../sprints/S17/4_Referencia/entrega_de_referencia/README.md) |
| Fechas de entrega, documentos y carpetas de cada sprint, de un vistazo | [`Entregas_S14_S17.md`](Entregas_S14_S17.md) |
| Cómo se trabaja un reto y cómo entregar en GitHub | [`4. Como_se_trabaja_un_reto.md`](4.%20Como_se_trabaja_un_reto.md) · [`5. Como_entregar_en_GitHub.md`](5.%20Como_entregar_en_GitHub.md) |

### D · Glosario mínimo

| Palabra | Qué significa |
|---|---|
| **Baseline** | El método más simple razonable; el listón que hay que batir |
| **EDA** | Análisis exploratorio de los datos, para decidir |
| **Linaje** | De dónde viene cada dato y qué se le ha hecho |
| **Partición** | Cómo se reparten los datos en entrenamiento, validación y test |
| **Test** | Los datos reservados para el examen final; se miran una sola vez |
| **Fuga de datos** | Que el modelo vea al entrenar algo que no sabría en la vida real |
| **Semilla** | Número que fija el «azar» del ordenador para que se repita |
| **Validación cruzada** | Evaluar varias veces con trozos distintos y dar media ± desviación |
| **Subgrupo / sesgo** | Parte de los datos con sentido / que el modelo funcione peor para un grupo |
| **Mitigación** | Medida para reducir un sesgo, aplicada y medida |
| **Demostrador** | App o cuaderno donde se prueba el modelo ya entrenado |
| **Model card** | Ficha de 2 páginas: para qué sirve, con qué datos, cuánto vale y cuándo no usarlo |
| **Congelación** | Momento a partir del cual no se cambia nada |
| **Plan B** | Vídeo de la demo por si falla en directo |
| **Mensaje único** | La frase que el cliente puede repetir mañana |
| **RAG** | Un asistente que busca primero en documentos y responde citando la fuente |
| **AI Act / RGPD** | Normas europeas sobre sistemas de IA y sobre datos personales |

---

*Este manual resume los sprints 14 a 17. Para el porqué detallado de cada regla, con más ejemplos numéricos, abrid los apuntes del anexo C.*
