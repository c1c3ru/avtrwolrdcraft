# T026/STATE_MACHINE/0200053f — <Start>d__3 (MaxDummyStarsPassData.StarsPassManager)

Status: **pending-candidate (accept-partial)** — aguardando revisão independente.
Base: main HEAD `d59ef7f3`, tasks.json rev 2210, estado na fila: pending.

## O que foi medido (nesta run)

- MoveNext `0x1d4f0c4..0x1d4f188` (196 bytes). Censo == desassembly linear independente:
  49/49 instruções, 8/8 chamadas, 7/7 taken edges, 1 RET (`0x1d4f180`, nomeado
  separadamente, nunca contado como taken). Sem jump table, sem branch indireto,
  sem instrução linear-only.
- `file_offset` do MoveNext: `0x1d4b0c4` (delta `0x4000`, re-derivado dos
  **5 metadata_targets do próprio filho**, todos unânimes). Cross-check:
  census.bin byte-idêntico ao libil2cpp.so nesse file_offset. Segmento RX do
  ELF (`0x1914d6c..0x3f95d80`) confirma delta `0x4000`.
- Todas as 8 chamadas identificadas (5 com metadata_targets verbatim):
  class-init `0x1b886e8`, `WaitUntilStoreReady` (`0x1d4dfd4`), write barrier
  `0x1b88694`, `EnsureInitialized` (`0x1d413d8`), `BarManager.Init`
  (`0x1d42938`), `ShouldShowNewBadge` (`0x1d4e320`), `SetNewBadgeActive`
  (`0x1d45770`), sink `0x1b88980`.

## Contrato temporal (resumo)

- **T0** — fábrica `Start()` (owner.cs linhas 60-61), `[IteratorStateMachine]`.
  Alocação/argumento do .ctor NÃO medidos (U7).
- **T1** — entrada + lazy-init guard (flag em `[x20,#0x456]`).
- **T2** — dispatch: estado 1 → T4; qualquer outro estado (incl. −1) → T5
  (return false); estado 0 → T3.
- **T3 (estado 0)** — estado=−1; `WaitUntilStoreReady` → Current; barrier;
  estado=1; return **true** (único yield).
- **T4 (estado 1)** — estado=−1; `EnsureInitialized`; null-checks de
  `<>4__this` e `_starsBarManager` → sink T6; `Init(0)`; `ShouldShowNewBadge`
  (argumento w1 NÃO pinado, U4; receptor via cadeia estática, U5);
  `SetNewBadgeActive(resultado & 1)`; cai em T5.
- **T5** — return **false**: a máquina completa no máximo na 2ª chamada de
  MoveNext (salvo desvio para o sink).
- **T6 (sink)** — `BL 0x1b88980` em `0x1d4f184`, última instrução da janela,
  sem RET depois dela. Semântica EXATA DESCONHECIDA (U1) — não tratar como
  throw provado nem como return-false provado.

## Por que pending (não done)

- Dispose / get_Current / Reset: só stubs .cs, corpos NÃO medidos (U6).
- Sink de falha-nula sem semântica provada (U1); argumento de
  `ShouldShowNewBadge` não pinado (U4); receptor estático sem identidade (U5).
- Corpos dos 5 callees com metadata não medidos (U8).
- Dependências T024 (pending) e T025 (pending) não certificadas; o enumerador
  aninhado `<WaitUntilStoreReady>d__0` (02000539) é ele próprio
  `unresolved_scope_pending` neste lote (U9).
- Agendamento Unity (enumerador aninhado, StopCoroutine, destruição do host)
  fora do recorte (U10, U11).

## Divergências encontradas nas specs guardadas

1. A spec diz que `libil2cpp.so` está "404 on main" — DESATUALIZADO: está em
   `il2cpp_in/libil2cpp.so` desde o commit `d59ef7f3`. Cópia local verificada
   usada SOMENTE-LEITURA para o cross-check de bytes; nunca executada.
2. O `input_ref` da fila (`out/recon/il2cpp/libil2cpp.so`) não corresponde ao
   caminho real no repo (`il2cpp_in/libil2cpp.so`); o SHA-256 confere, só o
   caminho está defasado.
3. `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes da main
   (só PC/Drive); não foram usados.

## Entregáveis neste diretório

`result.json`, `claim.json`, `move-next.asm.txt`, `crosscheck.json`,
`census.json`, `census.bin`, `owner.cs`, `owner_parsed.json`,
`0200053f_profile.json`. Nenhuma escrita no GitHub; nenhuma modificação na fila.
