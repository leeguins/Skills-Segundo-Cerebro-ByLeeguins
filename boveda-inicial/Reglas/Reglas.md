---
tipo: referencia
tags: [reglas]
estado: revisada
---

# 📏 Reglas

Cómo se ordena esta bóveda. Las skills las leen antes de escribir: **si cambiás algo acá, cambia lo que hacen.** Los
nombres de las carpetas principales también están en `segundo-cerebro.json`; tienen que coincidir.

## 1. Estructura

```
Bóveda/
├── _MOC Inicio.md          índice raíz
├── Estudio/<Materia>/      Material · Apuntes · TPs · Finales · ApuntesExternos · Repos Limpios
├── Proyectos/<Proyecto>/   Documentacion · Repo Limpio · Desarrollo
├── Ideas/                  una nota por idea
├── Reglas/                 reglas, mapa, historial y plantillas
└── Papelera/               lo descartado
```

- Las secciones de una materia se crean **cuando tienen contenido**. Las tres de un proyecto están siempre.
- Un proyecto puede dividirse en subproyectos: cada uno con sus tres carpetas, y una `Documentacion/` común.

## 2. Qué va en cada lugar

| Lugar | Va | No va |
|---|---|---|
| `Material/` | Lo original de la cátedra: libros, guías, parciales. | Notas propias. |
| `Apuntes/` | Notas propias, resúmenes y sus imágenes. | PDF de la cátedra. |
| `TPs/` | Enunciados, entregas y notas de los trabajos. | Repos con `.git`. |
| `Finales/` | Una nota por examen (`Final <Sigla> AAAA-MM-DD`). Originales en `Finales/Archivos/`. | Apuntes. |
| `ApuntesExternos/` | Material de otras personas, por fuente. | Notas propias. |
| `Repos Limpios/` | El repo de cada trabajo. | Notas de Obsidian. |
| `Documentacion/` | Contexto, decisiones, instructivos y una nota por repo. | Copias del código. |
| `Repo Limpio/<repo>/` | El repo con `.git`. | Notas de Obsidian. |
| `Desarrollo/` | Pruebas, borradores y archivos pesados. | Notas para conservar. |

## 3. Enlaces

- Solo a notas que **existen**.
- Cada nota se enlaza con su índice y con notas de su **misma** materia o proyecto. Lo de otra rama va como texto plano.
  Para permitir los cruces, borrá esta línea y poné `"enlaces_entre_ramas": true` en `segundo-cerebro.json`.
- Nunca a un repo, a `Desarrollo/` ni a `Papelera/`.
- Sin ruta. Con ruta y alias solo si el nombre está repetido: `[[ruta/README|README]]`.

Toda nota termina así:

```markdown
## 🔗 Relacionado
- ⬆️ [[<índice de su sección o proyecto>]]
- [[nota hermana]]
```

No lo llevan el índice raíz, los `CLAUDE.md` ni las plantillas.

## 4. Índices

- Uno por materia y uno por proyecto, con nombre `_MOC <Nombre>`. Si una sección crece mucho, el suyo:
  `_MOC <Materia> - <Sección>`.
- Frontmatter: `tipo: moc`, `nivel`, `tags` y `estado: revisada`.
- Cada índice lista **todas** las notas de su materia o proyecto, directo o por un sub-índice (otro `_MOC`, o una
  nota con el tag `indice`), y sube al de arriba.

## 5. Repos

- Nunca entra nada de Obsidian a un repo: ni frontmatter, ni `[[enlaces]]`.
- Los repos, `Desarrollo/` y `Papelera/` se excluyen de Obsidian (Configuración → Archivos y enlaces → Archivos
  excluidos). En `.obsidian/app.json` es `userIgnoreFilters`, lo único que un agente puede cambiar ahí sin pedido.

## 6. Papelera

Nunca se borra nada: va a `Papelera/<AAAA-MM-DD>/<ruta original>`. Solo vos la vaciás, a mano.

## 7. Notas

- Fechas `AAAA-MM-DD`. Nombres sin `:` ni caracteres raros, y sin repetir uno que ya existe.
- Notas de estudio en *Título Capitalizado*. Ideas, memoria y notas de sistema en `minúsculas-con-guiones`.

```yaml
---
materia: <nombre>               # en proyectos: proyecto: <carpeta>
tipo: <ver abajo>
tags:
  - <slug>                      # el de la materia o proyecto (mapa)
  - <tema>                      # 1 a 3, en minúsculas y con guiones
creada: <AAAA-MM-DD>            # en ideas y memoria: fecha
fuente: <clase | libro | web | conversacion | pdf | proyecto>
estado: <ver abajo>
---
```

- **`tipo`:** `apunte`, `resumen`, `practica`, `teoria`, `examen`, `flashcards`, `moc`, `repo-doc`, `cerebro` (memoria de
  conversaciones), `idea`, `proyecto`, `referencia`.
- **`estado`:** en `idea`, `cruda`, `madurando`, `lista-para-proyecto` o `descartada`. En `proyecto` y `cerebro`,
  `activo`, `pausado` o `cerrado`. En los demás, `borrador`, `revisada` o `para-examen`.
- Si una nota ya tiene frontmatter, se completa lo que falta y no se borra nada.

## 8. Mis preferencias

Lo que quieras que Claude tenga en cuenta. Por ejemplo, cómo te gustan los resúmenes.

- Resúmenes: subtemas cortos y numerados; lo de exámenes, todo junto al final.

## 🔗 Relacionado
- ⬆️ [[_MOC Reglas]]
- [[Mapa]]
- [[Historial]]
