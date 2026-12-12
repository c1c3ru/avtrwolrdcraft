# Notas — T026/STATE_MACHINE/02000e86 (filho 2/20 do sub-lote 7)

Máquina: `<Start>d__2`, typedef 3716, token `0x02000e86`,
dono `Game.Home.HomeNewClothesDropBadge`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (384 bytes,
   SHA `1d22d68994af95b5948acd047f6b6b10099525d3f3f75dadf6ed85f881ce2de4`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **96/96 endereços alcançáveis, 11/11 calls,
   16/16 taken edges idênticos** ao `flow-census/02000e86.json` (SHA
   `9574afae2763b2560ec731b0ba64dd724d5b2d518975dd8bd13a732ae47ba247`).
   Janela `0x20577ac..0x205792c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho em três estados: `cmp #2` → estado 2 (`0x2057884`), `cmp #1`
     → estado 1 (`0x2057818`), `cbnz` → `false` (outros estados).
   - Estado 0: `state=-1`; `get_IsEditor` (`0x205780c`); não-editor →
     `tryCounter = 0` e entra no laço de server-time.
   - Editor (estado 0 ou 1): mesmo null-check GOT de `02000e84`;
     nulo → yield null, estado 1; não-nulo → `tryCounter = 0` e laço.
     Estado 1 **não** repete `IsEditor`.
   - Laço (estado 2): `tryCounter += 1` **antes** da chamada;
     `TryGetServerTime(receiver, &this._currentTime, 0)` em `0x20578dc`;
     sucesso → `Init()` (`0x2057914`); falha com `tryCounter >= 100`
     (`b.ge 0x20578ec`, checado **depois** da chamada) → `Init()`; senão
     yield null, estado 2.
   - `<>4__this` nulo (`0x20578b8`) ou receiver nulo (`0x20578d0`) →
     helper `0x1b88980` (`0x2057928`).
3. **Cpp2IL** — `HomeNewClothesDropBadge.cs` (1.419 bytes, SHA verificado
   no `fetch_log.json`): classe `d__2` nas linhas 6–42 (4 campos, incl.
   `<tryCounter>5__2` em 0x28); `get_Current` Length 8 (linhas 16 e 22);
   `Start()` com `[IteratorStateMachine]` na linha 52; `_currentTime`
   (owner, offset 0x28) na linha 46.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## Contagem que importa (recontada, não copiada)

O laço de server-time tem **no máximo 101 chamadas** a `TryGetServerTime`
e **no máximo 100 yields**: a primeira tentativa roda com `tryCounter=0`
(sem incremento na entrada por T1/T3); cada retomada em estado 2 incrementa
**antes** da chamada, então as chamadas acontecem com `tryCounter`
0,1,...,100; a checagem `>= 100` roda **depois** da chamada, então a 101ª
chamada acontece e sua falha vai para `Init()`; yields só para
`tryCounter` 0..99.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 96 instr., 384 B, arestas, 11 calls | `flow-census/02000e86.json` + `.bin` | `9574afae…` / `1d22d689…` |
| Desassembly MoveNext (esta rodada) | `02000e86/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/Game/Home/HomeNewClothesDropBadge.cs` | ver `fetch_log.json` |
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
máquina, construído nesta rodada. A semelhança com `02000e84` (null-check)
e com `020010ce` (laço de server-time com cap 100) foi observada por
medição própria, não assumida — cada site foi re-medido neste desassembly
(inclusive a ordem incremento → chamada → checagem do cap).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (this/receiver nulo no laço).
- **U2** — helper `0x1b8885c` (`[x0,#0xe0]==0`).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (objeto comparado; receiver de `TryGetServerTime`).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — receiver e semântica exata de `TryGetServerTime`.
- **U12** — efeitos de `HomeNewClothesDropBadge.Init()`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O cap de 100 tentativas limita tentativas, não tempo de parede: cada yield
  é um frame, e a duração real depende do scheduler (U4).
