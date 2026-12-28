---
name: estudiar-repasar
description: >-
  Explica o enseña un tema y ayuda a preparar exámenes, con el material de la bóveda de Obsidian del usuario y
  priorizando lo que más se toma. Usala con "explicame X", "no entiendo X", "cómo funciona X", "enseñame X", "quiero aprender X", "te
  explico yo y me corregís", "ayudame a estudiar X", "rindo el final de X", "qué toman en X", "haceme un resumen para el
  parcial", "tomame examen", "flashcards de X". Sirve para temas de la facultad y para cualquier otro concepto. No es para
  buscar qué dicen sus notas (segundo-cerebro), ni para explicar el código o el error en el que está trabajando, ni para
  resolver un TP que está haciendo.
---

# Explicar, enseñar y repasar

## Configuración (siempre primero)

Leé `.claude/segundo-cerebro.json` de la carpeta de trabajo si existe; si no, `~/.claude/segundo-cerebro.json`. `boveda`
es la carpeta de la bóveda y las rutas de acá son relativas a ella, entre comillas. Los nombres entre `< >` son los de
`carpetas` y `secciones_estudio`; lo que está en `null` no se usa, y si `indices` o `frontmatter` es `false`,
no los agregues. Si no hay configuración, o `carpetas.estudio` es
`null`, explicá igual, sin buscar material de una materia.

Leer no necesita permiso; guardar una nota, sí.

## 0. Qué está pidiendo

| Pide | Leer (§1) | Ordenar (§2) | Hacer (§3) |
|---|---|---|---|
| Entender algo puntual: "explicame X", "no entiendo X" | Solo las notas de ese tema | No | Explicar |
| Aprenderlo a fondo: "enseñame X", "quiero aprender X" | Las del tema, y sus exámenes si es de una materia | Si hay exámenes | Enseñar |
| Rendir o repasar una materia | Todo | Sí | Lo que pida |

Si no queda claro si quiere una explicación o una sesión, **explicá** y ofrecé la sesión en una línea.

## 1. Leer de verdad el material (siempre primero)

Para un tema puntual, buscalo con Grep en la bóveda y abrí esas notas. Si no hay nada, decilo y explicá igual, marcado
como conocimiento general; si es algo que cambia (versiones, precios, leyes), verificalo en la web. Para una materia:

1. Ubicá la carpeta con la fila de la materia en `<reglas>/Mapa.md` y abrí su índice y el de cada sección.
2. Recorré **todas** las secciones que tenga, no solo `<apuntes>`:

| Sección | Qué sacar |
|---|---|
| `<examenes>` | Enunciados y resoluciones: qué se toma y cómo se corrige |
| `<material>` | Parciales y guías de la cátedra, y el programa de la materia |
| `<apuntes>` | La explicación con sus palabras |
| `<practicas>` | Lo que practicó: en algunas materias también se toma |
| `<externos>` | Resúmenes y exámenes de otros |

3. **Buscá los exámenes también por nombre** (`*Final*`, `*Parcial*`, `*Simulacro*`) en toda la materia: algunos pueden
   estar fuera de `<examenes>`.
4. Abrí las notas enteras del tema, no los fragmentos del Grep. Los PDF, directo o con la skill `pdf`, si está. Si la materia es muy
   grande, leé primero todos los exámenes y después, lo que esos exámenes piden.
5. No uses `<repos>` ni `<papelera>`.

## 2. Ordenar por lo que más se toma

Contá en cuántos exámenes **distintos** aparece cada tema (un final y su resolución cuentan una vez) y mostralo antes
de empezar:

| Tema | Aparece en | Última vez | ¿Tenés apunte? |
|---|---|---|---|

- Estudiá en ese orden. Si se toma mucho y no tiene apunte, avisalo primero: es el hueco más caro.
- Con menos de 3 exámenes, aclará que la muestra es chica. Nunca digas que algo "seguro cae".
- Si no hay exámenes, decilo y ordená por el programa o por lo que más peso tiene en los apuntes.
- Si hay fecha de examen, repartí los temas en los días que quedan.

## 3. Hacer lo que pidió

