# Notas — T026/STATE_MACHINE/020010d4 (filho 18/20 do sub-lote 7)

Máquina: `<Start>d__4`, typedef 4306, token `0x020010d4`,
dono `PWC.World.Buildings.WorldBuildingStorageUnitIndicator`. Base: fila
revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (536 bytes,
   SHA `c15f585a0857fc2c8bf4579029678de5ada9394b9cd17ff23aecf70517b681ac`,
   re-verificado) foi desmontado nesta rodada com
   **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **134/134 endereços alcançáveis, 19/19 calls,
   18/18 taken edges idênticos** ao `flow-census/020010d4.json` (SHA
   `5427ec307d1625f6019e3ba5e0ff08ee1e992811c6edc649e7c154f3da80bb9b`).
   Janela `0x210b4cc..0x210b6e4`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
2. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Despacho: `cmp #2`, `b.eq` estado 2 (`0x210b564`), `cmp #1`, `b.eq`
     estado 1 (`0x210b614`), `cbnz` → `false`.
   - Estado 0: `state=-1`; `get_IsEditor` (`0x210b558`); não-editor →
     caminho TryLoad. Editor (estado 0 ou 1): null-check GOT (slot
     **#0x778**, diferente do #0xb88 dos irmãos); não-nulo → yield null,
     estado 1; nulo → caminho TryLoad. Estado 1 **não** repete `IsEditor`.
   - Caminho TryLoad: `TryLoadData([GOT #0xdd8], &out [sp,#8], 0)`
     (`0x210b68c`, mdi 28094); `shouldBeVisible` (+0x28) = resultado & 1;
     `_view.SetActive(resultado & 1)` (`0x210b6b0`); yield null, estado 2.
   - Estado 2: `shouldBeVisible` falso → `false`. Verdadeiro →
     `TryLoadData([GOT #0xde0], &out, 0)` (`0x210b58c` — outro storage
     GOT que o da primeira chamada); verdadeiro → `false`. Falso →
     `FocusOnVector2Position(clampper, this.transform.position)`
     (`0x210b5f0`, mdi 22140) e `SaveData([GOT #0xde0], [GOT #0xa50], 0)`
     (`0x210b608`, mdi 28092); `false`.
   - Detalhe medido: `x19` (o iterador) é sobrescrito com o objeto #0xde0
     em `0x210b584` e restaurado pelo epílogo (`ldp x20,x19,[sp,#0x20]`
     em `0x210b6d0`).
   - Nulos (this, `_view`, transform, clampper) → helper `0x1b88980`
     (`0x210b6e0`).
3. **Cpp2IL** — `WorldBuildingStorageUnitIndicator.cs` (1.688 bytes, SHA
   `49b1a258…`, verificado no `fetch_log.json`): classe `d__4` nas linhas
   6–42 (4 campos, incl. `<shouldBeVisible>5__2` bool 0x28);
   `get_Current` Length 8 (linhas 16 e 22); `Start()` com
   `[IteratorStateMachine]` nas linhas 58–59.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 134 instr., 536 B, arestas, 19 calls | `flow-census/020010d4.json` + `.bin` | `5427ec30…` / `c15f585a…` |
| Desassembly MoveNext (esta rodada) | `020010d4/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/Buildings/WorldBuildingStorageUnitIndicator.cs` | `49b1a258…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks_rev1919.json` (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 7 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`; mais os 4 `input_refs` da fila, também
ausentes localmente e não usados.

## O que NÃO foi reaproveitado

Não existe contrato anterior para este filho. Primeiro contrato temporal da
máquina, construído nesta rodada. A semelhança parcial com `02000e84` (o
padrão IsEditor + singleton + yield) foi verificada instrução por
instrução; o caminho TryLoad/SetActive/Focus/SaveData e o slot GOT #0x778
são próprios deste filho, medidos, não importados.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (um site).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (singleton #0x778, #0xdd8, #0xde0, #0x268, #0xa50).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do singleton (slot #0x778, diferente dos irmãos).
- **U12** — semântica de `TryLoadData`/`SaveData` e a diferença #0xdd8/#0xde0.
- **U13** — semântica de `FocusOnVector2Position`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O valor `out` de `TryLoadData` ([sp,#8]) é escrito mas nunca lido nesta
  janela — o que ele contém é desconhecido (U12).
