---
name: organizar-boveda
description: >-
  Revisa y ordena la bóveda de Obsidian del usuario. Usala con "chequeá la bóveda", "está todo en orden", "ordená esto",
  "links rotos", "notas sueltas", "armá el índice de X", "mové esta carpeta", "creá la carpeta de una materia o
  proyecto". Muestra el plan antes de cambiar. No es para guardar una nota nueva (capturar-nota).
---

# Organizar la bóveda

## Configuración (siempre primero)

Leé `.claude/segundo-cerebro.json` de la carpeta de trabajo si existe; si no, `~/.claude/segundo-cerebro.json`. Si no
hay ninguno, no supongas una ruta: decí que falta configurar y que los pasos están en el README del repo. `boveda` es la
carpeta de la bóveda; los nombres entre `< >` son los de `carpetas` y las secciones. Lo que está en `null` no se usa. Si `indices` o
`frontmatter` es `false`, no los crees ni los propongas.

Las reglas están en `<reglas>/Reglas.md` y los nombres en `<reglas>/Mapa.md`. Leé la sección que toque; los dos enteros,
solo si vas a mover, renombrar o crear carpetas.

**Primero el plan, después el cambio:** mostrá qué archivos y qué cambia, y esperá el OK. Si el pedido ya es puntual y
claro, ese es el OK.

## Chequear

```bash
python "${CLAUDE_SKILL_DIR}/scripts/chequeo.py"
```

Si `python` no existe, probá `python3`. **Solo lee.** `--todo` no recorta las listas; `--repos` suma el estado de git;
`--config <archivo>` usa otra configuración. Revisa estructura, enlaces rotos y entre ramas, frontmatter, `⬆️`, índices,
tipos y estados, y que el mapa y los filtros coincidan con el disco.

Contá lo importante primero, agrupado, con el arreglo que proponés para cada grupo. No pegues la salida cruda. En una
bóveda que ya existía es normal que haya muchos hallazgos: no propongas arreglar todo junto, preguntá por dónde empezar.

## Arreglar

- **Enlace roto:** buscá el nombre parecido. Si la nota no existe, pasalo a texto plano.
- **Enlace entre ramas** (solo si `enlaces_entre_ramas` es `false`): a texto plano. Si estaba en `🔗 Relacionado`, sacá la
  línea.
- **Fuera de su índice:** sumala al índice, en el grupo de su tema.
- **Sin frontmatter, o tipo y estado raros:** proponé el valor (Reglas §7) y completá sin tocar el texto ni borrar campos.
- **Índice nuevo:** Reglas §4. Si ya existe, agregá lo que falta y respetá lo escrito a mano.
- **Duplicados:** mostralos de a pares y recomendá cuál queda. No fusiones sin OK.

## Crear una materia, un proyecto o un subproyecto

Carpetas según Reglas §1 y §2, su índice, la línea en el índice de arriba, la fila en el mapa, los filtros de Obsidian
(las secciones de repo y desarrollo) y una línea en el historial.

## Mover o renombrar una carpeta

1. **Quién la usa:** procesos (por su línea de comandos **y por la carpeta desde la que corren**), accesos directos,
   tareas programadas, MCP, skills enlazadas, entornos de Python (`.pth`) y configuraciones con la ruta. Si algo la está
   usando, avisá y esperá.
2. **Repos:** `git status` antes y después. Con cambios sin commitear, avisá y esperá.
3. **Movés** y corregís: enlaces con ruta, rutas entre backticks, `userIgnoreFilters`, el mapa y el historial. Si era una
   de las carpetas principales, también `segundo-cerebro.json`.
4. Corré el chequeo y compará con el de antes.

## Límites
- Nunca borres: mové a `<papelera>/<YYYY-MM-DD>/<ruta original>`. Si el destino ya existe, usá otro nombre.
- `.obsidian/` (salvo `userIgnoreFilters`), `.claude/` y lo que figure en `no_tocar`: solo con pedido explícito.
- Dentro de un repo no se escribe nada de Obsidian.
