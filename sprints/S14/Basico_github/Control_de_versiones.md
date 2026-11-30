# 🕰️ Control de versiones del proyecto

**Para quién:** todo el equipo, de S14 a S17. **Para qué:** que el trabajo no se pierda, que se vea **quién hizo qué** y que el docente pueda ver **exactamente la versión que entregáis**.

> Cómo se crean, mueven y borran archivos y carpetas está en el [README de esta carpeta](README.md). Aquí está lo que va **por encima**: cómo guardar cambios con orden, mirar el historial, volver atrás, trabajar en equipo sin pisaros y **congelar** la entrega.

## Qué es el control de versiones (en 30 segundos)
- Git guarda **cada cambio** del proyecto con un mensaje, una fecha y **la persona** que lo hizo. Cada guardado es un **commit**.
- **Nada se pierde:** se puede ver cómo estaba el proyecto cualquier día y volver a él.
- **Se evalúa con él:** el criterio G (trabajo en equipo) y la nota individual (factor de 0,8 a 1,1) se apoyan en el historial de commits. **Lo que no está en el repositorio no existe para la evaluación.**

## Fechas que importan
| Cuándo | Qué | Qué tiene que estar en el repositorio |
|---|---|---|
| Lunes 30/11, 14:00 | Cierre S14 | Los ficheros del equipo en `sprint-14/`, README y `requirements.txt` en la raíz, commits de todas las personas |
| 1–3/12 | S15 | Modelos y comparación, con commits propios |
| **Jueves 10/12, 14:30** | **Congelación** | Todo subido y la **etiqueta `v1.0-entrega`** creada **antes** de esa hora |
| 11 y 14/12 | S17 | Solo presentación y vídeo; **no se toca código ni memoria** |

## 1. Commits: cuándo y cómo
**Cuándo:** cada vez que terminéis **una cosa con sentido** (un fichero, una corrección, un experimento). Mejor 5 commits pequeños que uno enorme al final del día.

**Mensaje:** `tipo: descripción corta`. Los tipos del curso:

| Tipo | Para | Ejemplo |
|---|---|---|
| `feat:` | algo nuevo que funciona | `feat: añadir el recuperador con abstención` |
| `fix:` | arreglar un error | `fix: corregir la ruta de la base de datos` |
| `docs:` | README, fichas, memoria | `docs: corregir la pregunta P16` |
| `data:` | datos o su documentación | `data: añadir manifiesto de descargas` |
| `exp:` | un experimento (con su resultado) | `exp: probar TF-IDF con n-gramas` |

**Reglas:**
- **Cada persona sube con su cuenta.** Un solo commit «del que sabe más» no sirve.
- **Antes de empezar a trabajar**, traed lo último (en la web, abrid la rama principal y mirad el último commit; con Git, `git pull`).
- **No subáis** claves, contraseñas ni datos personales. Si se os cuela una **clave**, no basta con borrarla: queda en el historial. Revocadla en el servicio donde la creasteis y avisad al docente.
- **Cuadernos:** en Colab, **Reiniciar y ejecutar todo** antes de descargarlos, para que suban con los resultados y se sepa que funcionan de arriba abajo.

## 2. Mirar el historial
- **De todo el proyecto:** en la página principal, el reloj **Commits**. Veréis cada commit, quién lo hizo y cuándo.
- **De un archivo:** abridlo → botón **History**.
- **Qué cambió en un commit:** abridlo y veréis en verde lo añadido y en rojo lo quitado.
- **Quién escribió cada línea:** abrid el archivo → **Blame**.
- **Comprobad cada semana** que todas las personas tienen commits. Si falta alguien, repartid las subidas pendientes.

## 3. Volver atrás
- **Recuperar un archivo borrado o una versión buena:** abrid su historial o el commit del borrado, **View file**, descargad el archivo en bruto y subidlo de nuevo.
- **Deshacer un commit entero:** abrid el commit → **Revert**. GitHub prepara un cambio que lo anula (se revisa y se confirma, el historial sigue intacto).
- **Con Git:** `git revert ID_DEL_COMMIT` (crea un commit que lo deshace). **Evitad `git reset --hard` y `git push --force`:** reescriben el historial y borran el trabajo de los demás.

## 4. Trabajar en equipo sin pisaros
**Lo más sencillo (recomendado para 2–4 personas):** todos trabajáis en la rama principal (`main`), **cada uno en archivos distintos**, y traéis lo último antes de empezar.

**Si dos personas editan el mismo archivo** puede salir un **conflicto**:
- **En la web:** GitHub avisa de que el archivo cambió. Copiad vuestro texto, recargad la página, volved a editar con la versión nueva y pegad lo vuestro.
- **Con Git:** `git pull` marca el conflicto dentro del archivo con `<<<<<<<`, `=======` y `>>>>>>>`. Abrid el archivo, dejad el texto correcto, **borrad esas marcas**, y haced `git add archivo` y `git commit`.
- **Para evitarlos:** el reparto del backlog dice quién toca qué. Si hay que tocar lo de otra persona, avisadla antes.

**Una rama (opcional, para cambios grandes o arriesgados):**
1. En la página principal, el desplegable **main** → escribid un nombre (`demostrador`) → **Create branch**.
2. Trabajad y haced commits en esa rama.
3. Cuando esté listo, **Compare & pull request** → **Create pull request**. **Lo revisa otra persona del equipo** (quien revisa no es quien escribió) → **Merge pull request**.
4. Lo que se evalúa es **lo que haya en `main`**: no dejéis trabajo importante olvidado en una rama.

## 5. Congelación: la etiqueta `v1.0-entrega`
**Qué es:** una marca con nombre que apunta a una versión concreta del repositorio. **A las 14:30 del 10/12 se evalúa lo que esté en `main`**, y la etiqueta lo deja claro.

**Cómo crearla (5 minutos), lo último, con todo ya subido:**
1. En la página principal, a la derecha: **Releases → Create a new release**.
2. En **Choose a tag** escribid `v1.0-entrega` y elegid **Create new tag**.
3. Destino: `main`.
4. Título (por ejemplo «Entrega final») y **Publish release**.
5. Comprobadlo: la etiqueta aparece en **Releases** y en el desplegable de ramas y etiquetas.

*Con Git:* `git tag v1.0-entrega` y después `git push origin v1.0-entrega`.

**Reglas:**
- **La crea una persona que no escribió esa parte**, justo después de la revisión con la rúbrica.
- **Después no se toca código ni memoria.** Un fallo crítico solo se corrige con permiso del docente y dejándolo documentado.
- Los nombres de los botones pueden cambiar un poco. Si no encontráis **Releases**, puede que vuestra cuenta no tenga permiso de escritura: que lo haga otra persona del equipo o avisad al docente.
- **Si son las 14:30 y no está la etiqueta:** avisad al docente **ya**, explicad qué falta y no cambiéis nada más.

## Lista de comprobación
- [ ] Todas las personas tienen commits con su propia cuenta.
- [ ] Los mensajes siguen `tipo: descripción`.
- [ ] No hay claves, contraseñas ni datos personales en el repositorio (ni en el historial).
- [ ] Lo importante está en `main`, no en ramas sueltas.
- [ ] README y `requirements.txt` están en la raíz y se han probado en una carpeta limpia.
- [ ] La etiqueta `v1.0-entrega` existe **antes de las 14:30 del 10/12**.
