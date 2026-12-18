# Notas — T026/STATE_MACHINE/02000585 (sub-lote 13, lote 3 do T026)

Máquina: `<AnimateCoroutine>d__8`, typedef 1411, token `0x02000585`,
dono `BWYW.BWYWSkillLevel`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (51.323 bytes, SHA
     `989fc088d2da7e7e224fbab363f9e5678323db874ee5f0dac6c2ed3b70498cf6`) —
     confere com a spec em `specs_sub-batch-13.json` (o campo `bytes: 852` da
     spec é o tamanho da janela `.bin`, não do `.json` — ver Divergências).
   - `census.bin` (852 bytes, SHA
     `5cd0af0d50ccffac993aa90b2410c9b6ff3328c5038aefd2892b8f998acc19a3`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.344 bytes, SHA
     `d00597de6371dd50084a8ebff307e483d28527e9d11754907579733d7bd93ead`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (213 instruções). Cruzamento com o censo (ver
   `crosscheck.json`): **213/213 endereços alcançáveis, 33/33 calls,
   27/27 taken edges idênticos**. Janela `0x1d65b78..0x1d65ecc`,
   status `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`. RET único em `0x1d65ec4`, nomeado
   separadamente, nunca contado como taken.
3. **O censo é COMPLETO para este filho (achado principal).** Ao contrário dos
   irmãos com jump table deste lote, aqui o conjunto alcançável do censo é
   igual ao desassembly linear (213 = 213, 0 instruções fora do censo). O
   despacho é comparação direta — `cmp w8,#1; b.eq 0x1d65db4; cbnz w8,
   0x1d65ea4` em `0x1d65bd8–0x1d65be0` — sem `br` indireto, sem tabela, sem
   corpos de case sem atribuição. Não há `jumptable.json` porque não há
   jump table a resolver.
4. **Despacho certificado:** estado 0 → corpo de entrada (T3–T4); estado 1 →
   resume (T5–T6); qualquer outro estado (incl. -1) → `return false`
   (T2/T7). Um único yield: `Current = WaitForSecondsRealtime(_animationTime
   * 0.5)`, próximo estado 1, `return true` (`0x1d65d94–0x1d65db0`).
   Conclusão no estado 1 (restore + `Action.Invoke`, `return false`).
   Sumidouro de falha em `0x1d65ec8` (`BL 0x1b88980`, 14 sites `cbz`).
5. **Cpp2IL** — `BWYWSkillLevel.cs` (2.344 bytes, SHA `d00597de…`):
   classe `d__8` nas linhas 6–46 (8 campos: `<>1__state` `+0x10`,
   `<>2__current` `+0x18`, `<>4__this` `+0x20`, `isIncrement` `+0x28`,
   `onLevelIncremented` `+0x30`, `<levelText>5__2` `+0x38`,
   `<startScale>5__3` `+0x3c`, `<startZRotation>5__4` `+0x48`); `Current`
   com `Length: 8` (linhas 20 e 26, só hint); ctor linha 30; `MoveNext`
   linha 32; `get_Current` linhas 35 e 38; `Reset` linha 41; `Dispose`
   linha 44; factory `AnimateCoroutine()` com `[IteratorStateMachine]`
   (linhas 69–70). Campos do dono confirmados no mesmo arquivo:
   `_skillLevelText` `+0x20` (linha 50), `_skillLevelParent` `+0x28`
   (linha 52), `_animationTime` `+0x30` (linha 56), `_angleOnIncrement`
   `+0x34` (linha 59), `_scaleOnIncrement` `+0x38` (linha 62),
   `_onLevelIncrementedEvent` `+0x40` (linha 65).
6. **file_offset derivado dos targets próprios (não emprestado):** os 20
   `metadata_targets` do censo deste filho dão todos
   `vaddr − file_offset = 0x4000`. MoveNext `0x1d65b78` →
   file_offset `0x1d61b78`. Cross-check obrigatório: os bytes do
   `libil2cpp.so` verificado (só-leitura) nesse file_offset são
   byte-idênticos ao `census.bin` (SHA `5cd0af0d…`). Segmento RX do ELF
   `0x1914d6c..0x3f95d80` confirma o delta.
7. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. Factory/ctor/Dispose/Current/Reset são registrados
   como **não medidos** (só assinaturas no `.cs`), não assumidos a partir
   do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 213 instr. alcançáveis, 852 B, 33 calls, 27 taken | `census.json` + `.bin` | `989fc088…` / `5cd0af0d…` |
| Desassembly MoveNext (esta rodada, 213 instr.) | `move-next.asm.txt` | ver `crosscheck.json` |
| Cross-check 213/213, 33/33, 27/27 (+ RET 1) | `crosscheck.json` | ver `claim.json` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d00597de…` |
| Parse do owner.cs (linhas) | `owner_parsed.json` | `99b7f102…` |
| Estado pending, deps T022–T025, 0 attempts | `_fresh/tasks_fresh.json` (rev 2210, main HEAD `d59ef7f3`) | `c1c36dfa…` |
| Aceite do filho / escopo do sub-lote 13 | `specs_sub-batch-13.json` | — |
| Formato do contrato parcial (modelo) | `batch-03/sub-batch-13/0200056f/result.json` | — |
| Bytes do .so no file_offset | `batch-03/inputs/libil2cpp.so` (só-leitura) | `b63661fa…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

1. **spec desatualizada — libil2cpp.so:** `specs_sub-batch-13.json` lista
   `out/recon/il2cpp/libil2cpp.so` como "404 on main (not versioned; user
   PC/Drive only)". DESATUALIZADO: o arquivo está na main em
   `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`, 2026-12-12T17:30:44Z). Esta
   rodada usou a cópia local verificada (74.680.624 bytes, SHA-256
   `b63661fa…`) SOMENTE-LEITURA para o cross-check de bytes; binário nunca
   executado.
