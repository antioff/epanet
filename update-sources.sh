#!/bin/sh -eu
# Обновить epanet до новейшего тега upstream v<версия>.
# Подробности: ../update-upstream-git.sh и README-AFALINA.md.
# Запуск: ./update-sources.sh [-t vВЕРСИЯ] [-c]   (-c: сразу собрать и выложить)
G="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
exec "$G/../update-upstream-git.sh" -d "$G" -p v "$@"
