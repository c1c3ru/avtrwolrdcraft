#!/usr/bin/env bash
# Suite host explícita do AvatarWorld; não equivale a Unity/Android.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."
command -v python3 >/dev/null || { echo 'NÃO VERIFICADO: python3 ausente' >&2; exit 1; }
[ -x tools/dotnet/dotnet ] && PATH="$PWD/tools/dotnet:$PATH"
command -v dotnet >/dev/null || { echo 'NÃO VERIFICADO: .NET SDK ausente' >&2; exit 1; }
test -f tools/csharp_harness/Harness.csproj || { echo 'NÃO VERIFICADO: harness ausente' >&2; exit 1; }
python3 - <<'PY'
import unittest
suite = unittest.defaultTestLoader.discover("tools", pattern="test_recon_queue.py")
if suite.countTestCases() == 0:
    raise SystemExit("NÃO VERIFICADO: nenhum teste de fila descoberto")
raise SystemExit(0 if unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful() else 1)
PY
dotnet build tools/csharp_harness/Harness.csproj --no-incremental --nologo -v q
output=$(dotnet tools/csharp_harness/bin/Debug/net8.0/Harness.dll) || { printf '%s\n' "$output" >&2; exit 1; }
printf '%s\n' "$output"
grep -Eq '^[1-9][0-9]* passed, 0 failed$' <<< "$output" || { echo 'NÃO VERIFICADO: resumo válido do harness ausente' >&2; exit 1; }
