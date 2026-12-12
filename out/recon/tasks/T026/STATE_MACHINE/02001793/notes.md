# Notas — T026/STATE_MACHINE/02001793 (filho 5/9 do sub-lote 9)

Máquina: `<InWaterRoutineCoroutine>d__40`, typedef 6033, token `0x02001793`,
dono `PWC.Level.Water.LevelWaterAreaItemHandler`. Base: fila revisão 1919, main
HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA
     `4c3b03f1528f79741579336e1612f42744b5e39158757f7b3c915a9e22037b25`
     (confere com a spec; 213.557 bytes; 970 instruções alcançáveis).
   - `movenext.bin` — SHA
     `37fd4b714a539bbd96c059f0cb38f1670b05befcd1fd6a7912d1677a419f499e`
     (confere com o SHA registrado no census; 4.084 bytes).
   - `owner.cs` (`PWC/Level/Water/LevelWaterAreaItemHandler.cs`) — SHA
     `ed01cf79638fe3c94ff90e00f11fc664ec03d0335127e381fd5f886f5078e527`
     (5.911 bytes).
2. **Desassembly independente de MoveNext** — o `.bin` (4.084 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `ddd117afe368bf53cec238ca973d4dd91a50a4b0d813a2d720e48bbe68bbd915`,
   29.899 bytes). Cruzamento com o censo: **970/970 endereços alcançáveis,
   156/156 calls por site, 146/146 taken edges idênticos** ao
   `census.json`. Janela `0x234f608..0x23505fc`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Reconciliação 1021 vs 970** — o desassembly linear dá 1021 instruções
   contra 970 do censo; a diferença de 51 words foi **totalmente
   reconciliada a partir dos bytes brutos do `.bin`** (verificada palavra
   por palavra, não inferida da prosa do censo):
   - 35 words de jump table de switch (`0x23503e0–0x2350418`: 15,
     `0x2350484–0x23504bc`: 15, `0x235052c–0x235053c`: 5; cada word
     `0x140000XX`, um `B`, imediatos decrescendo de 1 por entrada, alvos
     entre os três blocos finally `0x235041c`/`0x23504c0`/`0x2350540`);
   - 13 words do head do bloco finally em `0x23504c0–0x23504f0` (código
     real, alcançável só via jump table — o censo lista sua cauda a partir
     de `0x23504f4`);
   - 3 words mortas `mov x23, x0` (`0xaa0003f7`) em `0x235045c`,
     `0x2350504`, `0x235056c`, puladas por branches incondicionais.
   As 3 BLs extras do bloco finally-only (`0x23504d0`, `0x23504d8`,
   `0x23504ec`) e as 37 taken edges extras ficam exatamente nessas
   regiões. **Nenhum endereço, call ou edge do censo falta** no
   desassembly. Contagens de calls recontadas do desassembly linear (o censo lista 156; as 3 BLs do head finally-only somam 159), não
   copiadas de prosa: `0x1b886e8` ×31 (30 no prólogo + 1 na cauda do lerp),
   `0x1b88980` ×20 (bloco consecutivo `0x2350384..0x23503d0`, stride 4),
   `0x1b8885c` ×10, `0x29c0b1c` ×7, `0x3cc84a8` ×6, `0x23490a8`
   SyncWaterPosition ×5, `0x1b88694` ×5, `0x1b88978` ×5, `0x1b7ba44` ×4,
   BLR ×4, `0x23b5418` ×4, `0x3cd4584` ×3, `0x234d5e0` GetOutOfWater ×3;
   total 159.
