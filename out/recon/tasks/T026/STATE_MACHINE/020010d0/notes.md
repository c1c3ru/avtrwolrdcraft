# Notas — T026/STATE_MACHINE/020010d0 (filho 17/20 do sub-lote 7)

Máquina: `<Start>d__8`, typedef 4302, token `0x020010d0`,
dono `PWC.World.Buildings.WorldBuildingRemoteConfigView`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (232 bytes,
   SHA `3967fbcf3f7e3cc0d9f4ba6a4beac6fe6bfbc3aab9b2fb1d7e9cb30a0ce4c47`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **58/58 endereços alcançáveis, 8/8 calls,
   9/9 taken edges idênticos** ao `flow-census/020010d0.json` (SHA
   `aaadfe7625c1d5e5d5d6e2b3e06bcb01e9a09f7d9b6b4e5d7d5ea8b7fcd1b7`).
   Janela `0x210ad48..0x210ae30`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   estrutura idêntica à de `02000e84` e `020010cb` (medida, não assumida —
   mesmos GOT slots #0xb88/#0xbb8, mesmo despacho `cmp #1`/`b.eq`/`cbnz`):
   - Despacho: `cmp #1`, `b.eq` estado 1 (`0x210adac`), `cbnz` →
     `false`.
   - Estado 0: `state=-1`; `get_IsEditor` (`0x210ada0`); não-editor →
     `Init(this)` (`0x210ae18`, `WorldBuildingRemoteConfigView.Init`,
     mdi 24762) e `false`.
   - Editor (estado 0 ou 1): null-check GOT (slot #0xb88);
     nulo → `Init(this)` e `false`; não-nulo → yield null, estado 1.
     Estado 1 **não** repete `IsEditor`.
   - Nulo (`<>4__this`) → helper `0x1b88980` (`0x210ae2c`).
3. **Cpp2IL** — `WorldBuildingRemoteConfigView.cs` (2.222 bytes, SHA
   `bcd7d8d0…`, verificado no `fetch_log.json`): classe `d__8` nas linhas
   6–41 (3 campos); `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` nas linhas 74–75.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr., 232 B, arestas, 8 calls | `flow-census/020010d0.json` + `.bin` | `aaadfe76…` / `3967fbcf…` |
| Desassembly MoveNext (esta rodada) | `020010d0/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/Buildings/WorldBuildingRemoteConfigView.cs` | `bcd7d8d0…` |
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
máquina, construído nesta rodada. A semelhança estrutural com `02000e84` e
`020010cb` foi verificada instrução por instrução (mesmos sites relativos,
mesmos GOT slots, mesmo `Init` no mesmo papel) — não foi importada.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (um site).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidade do singleton GOT #0xb88.
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do singleton.
- **U12** — semântica de `Init`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
