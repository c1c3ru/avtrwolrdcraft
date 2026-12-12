# Notas — T026/STATE_MACHINE/020010ce (filho 16/20 do sub-lote 7)

Máquina: `<Start>d__8`, typedef 4300, token `0x020010ce`,
dono `PWC.World.Buildings.WorldBuildingNewShopDrop`. Base: fila revisão 1919,
main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (420 bytes,
   SHA `29fac1d401f95295ae961f109d4ff4784b107dbefc85c4ad5c702848e187d0ed`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **105/105 endereços alcançáveis, 12/12 calls,
   19/19 taken edges idênticos** ao `flow-census/020010ce.json` (SHA
   `7fe753d0c0ae06508094fda35c0e9743f06e8c38e868b89a0a90849193def2b6`).
   Janela `0x210a5b0..0x210a754`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   mesma estrutura de `02000e86` (medida, não assumida), com duas
   diferenças medidas:
   - Despacho: `cmp #2`, `b.eq` estado 2 (`0x210a61c`), `cmp #1`, `b.eq`
     estado 1 (`0x210a634`), `cbnz` → `false`.
   - Estado 0: `state=-1`; `get_IsEditor` (`0x210a610`); não-editor →
     caminho do try. Editor (estado 0 ou 1): null-check GOT (slot
     #0xb88); não-nulo → yield null, estado 1; nulo → caminho do try.
     Estado 1 **não** repete `IsEditor`.
   - Caminho do try: `_newSignView.SetActive(false)` (`0x210a6ac`) e
     `tryCounter = 0` (`0x210a6b0`) **antes** da primeira chamada.
   - Estado 2: `tryCounter += 1` **antes** da chamada (`0x210a628-0x210a62c`).
     `TryGetServerTime(receiver, &this._currentTime, 0)` (`0x210a6fc`,
     mdi 22553); sucesso OU `tryCounter >= 100` (checado DEPOIS da
     chamada, `cmp #0x64` em `0x210a708`) → `0x210a730`: `_currentTime`
     (long em +0x48) == 0 → `false` SEM chamar `Init`; diferente de
     zero → `Init(this)` (`0x210a73c`, mdi 24746) e `false`. Senão →
     yield null, estado 2.
   - Limite contado: no máximo **101 chamadas** (contador 0..100) e no
     máximo **100 yields** (contador 0..99).
   - Nulos (this, `_newSignView`, receiver) → helper `0x1b88980`
     (`0x210a750`).
3. **Cpp2IL** — `WorldBuildingNewShopDrop.cs` (2.031 bytes, SHA
   `cd8c74a6…`, verificado no `fetch_log.json`): classe `d__8` nas linhas
   6–42 (4 campos, incl. `<tryCounter>5__2` 0x28); `get_Current` Length 8
   (linhas 16 e 22); `Start()` com `[IteratorStateMachine]` nas linhas
   70–71; `_newSignView` +0x20 (linha 52), `_currentTime` (long) +0x48
   (linha 59).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 105 instr., 420 B, arestas, 12 calls | `flow-census/020010ce.json` + `.bin` | `7fe753d0…` / `29fac1d4…` |
| Desassembly MoveNext (esta rodada) | `020010ce/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/Buildings/WorldBuildingNewShopDrop.cs` | `cd8c74a6…` |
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
máquina, construído nesta rodada. A semelhança com `02000e86` foi verificada
instrução por instrução; as duas diferenças (`SetActive(false)` antes do
try e o guarda `_currentTime != 0` antes do `Init`) foram medidas, não
importadas.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (um site).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (singleton, receiver do time manager).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do singleton e do receiver.
- **U12** — semântica de `TryGetServerTime`.
- **U13** — semântica de `Init` e o motivo do guarda `_currentTime != 0`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O cap de 100 tentativas limita tentativas, não tempo de parede: cada yield
  é um frame, e a duração real depende do scheduler (U4). O guarda
  `_currentTime != 0` pode suprimir o `Init` mesmo com sucesso — medido,
  não assumido.
