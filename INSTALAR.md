# Guía de instalación para Claude

Esta guía es para el agente que instala. La persona puede no saber programar: hablale simple, en su idioma, y preguntá
de a poco. El README explica qué es cada cosa.

## Reglas
- **No borres, muevas ni edites ninguna nota existente.** Instalar solo agrega archivos.
- **Nunca sobrescribas** una skill, una nota o una configuración que ya exista sin mostrarlo y tener el OK.
- Mostrá el plan completo (qué archivos, dónde) y esperá **un** OK antes de escribir.
- No instales programas ni cambies permisos de Claude por tu cuenta: pasale el enlace o proponelo.
- No pidas contraseñas ni claves.

## 1. Mirar qué hay
Sin cambiar nada:
- El repo: si no está en la PC, clonalo en una carpeta que la persona elija, fuera de la bóveda. Sirve para actualizar.
- Si están `git` y `python` (o `python3`), y `gh` solo si quiere `idea-a-issue`.
- Si la carpeta de la bóveda existe y si tiene notas. Si existe, mirá las carpetas principales y abrí dos o tres notas
  para ver cómo las escribe.
- Si en `~/.claude/skills/` ya hay skills con estos nombres, y si existe `~/.claude/segundo-cerebro.json`.

Si no tiene Obsidian, pasale el enlace (https://obsidian.md/download) y seguí igual: la bóveda es una carpeta común.

## 2. Preguntar lo que falte
Usá lo que ya completó y no repitas preguntas. Hace falta saber:
1. Ruta de la bóveda.
2. Formato: A (el del repo), B (mantener el suyo) o C (elegir juntos).
3. Para qué la va a usar: define qué carpetas hacen falta. Si no estudia, `estudio` va en `null`.
4. Si quiere enlaces entre temas distintos y qué carpetas no se tocan.
5. Qué skills opcionales quiere. **Aclarale que `estudiar-repasar` no es parte del funcionamiento del segundo cerebro**:
   es un extra para estudiar. Si no contestó, no la instales.
6. Con `idea-a-issue`: su usuario de GitHub.

**Para C**, preguntá de a una: qué guarda más, si piensa por temas o por proyectos, y si prefiere pocas carpetas o muchas.
Proponé **una** estructura, mostrala como árbol y ajustala con lo que diga.

Si ya hay muchas notas, sugerí un respaldo antes de seguir.

## 3. Mostrar el plan
Un árbol de lo que se va a crear, las skills y la configuración completa. Esperá el OK.

## 4. Instalar
Claude Code pide permiso para escribir en `~/.claude/`. Avisale a la persona antes, y si lo rechaza, no busques otra vía:
pasale los comandos de "Instalación manual" del README.

1. **Skills:** copiá cada carpeta elegida de `skills/` a `~/.claude/skills/`, entera (con `references/`, `scripts/` y
   `LICENCIAS.md`). Las esenciales son `segundo-cerebro`, `capturar-nota`, `organizar-boveda` y `obsidian-markdown`.
2. **Bóveda:**
   - **A o C:** copiá el contenido de `boveda-inicial/`, sin las áreas que no use, y sacá sus líneas de `_MOC Inicio.md`.
     Si cambian los nombres de las carpetas, cambiá también los de los índices.
   - **B:** copiá solo `Reglas/` (con otro nombre si ya tiene una) y **reescribí `Reglas.md` para que describa su orden
     real**, conservando los números de sección, porque las skills los citan. Completá `Mapa.md` con sus carpetas. Si no
     usa índices ni frontmatter, preguntale si los quiere de ahora en más; si no, que las reglas digan que no se usan y poné
     `indices` o `frontmatter` en `false`.
     Su nota de inicio, si tiene, queda como está: no crees `_MOC Inicio.md`, y sacá los enlaces que le apunten.
   - Pasá sus preferencias (resúmenes, qué guarda más) a `Reglas.md` §8.
   - En `Historial.md`, una línea con la fecha y "instalación".
3. **Configuración:** partí de `config/segundo-cerebro.ejemplo.json` y guardala como `~/.claude/segundo-cerebro.json`.
   Rutas con `/`, también en Windows. Los nombres tienen que coincidir con las carpetas y con `Reglas.md`.
4. **Permisos, si quiere:** para que Claude lea la bóveda desde cualquier carpeta sin preguntar cada vez, se puede sumar
   su ruta a `permissions.additionalDirectories` en `~/.claude/settings.json`. Explicáselo y hacelo solo con su OK, sin
   tocar el resto del archivo.

## 5. Comprobar
1. Que el JSON sea válido y que cada skill tenga su `SKILL.md`.
2. `python ~/.claude/skills/organizar-boveda/scripts/chequeo.py`. En una bóveda nueva puede avisar que todavía no se abrió
   en Obsidian. En una que ya existía es normal que marque muchas cosas: contalo así, sin proponer arreglar todo.
3. Que las skills aparezcan en `/skills`. Si no, `/reload-skills` o abrir una sesión nueva.
4. Que ninguna nota existente haya cambiado.

Cerrá con: qué se instaló y dónde, cómo abrir la carpeta en Obsidian (*Abrir carpeta como bóveda*) y tres frases para
probar, según lo que instaló.

## Actualizar
1. `git pull` en la carpeta del repo.
2. Compará cada skill instalada con la del repo. Si la persona la había editado, mostrale la diferencia y preguntá.
3. Copiá solo las que ya tiene instaladas. Ofrecé las nuevas, sin instalarlas solas.
4. No toques `segundo-cerebro.json` ni la bóveda. Si la configuración de ejemplo tiene campos nuevos, proponé sumarlos.

## Desinstalar
Mostrá qué carpetas de `~/.claude/skills/` y qué configuración se van a borrar, y esperá el OK. La bóveda no se toca.
