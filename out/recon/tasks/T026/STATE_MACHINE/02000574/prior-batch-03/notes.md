# T026/STATE_MACHINE/02000574 — <LevelUpCoroutine>d__31 (BWYW.BWYWSkillLevelProgressBarManager)

Status: **pending-candidate (accept-partial)** — aguardando revisão independente.
Base: main HEAD `d59ef7f3`, tasks.json rev 2210, estado na fila: pending.

## O que foi medido (nesta run)

- MoveNext `0x1d5ee78..0x1d5f424` (1452 bytes). Censo INCOMPLETO: o conjunto
  alcançável do censo cobre só o guard de entrada, o dispatch e o
  epílogo — 38/38 instruções, 3/3 chamadas, 2/2 taken edges, 1 RET
  (`0x1d5f41c`, nomeado separadamente). O desassembly linear independente do
  mesmo .bin verificado tem **363 instruções, 61 BL + 1 BLR, 41 taken edges**.
- **Jump table resolvida nesta run**: dispatch com `br x10` em `0x1d5eeec` e
  tabela de **16 bits** (`ldrh`) — base `0xb55916` (file_offset `0xb55916`,
  segmento R, delta 0), 7 halfwords `0, 80, 114, 149, 182, 261, 316` lidos
  SOMENTE-LEITURA da cópia verificada do libil2cpp.so. Mapeamento:
  estado 0→`0x1d5eef0`, 1→`0x1d5f030`, 2→`0x1d5f0b8`, 3→`0x1d5f144`,
  4→`0x1d5f1c8`, 5→`0x1d5f304`, 6→`0x1d5f3e0` — seis entradas começam com
  `mov w8,#-1`; a do estado 6 começa com `ldr x8,[x19,#0x28]` (verificado).
  Evidência em `jumptable.json`.
- `file_offset` do MoveNext: `0x1d5ae78` — delta `0x4000` **EMPRESTADO** (o
  filho tem 0 metadata_targets próprios; delta estabelecido do lote,
  segmento RX `0x1914d6c..0x3f95d80`). Cross-check: census.bin byte-idêntico
  ao libil2cpp.so nesse file_offset; todos os alvos de BL estão dentro do
  segmento RX.
- `calls[]` e a tabela de transições foram REESCRITOS contra o desassembly
  linear, não herdados do censo (58 BLs + 1 BLR só existem no desassembly).

## Contrato temporal (resumo)

- **T0** — fábrica `LevelUpCoroutine(Action)` (owner.cs linhas 109-110),
  `[IteratorStateMachine]`. Alocação/argumento do .ctor NÃO medidos (U11).
- **T1** — entrada + lazy-init guard (3 BLs `0x1b886e8`, flag `[x20,#0x4e4]`).
- **T2** — dispatch: estado > 6 (incl. −1) → return false; senão jump table.
- **T3–T9** — seis yields `WaitForSeconds(Part1..Part6)` (durações dos campos
  `_levelUpAnimationDurationPart1..6`, +0xB4..+0xC8), próximos estados 1..6:
  estado 0 posiciona e salva `<position>5__2` (+0x30); estado 1 anima
  `_progressBar`; estado 2 anima `_nextLevelProgressBar`; estado 3 testa
  `_currentSkillType` via `0x1d5ebf0` (falso → yield estado 4; verdadeiro →
  continuação compartilhada); estado 4 cai na continuação (bloco
  `_lastDayIcon`, animações, yield estado 5); estado 5 retorna a posição
  (metade de `<position>5__2`) e yield estado 6.
- **T10 (estado 6)** — invoca o delegate `OnComplete` via `blr x9`
  (layout do delegate NÃO pinado, U9) e cai em return false. É o efeito
  observável de conclusão da coroutine.
- **T11** — return false (fora de alcance ou fim do estado 6). A máquina
  completa no máximo na 7ª chamada de MoveNext. **T12 (sink)** —
  `BL 0x1b88980` em `0x1d5f420`, última instrução da janela, sem RET depois;
  semântica EXATA DESCONHECIDA (U1). 24 cbz convergem para o sink.

## Por que pending (não done)

- Dispose / get_Current / Reset: só stubs .cs, corpos NÃO medidos (U10).
- 14 callees sem identidade pinada (U8); `get_transform`/`get_gameObject`/
  `WaitForSeconds..ctor`/alocação identificados só por mesmo-endereço com o
  contrato-irmão 02000199 (U15).
- Sink de falha-nula sem semântica provada (U1); layout do delegate
  `OnComplete` não pinado (U9).
- Dependências T024 (pending) e T025 (pending) não certificadas (U12).

## Divergências encontradas nas specs guardadas

1. A spec diz que `libil2cpp.so` está "404 on main" — DESATUALIZADO: está em
   `il2cpp_in/libil2cpp.so` desde o commit `d59ef7f3`. Cópia local verificada
   usada SOMENTE-LEITURA (cross-check + leitura da jump table); nunca executada.
2. O `input_ref` da fila (`out/recon/il2cpp/libil2cpp.so`) não corresponde ao
   caminho real no repo (`il2cpp_in/libil2cpp.so`); o SHA-256 confere, só o
   caminho está defasado.
3. Censo incompleto (38/363): `calls[]` e transições reescritos contra o
   desassembly linear + jump table do `.so`.
4. `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes da main
   (só PC/Drive); não foram usados. Delta 0x4000 emprestado e sinalizado.

## Entregáveis neste diretório

`result.json`, `claim.json`, `move-next.asm.txt`, `crosscheck.json`,
`census.json`, `census.bin`, `owner.cs`, `owner_parsed.json`,
`jumptable.json`, `02000574_profile.json`. Nenhuma escrita no GitHub;
nenhuma modificação na fila.
