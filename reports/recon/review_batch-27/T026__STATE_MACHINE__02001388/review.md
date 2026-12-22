# Revisão independente — T026/STATE_MACHINE/02001388

**Máquina:** `<Init>d__7` — `PWC.QA.Level.LevelQAManager`
**Evidência DiffableCs:** `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Level/LevelQAManager.cs`
**Pacote prévio:** `prior-batch-20/02001388/` (copiado verbatim)
**Base:** índice rev 2405, fragmento T026 rev 2339, SHA `5b01cfee3a2f…`
**Revisor:** revisor independente 2 (lote 27, grupos C/D) — re-derivação mecânica a partir dos arquivos em disco, sem GitHub.

## Veredito: **accept**

all mechanical checks pass; claim pending_candidate sustained; no material defect

O claim máximo neste lote é `pending_candidate`; nenhum filho vira `done`.

## Checks mecânicos: 57 PASS / 0 FAIL / 2 INFO

Re-derivados com scripts próprios a partir de `evidence/*.cs` e dos pacotes prévios: linhas de declaração/fechamento da classe, campos com offsets, interfaces, link `[IteratorStateMachine]` ao método declarante, stub vazio de MoveNext, blob SHA + SHA-256 + tamanho do DiffableCs, identidade byte a byte do pacote prévio (hash arquivo a arquivo), citação verbatim do veredito prévio, unicidade semântica dos ids U<n>, consistência claim ↔ result ↔ notes, hex em prosa (só valores medidos ou copiados verbatim do pacote prévio), contagem strict taken vs RET, e flags de `file_offset`.

## Defeitos

Nenhum defeito material.

## Fix-ups prescritos (antes da proposta)

Nenhum.

## Pontos verificados

- Remoção de U9 (cobertura global) justificada por escrito e substantivamente correta: o texto prévio de U9 é uma declaração de escopo global, não um unknown deste filho. Scheduler U7 consta como bloqueador.
- Scheduler unknown (U7) consta como bloqueador, não como detalhe (regra do lote 26).
- Discrepância da fila viva **confirmada (lida, não corrigida aqui)**: o registro vivo segue com `attempts=[]` e `review=null` embora exista trabalho prévio executado nos lotes 20/21 — o trabalho prévio existe de fato em disco (pacote copiado e verificado por hash).

## Método

Script de verificação em `review/_verify.py` (checks brutos em `_checks_raw.json` neste diretório). Nada foi escrito no GitHub; nada foi executado do repo; nenhum clone.
