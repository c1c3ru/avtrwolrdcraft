# T026/STATE_MACHINE/02000579 — <Init>d__20 (BWYW.PWCSkillManager)

Status: **pending-candidate (accept-partial)** — aguardando revisão independente.
Base: main HEAD `d59ef7f3`, tasks.json rev 2210, estado na fila: pending.

## O que foi medido (nesta run)

- MoveNext `0x1d63328..0x1d63518` (496 bytes). Censo == desassembly linear
  independente: 124/124 instruções, 22/22 chamadas, 25/25 taken edges,
  1 RET (`0x1d63510`, nomeado separadamente, nunca contado como taken).
  Sem jump table, sem branch indireto, sem instrução linear-only.
- `file_offset` do MoveNext: `0x1d5f328` (delta `0x4000`, re-derivado dos
  **8 metadata_targets do próprio filho**, todos unânimes). Cross-check:
  census.bin byte-idêntico ao libil2cpp.so nesse file_offset.
- Todas as 22 chamadas identificadas (8 com metadata_targets verbatim):
  class-init `0x1b886e8` (×3), guard helper `0x1b8885c` (×8), write barrier
  `0x1b88694` (×2), `CanUseCloud` (`0x1cdcc60`), `IsReady` (`0x1c9a210`),
  `GetActiveSkillType` (`0x1d57874`, ×2), `IsAnyProgressExist`
  (`0x1d63518` — o próximo método, `exclusive_stop`), `SetActiveSkillType`
  (`0x1d5af14`, ×2), `GetCurrentActiveChapterNameFromSkillType`
  (`0x1d5c420`), sink `0x1b88980`.

## Contrato temporal (resumo)

- **T0** — fábrica `Init()` (owner.cs linhas 107-108), `[IteratorStateMachine]`.
  Alocação/argumento do .ctor NÃO medidos (U8).
- **T1** — entrada + lazy-init guard (flag `[x20,#0x4fc]`).
- **T2** — dispatch: estado 2 → T5; estado 1 → T4; qualquer outro (incl. −1)
  → return false; estado 0 → T3.
- **T3 (estado 0)** — se `_isInit` (+0x44) já está setado → return false;
  senão cai no corpo do estado 1.
- **T4 (estado 1)** — `CanUseCloud` falso → yield null, próximo estado 1;
  verdadeiro → T6.
- **T5 (estado 2)** — pula `CanUseCloud`, vai direto a T6.
- **T6 (IsReady + init)** — `IsReady` falso → yield null, próximo estado 2;
  verdadeiro → lê `GetActiveSkillType`, escreve `_currentSkillType` (+0x40);
  se tipo == 0: `IsAnyProgressExist(1)` e `SetActiveSkillType(1)` conforme;
  depois re-lê o tipo: se == 2 e `GetCurrentActiveChapterNameFromSkillType(1)`
  == 1 → `SetActiveSkillType(1)` e `_currentSkillType = 1`; cai em T9.
- **T7/T8** — yields null (próximos estados 1 e 2). **T9** — `_isInit = true`,
  return false. A máquina completa quando `CanUseCloud` e `IsReady` são
  verdadeiros e o corpo de init roda. **T10 (sink)** — `BL 0x1b88980` em
  `0x1d63514`, última instrução da janela, sem RET depois; semântica EXATA
  DESCONHECIDA (U1). 2 cbz convergem para o sink.

## Por que pending (não done)

- Dispose / get_Current / Reset: só stubs .cs, corpos NÃO medidos (U7).
- Corpos dos 6 callees com metadata não medidos (U5); retorno de
  `GetCurrentActiveChapterNameFromSkillType` comparado a 1 sem tipo pinado (U6).
- Significado dos valores SkillType 0/1/2 e da constante 1 não pinado (U12).
- Sink de falha-nula sem semântica provada (U1).
- Dependências T024 (pending) e T025 (pending) não certificadas (U9).

## Divergências encontradas nas specs guardadas

1. A spec diz que `libil2cpp.so` está "404 on main" — DESATUALIZADO: está em
   `il2cpp_in/libil2cpp.so` desde o commit `d59ef7f3`. Cópia local verificada
   usada SOMENTE-LEITURA para o cross-check de bytes; nunca executada.
2. O `input_ref` da fila (`out/recon/il2cpp/libil2cpp.so`) não corresponde ao
   caminho real no repo (`il2cpp_in/libil2cpp.so`); o SHA-256 confere, só o
   caminho está defasado.
3. **Resolução cruzada**: os metadata_targets deste filho pinam identidades
   que aparecem como NÃO identificadas nos contratos-irmãos do mesmo lote:
   `0x1cdcc60` = `CanUseCloud` (0200056f U5, 02000574 U5),
   `0x1c9a210` = `IsReady` (0200056f U7, 02000574 U7),
   `0x1d57874` = `GetActiveSkillType`, `0x1d5c420` =
   `GetCurrentActiveChapterNameFromSkillType`, `0x1d5af14` =
   `SetActiveSkillType` (0200056f U8). Mesmo vaddr = mesmo método. Os
   contratos-irmãos NÃO foram reescritos nesta run (fora do escopo deste
   trabalhador); fica o achado para o coordenador.
4. `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes da main
   (só PC/Drive); não foram usados.

## Entregáveis neste diretório

`result.json`, `claim.json`, `move-next.asm.txt`, `crosscheck.json`,
`census.json`, `census.bin`, `owner.cs`, `owner_parsed.json`,
`02000579_profile.json`. Nenhuma escrita no GitHub; nenhuma modificação na fila.
