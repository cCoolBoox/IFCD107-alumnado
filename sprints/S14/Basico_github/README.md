# 🗂️ Crear, mover y borrar archivos y carpetas en GitHub

**Para quién:** todo el equipo, en el proyecto final (S14–S17). **Cuánto:** 10 minutos de lectura; después, es consultar.
**Todo se hace desde el navegador.** Al final hay una versión con Git para cuando haya que mover muchas cosas.

> Lo básico (subir un archivo, escribir en GitHub, qué es un *commit*, invitar al equipo) está en [Cómo entregar en GitHub](../../../material/5.%20Como_entregar_en_GitHub.md). Aquí solo está lo que falta: **carpetas, mover, renombrar y borrar**.
>
> **Historial, volver atrás, trabajo en equipo y la etiqueta de la entrega:** [Control de versiones](Control_de_versiones.md).

## Tres reglas antes de tocar nada
1. **Nada se guarda hasta que pulsáis el botón verde *Commit changes*.**
2. **GitHub no guarda carpetas vacías.** Una carpeta existe solo si tiene al menos un archivo dentro.
3. **Nada se pierde.** Cada commit queda en el historial: lo que borréis o rompáis se puede recuperar (apartado 5).

## Qué quiero hacer
| Quiero… | Ir a |
|---|---|
| Crear una carpeta | [1](#1-crear-una-carpeta) |
| Subir varios archivos o una carpeta | [2](#2-subir-varios-archivos-o-una-carpeta) |
| Renombrar un archivo o moverlo a otra carpeta | [3](#3-renombrar-o-mover-un-archivo) |
| Borrar un archivo o una carpeta | [4](#4-borrar) |
| Recuperar algo borrado | [5](#5-recuperar-algo-borrado) |
| Mover una carpeta entera o muchos archivos | [6](#6-mover-muchas-cosas-de-una-vez-con-git) |

---

## 1. Crear una carpeta
1. Entrad en la carpeta donde queréis crear la nueva (por ejemplo `sprint-14`).
2. **Add file → Create new file**.
3. En el cuadro del nombre escribid el nombre de la carpeta **seguido de una barra**: `datos/`. Al escribir la `/` veréis que la carpeta aparece como una ruta.
4. Seguid escribiendo el nombre del primer archivo: `datos/LEEME.md`. (Podéis encadenar carpetas: `datos/procesados/LEEME.md`.)
5. Escribid algo en el archivo (una línea basta: `Aquí van los datos procesados.`).
6. **Commit changes…**, mensaje corto y **Commit changes**.

✅ La carpeta `datos/` ya existe, con ese archivo dentro. Si solo la queréis «reservada», dejad un `LEEME.md` que explique qué va a ir.

## 2. Subir varios archivos o una carpeta
1. Entrad en la carpeta de destino.
2. **Add file → Upload files**.
3. **Arrastrad** los archivos o **una carpeta entera** a la zona gris. La estructura de la carpeta se mantiene.
4. Mensaje de commit y **Commit changes**.

⚠️ **Límites del navegador:**
- **Hasta 100 archivos por subida** y **25 MB por archivo**. Si tenéis más, dividid la subida en varias o comprimidlas en **un solo `.zip`**.
- Si subís 100 páginas descargadas o un `.rar` de 30 MB, el repositorio engorda y todo el equipo lo paga. **Subid solo lo que otra persona necesita para repetir vuestro trabajo.**

## 3. Renombrar o mover un archivo
En la web, renombrar y mover son **lo mismo**: cambiar la ruta del archivo.

1. Abrid el archivo.
2. Pulsad el lápiz ✏️ (**Edit this file**).
3. Arriba, en el cuadro del nombre (la ruta), cambiad lo que queráis:
   - **Renombrar:** cambiad solo el nombre. `borrador.md` → `informe_final.md`.
   - **Mover a una carpeta que ya existe o nueva:** escribid la ruta completa. `informe_final.md` → `sprint-14/informes/informe_final.md`.
   - **Subir un nivel:** colocad el cursor al principio del cuadro y pulsad **Retroceso** (o escribid `../` delante del nombre).
4. **Commit changes…** y confirmad.

⚠️ Esto mueve **un archivo cada vez** y cada movimiento es **un commit**. Mover 40 archivos así son 40 commits y mucho tiempo: para eso, el apartado 6.

## 4. Borrar
**Un archivo:**
1. Abridlo.
2. Menú **⋯** (tres puntos, arriba a la derecha del archivo) → **Delete file**.
3. Mensaje de commit (`Quito el borrador antiguo`) y **Commit changes**.

**Una carpeta:**
- En la página de la carpeta, buscad el menú **⋯** de la propia carpeta: si ofrece **Delete directory**, usadlo.
- Si no aparece, borrad los archivos de uno en uno (cuando no queda ninguno, la carpeta desaparece) o usad el apartado 6.

⚠️ Antes de borrar, preguntaos: **¿lo cita algún documento?** Si el README dice «los datos están en `datos/original/`» y borráis esa carpeta, el README miente. Borrad y **actualizad el texto en el mismo momento**.

## 5. Recuperar algo borrado
1. En la página principal del repositorio, pulsad el reloj **Commits** (o *History*).
2. Buscad el commit que lo borró (por el mensaje) y abridlo.
3. En el archivo borrado, menú **⋯ → View file** para ver la versión anterior.
4. **Download raw file** (icono de descarga) y subidlo de nuevo a su sitio (apartado 2).

También sirve para **volver a una versión anterior** de un archivo que habéis estropeado: abrid su historial, elegid la versión buena y copiadla.

---

## 6. Mover muchas cosas de una vez (con Git)
Cuando haya que mover una carpeta entera, aplanar una estructura o renombrar muchos archivos, usad Git en vuestro ordenador. **Todo el cambio queda en un solo commit.**

### Una vez: clonar el repositorio
```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
cd REPOSITORIO
```

### Cada vez que vayáis a trabajar
```bash
git pull                       # traer lo que hayan subido los demás
```

### Operaciones
```bash
mkdir datos                    # crear carpeta (recordad: solo existe si tiene archivos)
git mv antiguo.md nuevo.md     # renombrar
git mv informe.md informes/    # mover a una carpeta (debe existir)
git mv sprint-14/sprint-14/* sprint-14/   # sacar todo el contenido de una carpeta a su carpeta padre
git rm fichero.csv             # borrar un archivo
git rm -r carpeta_vieja        # borrar una carpeta y todo lo que contiene
```

### Guardar y subir
```bash
git status                     # ver qué ha cambiado
git add .                      # preparar todos los cambios
git commit -m "docs: mover los datos a datos/procesados"
git push                       # subir a GitHub
```

Después de `git pull` podéis comprobar en la web que todo está donde debe.

---

## Buenas prácticas del equipo
- **Una carpeta, un propósito.** Si dudáis dónde va algo, leed el README del sprint o preguntad antes de mover.
- **Nombres:** en minúsculas, sin espacios ni tildes, con guiones bajos: `plan_datos_licencias.md`.
- **Mensajes de commit útiles:** `docs: corregir la pregunta P16`, `datos: añadir manifiesto`. No valen `cambios` ni `asdf`.
- **Cada persona sube con su cuenta.** El historial es la prueba de quién ha trabajado.
- **No subáis:** contraseñas, claves de API, carpetas `.venv`, cachés ni datos personales. Los ficheros que no deben subirse se listan en `.gitignore`.
- **Si movéis algo, actualizad los textos que lo citan** (README, cuadernos, enlaces).
- **Moved en un solo commit** cuando sean muchos archivos (apartado 6), no uno a uno desde la web.
- **Antes de la congelación (10/12, 14:30):** dejad el repositorio ordenado, sin carpetas anidadas por error ni copias duplicadas, y probad los pasos del README en una carpeta limpia.

## Si algo sale mal
| Qué pasa | Qué hacer |
|---|---|
| No veo el botón **Add file** | No sois colaboradores de ese repositorio: pedid la invitación y aceptadla |
| Subí algo a la carpeta equivocada | Abridlo → ✏️ → cambiad la ruta (apartado 3) |
| «El archivo ya existe» al subir | Usad otro nombre o editad el que ya está |
| `git push` rechazado | Haced `git pull` primero y repetid `git push` |
| Borré algo importante | Apartado 5: está en el historial |
| Dos personas editaron el mismo archivo | Avisad al equipo: se decide cuál versión se queda y se vuelve a subir |