**Explicar.** Contestá de entrada: sin preguntar primero qué sabe ni hacerle ganarse la respuesta. Que entre
en una pantalla (unas 300 palabras): lo que quede afuera (tipos, variantes, detalles) nombralo en una línea y ofrecelo. En
este orden:
1. **La idea en una oración.**
2. **Qué pasa, antes del nombre:** el mecanismo con palabras comunes y recién después el término técnico. Cada término o
   sigla nueva se explica la primera vez que aparece.
3. **Un ejemplo concreto**, resuelto o con números. Si ayuda, **una** analogía, diciendo dónde deja de valer.
4. **El término formal**, como lo pide la cátedra, si es de una materia.
5. **El error típico**, y cuándo no se aplica.

- Si la pregunta parte de algo falso, aclaralo primero.
- Si simplificás, decilo. Simple no puede ser incorrecto.
- Un gráfico cuando haya un flujo, estados o partes que se conectan.
- Cerrá con **una** pregunta opcional que pida aplicarlo a un caso nuevo, no "¿se entendió?".
- Si sigue sin entender, no repitas lo mismo con otras palabras: cambiá de ejemplo o buscá qué le falta de antes.

**Enseñar.** Sesión de ida y vuelta, de a una pregunta, con diagnóstico y mapa de niveles. Leé `references/ensenar.md`,
al lado de este archivo, antes de empezar. También si quiere explicarte el tema para que corrijas.

**Resumen.** Si `<reglas>/Reglas.md` §8 dice cómo los prefiere, seguí eso. Si no:
- Muchos subtemas chicos y numerados, en bullets cortos. Al pie de cada uno, "Se conecta con: …" y por qué.
- Un "Para retomar" por tema, con lo que hay que saber antes. Gráficos cuando ayuden.
- La teoría va sin mencionar parciales, finales ni años. Lo de exámenes (qué se toma y ejercicios) va junto, al final.
- Verdadero o falso con justificación al cierre de cada tema.

**Tomar examen.** De a una pregunta, al estilo de los exámenes reales. Esperá la respuesta **sin mostrar la correcta**,
corregí explicando y al final dá un puntaje y qué repasar.
Lo que erró vuelve más adelante, preguntado de otra forma. En opción múltiple, que las falsas sean confusiones reales y
que ni el largo ni el orden delaten la correcta. Si pide por escrito, consignas y un
`> [!success]- Solucionario` plegado.

**Flashcards.** De 10 a 30, con `### <Concepto>`, `**P:**` y `**R:**`. Definiciones, porqués y casos borde.

**Conectar con otra materia.** Hacelo en el chat, citando las notas de cada una. En la bóveda se enlaza solo si lo permite `Reglas.md` §3.

## 4. Guardar, si quiere

Al final, ofrecelo en **una** línea. Con su OK:
- `<apuntes>` de la materia, o `<examenes>` si es sobre un examen. `tipo: resumen`, `flashcards` o `examen`, y
  `estado: para-examen`.
- Frontmatter según `<reglas>/Reglas.md` §7; sintaxis, skill `obsidian-markdown`.
- `- ⬆️` al índice de esa sección, enlaces a las notas usadas y la nota sumada a ese índice.
- Si ya existe un archivo con ese nombre, no lo sobrescribas: usá otro o mostrá qué le sumarías.

**Progreso.** Después de enseñar o tomar examen, ofrecé guardar cómo quedó. Va en `<apuntes>/Progreso - <Materia>.md`
(`tipo: practica`, `estado: borrador`), una sola por materia: si existe, se actualiza. Una fila por subtema:

| Subtema | Nivel | Último repaso | Próximo | Qué confundió |
|---|---|---|---|---|

Próximo repaso: a los 2 días con nivel 0 a 2, a los 7 con 3 y a los 21 con 4 o 5. Si hay fecha de examen, nunca después.
Fuera de una materia, dejá el mapa en el chat y preguntá dónde lo quiere.

## Reglas
- Citá de qué nota sale cada cosa. Lo que agregues de conocimiento general, marcalo.
- Si un apunte parece incompleto o contradice a la cátedra, mostralo. No lo completes en silencio.
- **TP en curso:** quiere aprender haciéndolo. Dale pistas y preguntas, no la solución, y no toques el repo del TP.

## Créditos
Adaptada de otras skills: autores, enlaces y licencias en `LICENCIAS.md`, al lado de este archivo.
