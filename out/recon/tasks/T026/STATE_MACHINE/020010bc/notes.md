# Notas — T026/STATE_MACHINE/020010bc (filho 11/20 do sub-lote 7)

Máquina: `<Start>d__5`, typedef 4282, token `0x020010bc`,
dono `PWC.World.WorldTrain`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (208 bytes,
   SHA `ae7ac2c89900aeb41b8171fac5dac258582f8ee7b7ae820b5d99a6b2328ea8dc`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **52/52 endereços alcançáveis, 8/8 calls,
   7/7 taken edges idênticos** ao `flow-census/020010bc.json` (SHA
   `8b75ad4f54b3de84f2958de99ef10eb494084cd3f849ca22df1f5e360222f510`).
   Janela `0x21053ec..0x21054bc`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.eq` estado 1 (`0x2105494`), `cbnz` → `false`;
     estado 0 cai no caminho do snapshot.
   - Estado 0: `state=-1`; `this.transform` (`get_transform`, `0x2105440`)
     e `localPosition` (`0x210544c`) → `_initialLocalPosition` (+0x38,
     `stp s0,s1` + `str s2`); `new WaitForSeconds(1.0f)` (alloc
     `0x1b88970`, `.ctor` `0x2105474`, s0=1.0f) → Current, estado 1,
     `true`.
   - Estado 1: `state=-1`; `WorldTrain.Animate(this)` (`0x21054a4`) e
     `false`. Current (o WaitForSeconds) nunca é limpo.
   - Nulos (this, transform) → helper `0x1b88980` (`0x21054b8`).
3. **Cpp2IL** — `WorldTrain.cs` (1.676 bytes, SHA `7592b374…`,
   verificado no `fetch_log.json`): classe `d__5` nas linhas 6–41 (3
   campos); `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` nas linhas 63–64; `_initialLocalPosition`
   +0x38 (linha 51); `Animate()` linha 61.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 52 instr., 208 B, arestas, 8 calls | `flow-census/020010bc.json` + `.bin` | `8b75ad4f…` / `ae7ac2c8…` |
| Desassembly MoveNext (esta rodada) | `020010bc/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/WorldTrain.cs` | `7592b374…` |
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
máquina, construído nesta rodada. Os nomes dos callees gerenciados
(`get_transform`, `get_localPosition`, `WaitForSeconds..ctor`, `Animate`)
vêm dos `metadata_targets` do próprio censo desta rodada.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U10)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (não chamado nesta janela).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (só o tipo WaitForSeconds e o guard de init).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `Animate`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O caminho normal tem exatamente dois `MoveNext` (snapshot + espera de 1s,
  depois `Animate` + fim); o objeto WaitForSeconds permanece em Current
  após o término.
