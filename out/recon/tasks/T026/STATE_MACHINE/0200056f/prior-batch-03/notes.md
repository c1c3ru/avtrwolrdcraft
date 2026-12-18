# T026/STATE_MACHINE/0200056f — <Init>d__67 (BWYW.BWYWMenuManager)

Status: **pending-candidate (accept-partial)** — aguardando revisão independente.
Base: main HEAD `d59ef7f3`, tasks.json rev 2210, estado na fila: pending.

## O que foi medido (nesta run)

- MoveNext `0x1d5df40..0x1d5e4b8` (1400 bytes). Censo INCOMPLETO: o conjunto
  alcançável do censo cobre só o guard de entrada, o dispatch e o
  epílogo — 73/73 instruções, 16/16 chamadas, 2/2 taken edges, 1 RET
  (`0x1d5e4b0`, nomeado separadamente). O desassembly linear independente do
  mesmo .bin verificado tem **350 instruções, 65 chamadas, 42 taken edges**.
- **Jump table resolvida nesta run** (a novidade deste filho): o dispatch usa
  `br x10` em `0x1d5e048` com tabela em `.rodata` — base `0xb55912`
  (file_offset `0xb55912`, segmento R, delta 0), bytes `11 00 00 39` lidos
  SOMENTE-LEITURA da cópia verificada do libil2cpp.so. Mapeamento:
  estado 0→`0x1d5e090`, 1→`0x1d5e04c`, 2→`0x1d5e04c`, 3→`0x1d5e130` —
  cada entrada cai exatamente num prólogo de case `mov w8,#-1` (verificado).
  Evidência em `jumptable.json`. Estados 1 e 2 compartilham a mesma entrada
  e se comportam identicamente nesta janela.
- `file_offset` do MoveNext: `0x1d59f40` — delta `0x4000` **EMPRESTADO** (o
  filho tem 0 metadata_targets próprios; delta estabelecido do lote,
  segmento RX `0x1914d6c..0x3f95d80`). Cross-check: census.bin byte-idêntico
  ao libil2cpp.so nesse file_offset; todos os 65 alvos de BL estão dentro
  do segmento RX, então o delta vale para todas as chamadas.
- `calls[]` e a tabela de transições foram REESCRITOS contra o desassembly
  linear, não herdados do censo (49 BLs só existem no desassembly).

## Contrato temporal (resumo)

- **T0** — fábrica `Init()` (owner.cs linhas 237-238), `[IteratorStateMachine]`.
  Alocação/argumento do .ctor NÃO medidos (U10).
- **T1** — entrada + lazy-init guard (16 BLs `0x1b886e8`, flag `[x19,#0x4dd]`).
- **T2** — dispatch: estado > 3 (incl. −1) → return false; senão jump table.
- **T3 (estados 1 e 2)** — predicado `0x1cdcc60` (U5): falso → yield null,
  próximo estado 2; verdadeiro → continuação compartilhada (T5).
- **T4 (estado 0)** — `get_IsEditor`: não-editor → cai em T3; editor +
  `0x3ccb8d8` verdadeiro (U6) → `0x3cdc214`, yield null, próximo estado 1.
- **T5 (estado 3 + continuação)** — predicado `0x1c9a210` (U7): falso →
  yield null, próximo estado 3 (**self-loop**, polling por frame);
  verdadeiro → corpo longo (T6).
- **T6 (corpo longo)** — 20 callees sem identidade pinada (U8); escreve
  `_currentSkillType` (+0x170), `_tasksItemsPool` (+0x100) e
  `_tasksContainerPool` (+0x108); 9 cbz → sink; termina em return false.
- **T7** — yields (todos Current=null, return true). **T8** — return false
  (fora de alcance ou fim do corpo longo). **T9 (sink)** — `BL 0x1b88980`
  em `0x1d5e4b4`, última instrução da janela, sem RET depois; semântica
  EXATA DESCONHECIDA (U1).

## Por que pending (não done)

- Dispose / get_Current / Reset: só stubs .cs, corpos NÃO medidos (U9).
- 20 callees do corpo longo sem identidade (U8); predicados `0x1cdcc60`
  (U5), `0x1c9a210` (U7) e callees do ramo editor (U6) sem metadata.
- Sink de falha-nula sem semântica provada (U1); `get_IsEditor` identificado
  por mesmo-endereço com os censos dos contratos-irmãos 0200000d e 02000581 (U14).
  **Correção aplicada neste run**: o tipo declarante foi corrigido de "Application"
  para `PazuCore.Utils` — o censo do 02000581 pinna `0x1ca6610` como
  `PazuCore.Utils.get_IsEditor` (token `0x060011c0`, mdi 4543), idêntico ao pin do
  censo do 0200000d; o "Application" anterior vinha da prosa do trabalhador do
  0200000d, não do censo dele.
- Dependências T024 (pending) e T025 (pending) não certificadas (U11).

## Divergências encontradas nas specs guardadas

1. A spec diz que `libil2cpp.so` está "404 on main" — DESATUALIZADO: está em
   `il2cpp_in/libil2cpp.so` desde o commit `d59ef7f3`. Cópia local verificada
   usada SOMENTE-LEITURA (cross-check + leitura da jump table); nunca executada.
2. O `input_ref` da fila (`out/recon/il2cpp/libil2cpp.so`) não corresponde ao
   caminho real no repo (`il2cpp_in/libil2cpp.so`); o SHA-256 confere, só o
   caminho está defasado.
3. Censo incompleto (73/350): `calls[]` e transições reescritos contra o
   desassembly linear + jump table do `.so`.
4. `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes da main
   (só PC/Drive); não foram usados. Delta 0x4000 emprestado e sinalizado.

## Entregáveis neste diretório

`result.json`, `claim.json`, `move-next.asm.txt`, `crosscheck.json`,
`census.json`, `census.bin`, `owner.cs`, `owner_parsed.json`,
`jumptable.json`, `0200056f_profile.json`. Nenhuma escrita no GitHub;
nenhuma modificação na fila.
