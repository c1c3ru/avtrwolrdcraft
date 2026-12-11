# Notas — T026/STATE_MACHINE/020016aa (filho 17/20 do sub-lote 8)

Máquina: `<Fry>d__11`, typedef 5800, token `0x020016aa`,
dono `PWC.Level.LevelFryApplianceHandler`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (17.304 bytes, SHA
     `673c7f4907e9c71404d326a129f18e799c6108bc86e4915ab7b3ff6ca40b5a08`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (284 bytes, SHA
     `46ba04f788c9e6973f5e394c5b2ed6788c5a52957171e3056e4ac7b7d8c5d3a2`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.117 bytes, SHA
     `dd3fe061a62206e8f4dc2e3a5a28a3fde1352c68ae2b5815b2b83e0ea8e8c7fe`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `c81ec81ec20cc8f346a40341baf22d255404c9465869237478bbe42235c994bf`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `b75645ae69ff848487fb0a022d3e133d1e2004a01925c51c45c672a5445ee94e`): **71/71 endereços alcançáveis, 11/11 calls,
   10/10 taken edges idênticos**. Janela `0x22de054..0x22de170`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Sem dispatch virtual (`BLR`) e sem `StartCoroutine`.
   - Estado 0: `state=-1`; `op_Equality(_currentFryArea, null)` e
     `op_Equality(_currentFryDropAreaHnadler, null)` — completa
     (`return false`) **só quando os dois são null**; senão,
     `WaitForSeconds(1.0)` (imediato medido) → yield, `state=1`.
     Poll de 1 em 1 segundo, sem limite de tentativas.
   - Estado 1: `state=-1`; `SetCooked(fryable)` (`fryable` é o campo
     `+0x28` da máquina, argumento da factory) → `return false`. A
     máquina completa aqui. Note: o estado 1 **não** verifica
     `<>4__this` — carrega `fryable` direto da máquina.
   - Helper `0x1b8885c` em dois sites (mesmo endereço dos irmãos
     `020014a2` e `02001697`); nulls → helper `0x1b88980` (`0x22de16c`,
     última instrução).
4. **Cpp2IL** — `LevelFryApplianceHandler.cs` (2.117 bytes, SHA
   `dd3fe061…`): classe `d__11` nas linhas 7–43 (4 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `fryable`
   `+0x28`); `get_Current` com `Length: 8` (linhas 17 e 23, só hint);
   factory `Fry(LevelCookableItemHandler fryable)` com
   `[IteratorStateMachine]` (linhas 53–54). Campos do dono usados, todos
   nomeados: `_currentFryArea` `+0x40`, `_currentFryDropAreaHnadler`
   `+0x48` (typo `Hnadler` como no `.cs`).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 71 instr., 284 B, arestas, 11 calls | `census.json` + `.bin` | `673c7f49…` / `46ba04f7…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c81ec81ec20cc8f346a40341baf22d255404c9465869237478bbe42235c994bf` (capstone 5.0.7) |
| Cross-check 71/71, 11/11, 10/10 | `crosscheck.json` | `b75645ae69ff848487fb0a022d3e133d1e2004a01925c51c45c672a5445ee94e` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `dd3fe061…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para os campos usados (todos nomeados no `.cs`);
  quando os dois campos ficam null é estado de runtime.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — corpo de `SetCooked` (sem bytes locais); sem dispatch virtual
  nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×2, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b8885c` (dois sites; terceiro filho do sub-lote a
  usá-lo).
- **U13** — corpo e efeitos de `LevelCookableItemHandler.SetCooked`.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: o estado 0 completa sem yield quando os dois
  campos já são null na primeira chamada — a máquina pode terminar no
  primeiro `MoveNext` sem esperar nada.
