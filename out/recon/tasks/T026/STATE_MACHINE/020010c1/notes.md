# Notas — T026/STATE_MACHINE/020010c1 (filho 13/20 do sub-lote 7)

Máquina: `<Start>d__6`, typedef 4287, token `0x020010c1`,
dono `PWC.World.Buildings.WorldBuildingRetroHuntNewBadge`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1.320
   bytes, SHA `17a8b64cb4b9786bb335346455eb3ac8b5164b373d838f2474bef2d61d09f03a`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **320/320 endereços alcançáveis, 56/56 calls,
   47/47 taken edges idênticos** ao `flow-census/020010c1.json` (SHA
   `e101ec3e10554f988ded87f1ae1001fe60cea318c87b9e365cca6a0ce05643cd`).
   A decodificação linear produziu **10 instruções extras não alcançáveis**
   (9 `b #0x2106018` consecutivos em `0x2105ff4–0x2106014` + `0x210605c`),
   sem nenhuma aresta do censo entrando ou saindo delas — exclusão
   confirmada, não contradição. Janela `0x2105b64..0x210608c`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
2. **Tabela de transições T0–T14** construída sobre esse desassembly:
   - Entrada: struct do enumerador em `sp+0x20` zerada antes do despacho.
     Despacho: `cmp #1`, `b.eq` estado 1 (`0x2105c7c`), `cbnz` → `false`.
   - Estado 0: `state=-1`; `_view.SetActive(false)` (`0x2105c74`);
     estado 1 pula o hide. Ambos: `IsDataReady` (`0x2105c88`); falso →
     yield null, estado 1.
   - Pronto: cadeia GOT (slot #0xa18) → string guid em `+0x38`;
     `String.IsNullOrEmpty` (`0x2105cdc`) verdadeiro → `false`;
     `GetDismissedKey(this, guid)` (`0x2105cf0`) + `PlayerPrefs.HasKey`
     (`0x2105cf8`) verdadeiro → `false`.
   - `_serverHunts` estático (GOT #0xb80, +0x0) carregado
     preguiçosamente via helper `0x25d6358` (dois type args GOT
     #0xa10/#0xa08) quando nulo ou vazio; scan por elemento cuja string
     `+0x18` == guid (`String.op_Equality`, `0x2105d98`); sem match →
     `false` (`op_Equality` nulo em `0x2105dd8`).
   - Hunt encontrado: objeto `+0x38` nulo ou `[+0x38,#0x18]` nulo →
     `false`. Delegate via helper `0x2b56bc4` (method ptr [GOT #0xb70]);
     enumerador via `0x2cf12b4` (sp+8, copiado para sp+0x20) e
     `0x29c0b20` (MoveNext); cada elemento precisa de int `+0x48` ==
     `this._buildingType` e predicado `0x2b571c8` (delegate, int `+0x4c`)
     verdadeiro — senão, fallback no int[] `+0x50` com o mesmo predicado
     (`0x2105f50-0x2105f88`).
   - Match: `_activeHuntGuid = guid` (write barrier), `_view.SetActive(true)`,
     `_trackedBuilding = elemento` (write barrier), delegate via
     `0x2889330` (method ptr [GOT #0xb60]) e
     `WorldBuilding.add_OnClickBuildingAction(this, delegate)`
     (`0x2105f2c`); dispose do enumerador (`0x29c0b1c`) e `false`.
   - Região de tail handler `0x2106018..0x2106088`: alcançável só por
     fall-through dos helpers de null/bounds (`0x2105fd0-0x2105fec`) até
     `0x2105ff0` — o único stub `b #0x2106018` alcançável — cuja aresta
     taken chega a `0x2106018`; os 9 stubs `b #0x2106018` em
     `0x2105ff4–0x2106014` são inalcançáveis e não fazem parte da rota;
     semântica de disparo desconhecida (U13).
   - Nulos/bounds → cadeia de helpers `0x2105fd0-0x2105fec`
     (`0x1b88980`/`0x1b88988`).
3. **Cpp2IL** — `WorldBuildingRetroHuntNewBadge.cs` (2.001 bytes, SHA
   `74a93156…`, verificado no `fetch_log.json`): classe `d__6` nas linhas
   6–41 (3 campos); `get_Current` Length 8 (linhas 15 e 21); `Start()`
   com `[IteratorStateMachine]` nas linhas 64–65; `_serverHunts`
   estático +0x0 (linha 44), `_buildingType` +0x20 (linha 46),
   `_trackedBuilding` +0x30 (linha 49), `_activeHuntGuid` +0x38
   (linha 50); `GetDismissedKey(string)` linha 56.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 320 instr. (censo), 1.320 B, arestas, 56 calls | `flow-census/020010c1.json` + `.bin` | `e101ec3e…` / `17a8b64c…` |
| Desassembly MoveNext (esta rodada) | `020010c1/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/Buildings/WorldBuildingRetroHuntNewBadge.cs` | `74a93156…` |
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
(`SetActive`, `IsDataReady`, `IsNullOrEmpty`, `GetDismissedKey`,
`HasKey`, `op_Equality` ×2, `add_OnClickBuildingAction`) vêm dos
`metadata_targets` do próprio censo desta rodada; os helpers
`0x25d6358`/`0x2b56bc4`/`0x2889330`/`0x2cf12b4`/`0x29c0b20`/`0x29c0b1c`/
`0x2b571c8` e os do tail handler não têm metadados e são registrados como
não resolvidos (U12/U13).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U14)

- **U1** — helper `0x1b88980` (nulos) e `0x1b88988` (bounds).
- **U2** — helper `0x1b8885c` (dois sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (config, layout de HuntData).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `IsDataReady`.
- **U11** — identidade do objeto de config e significado do guid `+0x38`.
- **U12** — helpers de load/delegate/enumerador/predicado.
- **U13** — semântica do tail handler `0x2106018..0x2106088`.
- **U14** — semântica dos campos de HuntData (+0x18/+0x38/+0x48/+0x4c/+0x50).

## Divergências encontradas

**Tail handler com semântica desconhecida + 10 instruções extras não
alcançáveis.** A região `0x2106018..0x2106088` é alcançável pelo censo só
via fall-through da cadeia de helpers até `0x2105ff0` — o único stub
`b #0x2106018` alcançável — cuja aresta taken chega a `0x2106018`;
os 9 stubs `b #0x2106018` (`0x2105ff4–0x2106014`) e `0x210605c` são
decodificação linear extra, sem aresta do censo, e não fazem parte da rota. O contrato modela o fluxo normal e a cadeia de helpers,
mas NÃO certifica o que acontece numa falha de null/bounds.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- A busca recomeça do zero a cada resume (o scan é single-pass por
  `MoveNext`); o `_serverHunts` carregado fica cacheado no estático.
