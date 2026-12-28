---
name: segundo-cerebro
description: >-
  Consulta y guarda en la bóveda de Obsidian del usuario (su "segundo cerebro"), desde cualquier carpeta. LEER, sin
  pedir permiso: cuando pregunta por una materia, un proyecto o algo suyo ("qué tengo sobre X", "dónde anoté", "en qué
  quedó el proyecto", "fijate en el cerebro", "según mis apuntes"). GUARDAR, solo si lo pide: "guardalo en el cerebro",
  "guardá este contexto". CERRAR SESIÓN: "cerremos por hoy", "terminamos", "dejá todo anotado". No es para guardar un
  apunte, PDF o link (capturar-nota) ni para estudiar (estudiar-repasar).
---

# Segundo cerebro: consultar, guardar y cerrar

## Configuración (siempre primero)

Leé `.claude/segundo-cerebro.json` de la carpeta de trabajo si existe; si no, `~/.claude/segundo-cerebro.json`. Si no
hay ninguno, no supongas una ruta: decí que falta configurar y que los pasos están en el README del repo.

- `boveda` es la carpeta de la bóveda. Todas las rutas de acá son relativas a ella. Siempre entre comillas.
- `carpetas`, `secciones_estudio` y `secciones_proyecto` dicen cómo se llama cada cosa. Lo que está en `null` no se usa. Si
  `indices` o `frontmatter` es `false`, no los crees ni los agregues.
- Abajo, `<reglas>`, `<estudio>`, `<proyectos>`, `<ideas>` y `<papelera>` son los nombres de `carpetas`; `<apuntes>`,
  `<documentacion>`, `<repo>`… son los de las secciones.

**Leé solo lo que haga falta**, no los archivos enteros:
- Carpeta exacta, slug, índice o repo de algo: la fila en `<reglas>/Mapa.md` (buscala con Grep).
- Antes de escribir una nota: `<reglas>/Reglas.md` §3 (enlaces) y §7 (notas). Si algo de acá las contradice, mandan ellas.
- Sintaxis de Obsidian: skill `obsidian-markdown`.

## 1. Leer (sin pedir permiso)

1. **Ubicá la rama.** Si nombra una materia o proyecto, andá a su carpeta por el mapa. Si no, buscá el tema con Grep en
   las carpetas configuradas: con y sin tilde, con sinónimos, en nombres y texto.
2. **Empezá por lo que resume:** el índice y las notas `tipo: cerebro` o `tipo: proyecto`. Para "en qué quedó", mirá
   además la última entrada del registro y, si hay repo, `git log -5` y `git status`.
3. **Abrí las notas que coinciden** y las que enlazan en `🔗 Relacionado`. No respondas con el fragmento del Grep.
4. No busques en `<papelera>`, en las secciones de repos de estudio ni en `<desarrollo>`. En `<repo>`, solo si pregunta
   por el código.
5. **Respondé desde sus notas**, citando cada una. Lo que agregues de conocimiento general, marcalo como tal. Si dos
   notas se contradicen, mostralo. Si no hay nada, decilo.

Si quiere prepararse para rendir y está instalada, pasá a `estudiar-repasar`.

## 2. Guardar (solo si lo pide)

Guarda el **resumen de la conversación**, para retomarla dentro de meses.

1. **Dueño:** un proyecto → su `<documentacion>`; una materia → sus `<apuntes>`; la bóveda misma → `<reglas>`; algo que
   no empezó → `capturar-nota`, como idea. Si estás en un repo, compará `git remote get-url origin` con la tabla de repos
   del mapa. Si no queda claro, preguntá **una** vez.
2. **Si ya hay una nota viva del tema, actualizala; no crees otra.** Es la `tipo: cerebro` o `tipo: proyecto` de esa
   carpeta. **Mostrá en pocas líneas qué cambia y esperá el OK.** Cambiá `actualizada`, sumá lo nuevo sin borrar lo
   anterior, pasá lo resuelto de pendientes a conclusiones y agregá una línea al registro.
3. **Si no hay,** creala con nombre `minúsculas-con-guiones`. Si ya existe un archivo con ese nombre, usá otro: nunca
   lo sobrescribas.

```markdown
---
tipo: cerebro
titulo: <título legible>
proyecto: <carpeta del proyecto>     # o materia: <nombre>
fecha: <YYYY-MM-DD>
actualizada: <YYYY-MM-DD>
estado: activo                       # activo | pausado | cerrado
fuente: conversacion
tags: [<slug del mapa>, cerebro]
---

# <Título>

## 🧭 De qué se trató
## ✅ Decisiones tomadas            (cada una con su motivo)
## 📌 Conclusiones
## 🧵 Pendientes
## 🕘 Registro de sesiones          (- <YYYY-MM-DD>: <qué se avanzó>)

## 🔗 Relacionado
- ⬆️ [[<índice del proyecto o de la sección>]]
```

4. **Dejá el orden hecho:** la nota en su índice, y enlaces solo a notas que existan y que permita `Reglas.md` §3.
5. Confirmá en una línea qué guardaste y dónde.

## 3. Cerrar sesión

1. **Mirá qué cambió:** archivos y decisiones de la conversación, y `git status` de los repos que se tocaron.
2. **Mostrá en pocas líneas** qué quedó hecho, qué falta, qué está sin commitear o sin subir, y qué guardarías y en
   qué nota. Pedí **un solo OK**.
3. **Con el OK:** guardá como en §2 (ese OK alcanza). Si el proyecto tiene su propio `CLAUDE.md` con pasos de cierre,
   seguilos. Si cambió una carpeta o un repo, actualizá el mapa y sumá una línea en `<reglas>/Historial.md`.
4. Commit y push, solo si los pide.

Si la sesión no dejó nada que valga la pena, decilo y no guardes.

## Siempre

- **Al terminar un trabajo con decisiones o resultados, ofrecé guardarlo en una sola línea.** Una vez, sin insistir.
- Nunca borres: mové a `<papelera>/<YYYY-MM-DD>/<ruta original>`.
- `.obsidian/`, `.claude/` y lo que figure en `no_tocar`: se leen, pero no se tocan sin pedido explícito.
- Nada de metadata de Obsidian dentro de un repo.
- La fecha sale del reloj de la PC (`Get-Date -Format yyyy-MM-dd` o `date +%F`), no de memoria.
