#!/usr/bin/env bash
# Única vía para escribir issues desde la skill idea-a-issue.
#   idea.sh crear    <dueño/repo> "<título>"  [--seco] [--visible-ok]  < cuerpo
#   idea.sh comentar <dueño/repo> <número>    [--seco] [--visible-ok]  < cuerpo
# Se niega si el repo no es del usuario configurado o es un fork. Ante cualquier duda, no escribe.
set -uo pipefail
no() { echo "NO: $1" >&2; exit "${2:-1}"; }

cfg=".claude/segundo-cerebro.json"; [ -f "$cfg" ] || cfg="$HOME/.claude/segundo-cerebro.json"
[ -f "$cfg" ] || no "falta la configuración: ~/.claude/segundo-cerebro.json"
DUENO=$(sed -nE 's/.*"github_usuario"[[:space:]]*:[[:space:]]*"([^"]*)".*/\1/p' "$cfg" | head -1)
[[ "$DUENO" =~ ^[A-Za-z0-9-]+$ ]] || no "completá github_usuario en $cfg"

[ $# -ge 3 ] || no "uso: idea.sh crear|comentar <dueño/repo> <título|número> [--seco] [--visible-ok] < cuerpo"
accion=$1; repo=$2; dato=$3; shift 3
seco=0; visible_ok=0
for a in "$@"; do case "$a" in
  --seco) seco=1;; --visible-ok) visible_ok=1;; *) no "opción desconocida: $a";;
esac; done
case "$accion" in
  crear) [ -n "${dato// /}" ] || no "falta el título";;
  comentar) [[ "$dato" =~ ^[0-9]+$ ]] || no "el número de issue no es válido: $dato";;
  *) no "acción desconocida: $accion";;
esac
[[ "$repo" =~ ^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$ ]] || no "repo inválido: $repo"
command -v gh >/dev/null || no "falta instalar GitHub CLI (gh)" 2

# 1. Solo repos propios. Se valida lo que responde GitHub, no lo que se escribió.
info=$(gh repo view "$repo" --json nameWithOwner,isFork,visibility,isArchived \
  --jq '[.nameWithOwner,.isFork,.visibility,.isArchived]|join(" ")') || no "no pude verificar $repo en GitHub" 2
info=${info//$'\r'/}
read -r real fork visibilidad archivado <<<"$info"
[ "$(tr A-Z a-z <<<"${real%%/*}")" = "$(tr A-Z a-z <<<"$DUENO")" ] || no "PROHIBIDO: $real no es de $DUENO" 3
[ "$fork" = "false" ] || no "PROHIBIDO: $real es un fork" 3
[ "$archivado" = "false" ] || no "$real está archivado" 3

# 2. Si lo puede leer alguien más, hace falta un OK que lo sepa.
if [ $visible_ok -eq 0 ]; then
  [ "$visibilidad" = "PRIVATE" ] || no "$real es público: mostrá el texto y, con el OK, repetí con --visible-ok" 4
  personas=$(gh api "repos/$real/collaborators" --jq length 2>/dev/null | tr -d '\r')
  [ "$personas" = "1" ] || no "$real es compartido, o no pude comprobarlo: con el OK, repetí con --visible-ok" 4
fi

# 3. Nada de claves, teléfonos ni correos.
cuerpo=$(cat); [ -n "${cuerpo//[[:space:]]/}" ] || no "el cuerpo está vacío"
if printf '%s\n%s\n' "$dato" "$cuerpo" | grep -Eq \
  'gh[opsur]_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|xox[abprs]-|BEGIN [A-Z ]*PRIVATE KEY|\+[0-9][0-9 ()-]{8,}[0-9]|[0-9]{10,}|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}'; then
  no "el texto parece tener una clave, un teléfono o un correo: sacalo" 5
fi

if [ $seco -eq 1 ]; then
  printf 'SECO: %s en %s (%s): %s\n%s\n' "$accion" "$real" "$visibilidad" "$dato" "$cuerpo"; exit 0
fi

# 4. Escribir y comprobar que quedó.
if [ "$accion" = crear ]; then
  gh label create idea -R "$real" --color FBCA04 --description "Idea para más adelante" >/dev/null 2>&1 || true
  url=$(printf '%s\n' "$cuerpo" | gh issue create -R "$real" --title "$dato" --label idea --body-file -) || no "GitHub no creó el issue" 6
  url=${url//$'\r'/}
  gh issue view "$url" --json number,title,url --jq '"CREADO #\(.number) \(.title) \(.url)"' || no "no pude confirmar el issue: revisá $url antes de reintentar" 7
else
  printf '%s\n' "$cuerpo" | gh issue comment "$dato" -R "$real" --body-file - || no "GitHub no agregó el comentario" 6
fi
