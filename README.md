# 🧠 Segundo cerebro con Claude y Obsidian

Un conjunto de *skills* (instrucciones que Claude usa solo cuando hacen falta) para que Claude guarde, ordene y consulte
tus notas de Obsidian.

- **Le preguntás** "¿en qué quedó el proyecto X?" y responde leyendo tus notas.
- **Le decís** "anotá esto" o "guardalo en el cerebro" y crea la nota en su lugar, con sus enlaces.
- **Le pedís** "chequeá la bóveda" y te muestra enlaces rotos y notas sueltas.

Tus notas son archivos de texto en tu PC. Claude lee las que necesita para responderte.

## Qué necesitás

| Programa | Para qué | |
|---|---|---|
| [Obsidian](https://obsidian.md/download) | Ver y editar las notas. Es gratis | Obligatorio |
| [Claude Code](https://code.claude.com/docs/en/setup) | Usar las skills, desde la terminal o la app de escritorio. Pide un plan pago de Claude o una cuenta de la API | Obligatorio |
| [Git](https://git-scm.com/downloads) | Bajar y actualizar este repo. En Windows incluye Git Bash | Recomendado |
| [Python 3](https://www.python.org/downloads/) | El chequeo de la bóveda | Recomendado |
| [GitHub CLI](https://cli.github.com/) | Solo para la skill `idea-a-issue` | Opcional |

No hace falta ningún plugin de Obsidian. Las skills quedan en tu PC: no funcionan en el chat web de claude.ai ni en Cowork.

## Instalación fácil: que la haga Claude

1. Instalá Obsidian y Claude Code.
2. Abrí Claude Code en cualquier carpeta.
3. Copiá este mensaje, completá lo que está entre `[ ]` y mandalo. Lo que no sepas, dejalo vacío: te lo pregunta.

```text
Quiero instalar mi segundo cerebro con este repo:
https://github.com/leeguins/Skills-Segundo-Cerebro-ByLeeguins

Antes de hacer nada, leé su README.md y su INSTALAR.md. Después seguí INSTALAR.md
paso a paso, preguntame lo que falte y mostrame el plan antes de crear o cambiar algo.

SOBRE MI BÓVEDA
- Ruta de mi carpeta de Obsidian: [ej.: D:/Notas/Mi Cerebro]
- ¿Ya tiene notas?: [sí / no, empiezo de cero]
- Formato: [A: el del repo / B: mantener el mío / C: ayudame a elegir]
- Para qué la voy a usar: [ej.: facultad, trabajo, proyectos]
- Carpetas que no se pueden tocar: [ej.: Diario, Trabajo/Clientes / ninguna]

SKILLS ESENCIALES (instalalas todas)
- segundo-cerebro: consulta mis notas y guarda resúmenes de conversaciones.
- capturar-nota: guarda apuntes, links y PDF. Lo que más voy a guardar es:
  [ej.: apuntes de clase, artículos, reuniones]
- organizar-boveda: revisa y ordena. ¿Enlaces entre temas distintos?: [sí / no]
- obsidian-markdown: la sintaxis de Obsidian.

SKILLS OPCIONALES (instalá solo las que digan sí)
- estudiar-repasar, para explicar temas y preparar exámenes: [sí / no]
  Qué estudio y cómo me gustan los resúmenes: [ej.: Derecho; cortos, con ejemplos]
- obsidian-bases, para armar tablas con mis notas: [sí / no]
- idea-a-issue, para guardar ideas como issues de GitHub: [sí / no]
  Mi usuario de GitHub: [ej.: juanperez]

No borres ni muevas ninguna nota mía. Al terminar, comprobá que funcione y decime
qué instalaste, dónde, y tres frases para probarlo.
```

> Claude te va a pedir permiso para escribir en su carpeta de configuración (`.claude`): es donde van las skills.
> Si no usás Git, bajá el repo con **Code → Download ZIP**, descomprimilo y en el mensaje poné la ruta de esa carpeta
> en vez del link.

## Elegí tu formato

Estas skills nacieron con **la forma de ordenar de una persona**. No tiene por qué ser la tuya.

| | Para quién | Qué pasa |
|---|---|---|
| **A. El del repo** | Empezás de cero o querés algo ya armado | Se copia [`boveda-inicial/`](boveda-inicial/): `Estudio`, `Proyectos`, `Ideas` y `Reglas`, con sus índices |
| **B. El tuyo** | Ya tenés notas y te gusta cómo están | Solo se agrega una carpeta de reglas que describe **tu** orden. Tus notas no se mueven |
| **C. A medida** | No estás seguro | Claude te hace unas preguntas y te propone uno |

El formato A tiene estas costumbres, y todas se pueden cambiar:
- Cada materia o proyecto tiene un **índice**, una nota `_MOC` que lista las demás.
- Cada nota lleva arriba unos datos (tipo, estado, etiquetas) y termina con un enlace a su índice.
- Las notas se enlazan solo dentro de su materia o proyecto.
- Nada se borra: va a `Papelera/`, con la fecha.

## Skills incluidas

| Skill | Qué hace | Ejemplo | Origen |
|---|---|---|---|
| **Esenciales** | | | |
| `segundo-cerebro` | Consulta tus notas, guarda conversaciones y cierra la sesión | "¿Qué tengo anotado sobre X?" | Propia |
| `capturar-nota` | Guarda apuntes, links, PDF e ideas | "Anotá esto" | Propia |
| `organizar-boveda` | Revisa y ordena, mostrando antes el plan | "Chequeá la bóveda" | Propia |
| `obsidian-markdown` | Enseña a Claude la sintaxis de Obsidian | "¿Cómo hago un callout?" | Adaptada de [obsidian-skills](https://github.com/obsidianmd/obsidian-skills), de Steph Ango (MIT) |
| **Opcionales** | | | |
| `estudiar-repasar` | Explica temas, enseña y toma examen | "Explicame X", "tomame examen" | Adaptada de [socratic-tutor](https://github.com/janestreet/agent_skills), de Jane Street (MIT), y [otras](skills/estudiar-repasar/LICENCIAS.md) |
| `obsidian-bases` | Arma tablas que se completan con tus notas | "Armame una tabla con mis proyectos" | Adaptada de [obsidian-skills](https://github.com/obsidianmd/obsidian-skills), de Steph Ango (MIT) |
| `idea-a-issue` | Guarda ideas de tus proyectos en GitHub | "Se me ocurrió una mejora para X" | Propia |

**Sobre las opcionales:** el segundo cerebro funciona completo sin ellas.
- **`estudiar-repasar` no es parte del sistema de notas.** Es un extra para quien estudia: usa tus apuntes si los hay, y
  si no, explica igual. Se activa con frases comunes como "explicame X"; si no la querés, no la instales.
- **`idea-a-issue` escribe en GitHub.** Te muestra el texto y espera tu OK antes de publicar.

## Instalación manual

Para hacerlo sin ayuda, con el formato A.

**1. Bajá el repo**

```
git clone https://github.com/leeguins/Skills-Segundo-Cerebro-ByLeeguins.git
cd Skills-Segundo-Cerebro-ByLeeguins
```

**2. Copiá las skills** a la carpeta personal de Claude Code. Si ya tenés alguna con el mismo nombre, guardala antes:
estos comandos la reemplazan.

Windows (PowerShell):

```powershell
$skills = "segundo-cerebro","capturar-nota","organizar-boveda","obsidian-markdown"
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
$skills | ForEach-Object { Copy-Item -Recurse -Force ".\skills\$_" "$HOME\.claude\skills\" }
```

Mac o Linux:

```bash
mkdir -p ~/.claude/skills
for s in segundo-cerebro capturar-nota organizar-boveda obsidian-markdown; do cp -R "skills/$s" ~/.claude/skills/; done
```

Para sumar una opcional, agregá su nombre a la lista.

**3. Copiá la bóveda inicial.** Copiá **lo que hay adentro** de `boveda-inicial/` a una carpeta nueva y vacía. En
Obsidian: *Abrir carpeta como bóveda* y elegila.

**4. Creá tu configuración.** Copiá `config/segundo-cerebro.ejemplo.json` a la carpeta `.claude` de tu usuario, con el
nombre `segundo-cerebro.json`, y completá `boveda`.

**5. Comprobá.** Abrí Claude Code, escribí `/skills` y fijate que estén. Si falta alguna, usá `/reload-skills`. Después
probá con "chequeá la bóveda".

## Configuración

Todo lo personal está en **un solo archivo**: `segundo-cerebro.json`, en `C:\Users\TU-USUARIO\.claude\` (Windows) o
`~/.claude/` (Mac y Linux). Podés editarlo o pedirle a Claude que lo cambie.

| Campo | Qué es |
|---|---|
| `boveda` | La ruta de tu bóveda. En Windows, con `/`: `D:/Notas/Mi Cerebro` |
| `carpetas` | Cómo se llaman las principales. `null` si no usás alguna |
| `estudio_por_anio` | `true` si ordenás `Estudio/Año 1/Materia` |
| `secciones_estudio`, `secciones_proyecto` | Las carpetas de cada materia y de cada proyecto. `null` en las que no uses |
| `otras_areas` | Otras carpetas principales, como `["Trabajo", "Viajes"]` |
| `indices`, `frontmatter` | `false` si no querés notas índice (`_MOC`) o los datos de arriba de cada nota |
| `enlaces_entre_ramas` | `true` para permitir enlaces entre materias o proyectos distintos |
| `no_tocar` | Carpetas que Claude puede leer, pero no cambiar sin que lo pidas |
| `github_usuario` | Solo para `idea-a-issue` |

Las costumbres de escritura (nombres, etiquetas, tus preferencias) están en la nota `Reglas/Reglas.md` de tu bóveda.

## Actualizar

Pedile a Claude: *"Actualizá las skills de mi segundo cerebro siguiendo INSTALAR.md"*. A mano: `git pull` en la carpeta
del repo y repetí el paso 2. Tu configuración y tus notas no se tocan; si habías editado una skill, ese cambio se pierde.

## Desinstalar

Borrá de `.claude/skills/` las carpetas de las skills que instalaste, y `.claude/segundo-cerebro.json`. Tus notas quedan
como están: son archivos comunes y Obsidian las sigue abriendo.

## Cuidado con tus notas

- Las skills le indican a Claude no borrar, no sobrescribir y pedirte permiso antes de cambiar una nota que ya existe.
  Son instrucciones, no un candado: **hacé un respaldo** de tu bóveda antes de empezar y cada tanto.
- No guardes contraseñas ni claves en la bóveda.

## Licencias

Lo propio de este repo tiene licencia [MIT](LICENSE): podés usarlo y modificarlo conservando el aviso. Las skills adaptadas
incluyen los avisos de sus autores en su `LICENCIAS.md`.
