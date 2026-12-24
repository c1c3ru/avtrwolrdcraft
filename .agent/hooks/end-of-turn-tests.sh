#!/usr/bin/env bash
# Gate obrigatório do host do AvatarWorld (Claude Code Stop e uso manual).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TIMEOUT="${GOVERNED_AGENT_TEST_TIMEOUT:-900}"
DETECT_ONLY=0
while [ "$#" -gt 0 ]; do
    case "$1" in
        --root) ROOT="$2"; shift 2 ;;
        --timeout) TIMEOUT="$2"; shift 2 ;;
        --detect-only) DETECT_ONLY=1; shift ;;
        *) echo "argumento desconhecido: $1" >&2; exit 2 ;;
    esac
done
ROOT="$(cd "$ROOT" && pwd)"
if [ "$DETECT_ONLY" = 1 ]; then
    printf 'stack=mixed\ntest_cmd=bash .agent/hooks/host-tests.sh\nreason=AvatarWorld host explícito\n'
    exit 0
fi
LOG="$ROOT/.agent/logs/end-of-turn-tests.log"
mkdir -p "$(dirname "$LOG")"
if timeout "$TIMEOUT" bash "$ROOT/.agent/hooks/host-tests.sh"; then
    printf '%s | PASS | host\n' "$(date -u '+%FT%TZ')" >> "$LOG"
    exit 0
else
    status=$?
    printf '%s | NOT-VERIFIED | exit=%s\n' "$(date -u '+%FT%TZ')" "$status" >> "$LOG"
    echo "Host não aprovado (exit=$status): corrija ou declare bloqueio; não declare testes aprovados." >&2
    exit 2
fi