2. **Caminho do input_ref divergente:** o `input_ref` da fila
   (`out/recon/il2cpp/libil2cpp.so`) não corresponde ao caminho real no repo
   (`il2cpp_in/libil2cpp.so`). O SHA-256 do input_ref confere com a cópia
   verificada, então só o caminho está defasado.
3. **Campo `bytes` da spec:** o `bytes: 852` do `flow_census` na spec é o
   tamanho da janela `.bin`, não do arquivo `census.json` (51.323 bytes);
   o `sha256` da spec é o do `.json` e confere. Registrado para não haver
   leitura errada do campo.
4. `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes da
   main, como diz a spec; NÃO foram usados. Por isso os 3 alvos `BLR` e os
   6 helpers de runtime ficam sem identidade (U2, U5, U6).
5. **Censo completo (achado, não erro):** ao contrário dos irmãos com jump
   table, o censo cobre 100% do fluxo linear deste filho — sem `br`
   indireto, sem corpos sem atribuição. Nenhum `jumptable.json` foi
   produzido porque não há tabela a resolver.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper do sumidouro de nulo `0x1b88980` (14 sites `cbz`).
- **U2** — identidades dos 3 `BLR x9` (leitura/escrita de texto TMP_Text,
  `Action.Invoke`); slots de vtable pinados, métodos não provados.
- **U3** — semântica do scheduler Unity (yield `WaitForSecondsRealtime`,
  StartCoroutine, parada, destruição do host).
- **U4** — corpos de `LeanTween.scale`/`rotateZ` (só os argumentos do
  call-site estão pinados).
- **U5** — helper de lazy-init `0x1b886e8` e os 3 tipos do GOT.
- **U6** — helpers de runtime `0x1b8885c` (class-init check), `0x1b88694`
  (write barrier), `0x1b88970` (alocação).
- **U7** — factory/ctor/Dispose/Current/Reset além das assinaturas do `.cs`.
- **U8** — quem inicia esta coroutine (`IncrementLevel`, `StartCoroutine`).
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — significado exato do fator 0.5 na duração e dos limites
  `[Range]`; leitura two-phase inferida do código, não de spec.
- **U11** — comportamento de exceção (sem handler; re-entrada após throw
  não observada).
- **U12** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas; `complete_body_proven=false`.
- **U13** — idiom `str [x19,#0x18]!` / `ldr [x0,#0x38]!` com write-back
  (a aritmética confere com os offsets do `.cs`; revisão deve confirmar).

## Ressalvas para a revisão

- **CONTRATO PARCIAL (pending-candidate).** Não marque este filho `done`
  com base neste contrato sozinho: Dispose/Current/Reset/factory não foram
  medidos (só stubs no `.cs`), as dependências T024/T025 estão pendentes e
  as adições desta rodada **ainda não passaram por revisão independente**.
  O grafo MoveNext em si está fechado (213/213), mas o aceite do filho
  exige o ciclo completo com revisão.
- Não há contrato anterior nem revisão independente registrada para este
  filho. Não há exclusão de escopo estabelecida — exclusão não se prova
  com 0 bytes, e nada aqui a alega.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Gate mecânico pré-entrega rodado nesta rodada (ver `02000585_gate.py`):
  endereços citados conferidos contra o desassembly, linhas `.cs`
  conferidas como declarações, taken estrito 27 vs RET 1, ids U<n> únicos
  U1–U13, metadados do censo verbatim, file_offset re-derivado dos 20
  targets próprios (delta 0x4000, cross-check de bytes OK).
