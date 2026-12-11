# Notas — T026/STATE_MACHINE/020010b4 (filho 9/20 do sub-lote 7)

Máquina: `<Start>d__27`, typedef 4274, token `0x020010b4`,
dono `PWC.World.WorldManager`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (644 bytes,
   SHA `8f82b9b45be0669144634c65f2da3097fb1ae6f31ae1cb6202d7531d6b88dc40`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **161/161 endereços alcançáveis, 25/25 calls,
   23/23 taken edges idênticos** ao `flow-census/020010b4.json` (SHA
   `9cfd3c0155c2d8cf854ac8338b57142ef40a55e7caadf0d09b3b74d9272ea98a`).
   Janela `0x2103ff4..0x2104278`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Despacho: `cmp #2`, `b.eq` estado 2 (`0x2104110`), `cmp #1`, `b.eq`
     estado 1 (`0x2104204`), `cbnz` → `false` (outros estados).
   - Estado 0: `state=-1`; `get_IsEditor` (`0x210407c`); não-editor OU
     singleton nulo (campo estático +0x0 via GOT #0xb88, `op_Equality`
     em `0x21040bc`) → `WorldManager.Init(this)` (`0x2104240`) e yield
     null, estado 2. Editor E singleton não-nulo →
     `SceneManager.LoadScene(1, Single)` (`0x21040f4`, w1=1, x2=0) e
     yield null, estado 1.
   - Estado 1: `state=-1`; `SceneManager.UnloadSceneAsync(0)`
     (`0x2104234`, retorno descartado); cai em `Init(this)` e yield null,
     estado 2.
   - Estado 2: `state=-1`; objeto estático em +0x30 (via GOT #0x9d8)
     passado a `Object.op_Implicit` (`0x2104190`); truthy → byte em
     +0x28: diferente de zero → `false`; senão (ou op_Implicit falso)
     → `PlayBackGroundMusic(false)` (`0x21041f8`, w1=0) e `false`.
     Detalhe medido: em estado 2 o registrador x20 (iterador) é
     sobrescrito com o objeto +0x30 em `0x2104174`; o epílogo restaura
     x20/x19 da pilha.
   - Nulos (this, objeto +0x30) → helper `0x1b88980` (`0x2104274`).
3. **Cpp2IL** — `WorldManager.cs` (4.308 bytes, SHA `d3eb480d…`,
   verificado no `fetch_log.json`): classe `d__27` nas linhas 6–41 (3
   campos); `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` nas linhas 166–167;
   `<Instance>k__BackingField` +0x8 (linha 47); `Init()` linha 133;
   `PlayBackGroundMusic(bool)` linha 149.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 161 instr., 644 B, arestas, 25 calls | `flow-census/020010b4.json` + `.bin` | `9cfd3c01…` / `8f82b9b4…` |
| Desassembly MoveNext (esta rodada) | `020010b4/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/WorldManager.cs` | `d3eb480d…` |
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
(`get_IsEditor`, `op_Equality`, `LoadScene`, `UnloadSceneAsync`, `Init`,
`op_Implicit`, `PlayBackGroundMusic`) vêm dos `metadata_targets` do próprio
censo desta rodada.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (oito sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (singleton, objeto +0x30 do estado 2).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do singleton e do campo estático +0x30.
- **U12** — semântica de `Init` / `PlayBackGroundMusic`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O caminho editor sempre dá ao menos dois yields (estado 0 → 1 → 2 →
  término); o caminho não-editor dá um yield (estado 0 → 2 → término).
  Isso é contagem de transições medidas, não inferência de cena.