4. **Tabela de transições T0–T12** construída sobre esse desassembly:
   - Prólogo com 30 BLs de init; despacho `cmp #2` / `cmp #1`.
   - Estado 0: `SyncWaterPosition()` uma vez, `Current=null`, `state=1`,
     `return true`.
   - Estado 1: captura de locais (`cachedIsInDeepWater` de `fcmp` de floats
     em `this+0x40/+0x44`, `lastFramePosition`, `rotation`,
     `lastDraggingTime=0`, `isCharacterOrToddler` por type-checks,
     `shouldSync=false`, `new List<CShape>` em `obstacles`), scan foreach
     de filhos (MoveNext/Current via BLR, `TryGetComponent`-shape,
     `op_Equality`, `GetSpriteLocalBounds`, `UpdateTransformDataIfNeeded`,
     `List.Add` inline), dispatch finally (`w23==0xb` → corpo; `w23==0` →
     corpo; outro → `return false`), cai no corpo por-frame **no mesmo
     MoveNext**.
   - Corpo por-frame (T5/T6): checagem multiplayer (`IsOwnedByOtherPlayer`),
     foreach de water-shape (`IsPointInsideShape` → `GetOutOfWater`
     terminal), `IsTouching`/bounds (`Bounds1D.Contains` ×2 →
     `GetOutOfWater` terminal), foreach de `obstacles`
     (`IsPointInsideShape` → `GetOutOfWater` terminal); gate de drag-sync
     de 1,0 s (`Time.time - lastDraggingTime` vs 1.0f, `b.pl` pula o sync;
     NaN cai no sync); update de rotação por euler (constantes 100.0f /
     −300.0f, literal `.rodata` em `0xb2fe20` não lido); root/swim/deep-water
     sync (`UpdateSwim`, `SyncWaterLine`); cauda: `Quaternion.Lerp` com
     fator `deltaTime * 10.0f`, `set_rotation`, `Current=null`, `state=2`,
     `return true`.
   - Estado 2: retoma direto no corpo por-frame (self-loop ilimitado — sem
     contador/timer no grafo). Todo `GetOutOfWater` é terminal
     (`return false`).
   - **Ressalva de escopo:** os predicados internos do scan e do corpo
     (U4-inner) foram fixados só em nível de **sequência de chamadas**,
     não branch a branch — o contrato certifica o esqueleto de estados, os
     yields, as escritas de campo e o inventário de calls, não uma prova
     semântica completa da lógica de água.
5. **Cpp2IL** — `LevelWaterAreaItemHandler.cs` (5.911 bytes, SHA
   `ed01cf79…`): classe `d__40` nas linhas 42–81, **10 campos** (linhas
   44–53: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20,
   `<cachedIsInDeepWater>5__2` 0x28, `<lastFramePosition>5__3` 0x2C,
   `<rotation>5__4` 0x34, `<lastDraggingTime>5__5` 0x44,
   `<isCharacterOrToddler>5__6` 0x48,
   `<shouldSyncWaterPositionForCharacter>5__7` 0x49, `<obstacles>5__8`
   0x50); factory `InWaterRoutineCoroutine()` com
   `[IteratorStateMachine(typeof(<InWaterRoutineCoroutine>d__40))]` nas
   linhas 140–141; `StartInWaterRoutine()`/`StopInWaterRoutine()` linhas
   189/191; backing field de `IsInWaterRoutineRunning` em 0x70 (linha 89).
6. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
7. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`):
   identidades do wrapper StartCoroutine/StopCoroutine citadas só como
   externos.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 970 instr., 4.084 B, arestas, 156 calls | `census.json` + `movenext.bin` | `4c3b03f1…` / `37fd4b71…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ddd117af…` (capstone 5.0.7) |
| 10 campos, offsets, factory + `[IteratorStateMachine]` | `owner.cs` | `ed01cf79…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (970 instr., 4.084 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `3eb4c173…` (medido nesta rodada; o notes do piloto cita o SHA pré-fix-up `f90b96c3…`) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado do piloto

Este filho **não tem contrato prévio de produtor**. Nada foi carregado
verbatim de outro filho: factory/ctor/Dispose/get_Current/Reset constam só
como declarações Cpp2IL, com `vaddr`/`token`/`method_definition_index` nulos
e corpos **não medidos** (U8). Em particular: Dispose **não** é afirmado
como um único `RET` e Reset **não** é afirmado como throw de
`NotSupportedException` nesta máquina. Os endereços de helper
`0x1b886e8`/`0x1b88694`/`0x1b8885c`/`0x1b88970`/`0x1b88980` recorrem nesta
janela e são referenciados, não assumidos. As contagens de calls (ex.: os 20
BLs `0x1b88980`, os 31 BLs `0x1b886e8`) foram **recontadas da lista do
censo**, não copiadas de prosa. As identidades dos floats em `this+0x40/
+0x44`, dos bools em `[_levelItem,#0x39]` e `[handler,#0x102]`, dos tipos
de componente no scan, dos alvos não resolvidos e do literal `.rodata`
`0xb2fe20` **não** foram nomeadas: só os sites, offsets e a sequência de
calls foram medidos (U4).

## Divergências encontradas

Nenhuma divergência de conteúdo: o censo bateu integralmente com o
desassembly (970/970, 156/156, 146/146); os campos/offsets Cpp2IL batem com
a identidade do censo; o registro da fila rev 1919 bate com a spec.
`divergences: []` no contrato. A única diferença aparente — 1021
instruções lineares vs 970 do censo — foi reconciliada e verificada nos
bytes brutos do `.bin` (35 words de jump table + 13 words do head do bloco
finally + 3 words mortas; ver item 3 acima e `flow_census_crosscheck` no
contrato). Nenhum endereço, call ou edge do censo falta no desassembly.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (falha de nulo). Mesmo endereço do U1 do
  piloto; aqui são **20 sites consecutivos** `0x2350384..0x23503d0`
  (recontados), entrados de ~20 sites `cbz` distintos nos três estados.
- **U2** — helper `0x1b8885c` (guarda `[x,#0xe0]==0`), 10 sites; o que o
  word `+0xe0` significa e se o helper lança/retorna.
- **U3** — semântica do scheduler Unity dos yields nulos e do loop
  por-frame ilimitado (frame de retomada, pausa/timescale, parada,
  destruição do host); o número total de frames é inteiramente
  host-driven.
- **U4** — corpos/efeitos de `SyncWaterPosition`, `GetOutOfWater`,
  `SyncWaterLine`, `UpdateSwim`; identidades dos floats base em
  `this+0x40/+0x44`, dos bools, dos tipos de componente no scan e dos
  alvos não resolvidos; o literal `.rodata` `0xb2fe20` e o quaternion
  alvo estático; os predicados internos do scan e do corpo (U4-inner:
  sequência de chamadas fixada, branch a branch não traçado).
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`); quais regiões os três blocos finally
  protegem.
- **U6** — internos dos helpers (`0x1b886e8` ×31, `0x1b88970`, `0x1b88694`,
  `0x1b88978`, `0x1b88860`/`0x1b7ba44`, `0x1b88d1c`, `0x1c4d150`,
  `0x1914dc0`).
- **U7** — `StopInWaterRoutine`, StopCoroutine, destruição do host,
  pausa/timescale e cancelamento — externos a esta máquina; se Dispose
  ou `StopInWaterRoutine` cancelam algo aqui é **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL (alocação do iterador, `<>1__state` inicial,
  store de `<>4__this`, se Dispose cancela ou Reset lança).
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — semântica exata do dispatch try/finally: qual região protegida
  mapeia para qual dos três blocos finally (`0x235041c`/`0x23504c0`/
  `0x2350540`) e o que acontece com `w23`/`x24` quando um callee lança
  no meio do loop.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- Dado o tamanho (970 instruções, 156 calls), o revisor deve re-checar em
  particular a **reconciliação da jump table** (1021 vs 970) e os **sites
  de escrita de campo do estado 1 / per-frame** (ver `review_gate` no
  contrato).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Esta é uma coroutine de **loop ilimitado por frame** (estado 2 self-loop):
  ela só termina por um caminho `GetOutOfWater` (`return false`) ou por
  parada externa — consequência direta do grafo medido, não observada em
  execução.
