# Notas — T026/STATE_MACHINE/02000e70 (filho 16/20 do sub-lote 6)

Máquina: `<ThrowDogBall>d__12`, typedef 3694, token `0x02000e70`,
dono `Game.Level.ContextualAnimation.LevelCATennisBallWithDogItemHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (928 bytes, SHA `2019051c42a0f625…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `6a6f718c9fa844de…`).
   Cruzamento com o censo: **232/232 endereços
   alcançáveis, 38/38 calls, 22/22
   taken edges idênticos** ao `census.json` (SHA
   `221cad356dc11c09…`). Janela
   `0x2050518..0x20508b8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T9**: T0/T1/T2/T7/T8/T9 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cbnz` único — qualquer estado != 0 retorna `false`; só existe o estado 0; censo 232/232 endereços, 38/38 calls, 22/22 taken edges, ZERO extras lineares.
- **T4 (estado 0, único)** — aloca `<>c__DisplayClass12_0` (só em registrador — a máquina NÃO tem campo `<>8__1`), `ReturnToIdleAnimation(_closestDog)`, chamada virtual em `[owner,#0x80]` (U4), `set_rotation`, `SetSortingOrder(100)`, `flightTime = (1/_dogThrowFlightSpeed) * _minDistanceToDog`, `dogArcFactor = 2*_minDistanceToDog`, `src` = posição do dono, `dst` = posição do cão + offset estático (U4), `TryCancelTween`, `LeanTween.value(0, 1, flightTime)` + `onUpdate`/`onComplete`, `_throwTweenID = get_id()`, `false`.
- **T5 (saída precoce)** — cão nulo (`op_Equality`) ou `_dogThrowFlightSpeed <= 0` → `_isThrowing=false`, `false`. `_canThrowToDog` (+0xe0) NUNCA é lido nesta janela.
- **T6** — nulos → pad único `bl 0x1b88980` (U1). Cão nulo NÃO vai ao pad: vai à saída precoce (T5).
- **Sem yield**: esta máquina nunca escreve `Current` com objeto de yield e nunca retorna `true` — completa na primeira chamada de `MoveNext`.
3. **Cpp2IL** — `owner.cs` (2983 bytes, SHA `333e2096e1cf0153…`,
   re-verificado): d__12 class lines 24-59 (only 3 fields: <>1__state, <>2__current, <>4__this — NO <>8__1 display-class field; the 12_0 display class lives only in register x19 during the single MoveNext call); factory ThrowDogBall() lines 97-98; display class 12_0 lines 6-13 (src +0x10, dst +0x18, dogArcFactor +0x20, <>4__this +0x28, flightTime +0x30, caught +0x34; lambdas b__0/b__1); owner fields _canThrowToDog +0xe0 (L65, NOT read in this window), _dogThrowFlightSpeed +0xe4 (L67), _catchOffset +0xe8 (L69), _closestDog +0xf0 (L70), _minDistanceToDog +0xf8 (L71); inherited from LevelCATennisballItemHandler: _flightSpeed +0x88, _currentCharacter +0xb8, _targetCharacter +0xc0, _throwTweenID +0xc8, _isThrowing +0xcc, _passNumber +0xd0, _random +0xd8; the [owner,#0x80] object is a BASE-class field (LevelCAItemHandlerBase), not declared in this owner.cs — its identity is NOT measured (U4)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 232 instr., 928 B, arestas, calls | `census.json` + `move-next.bin` | `221cad356dc11c09…` / `2019051c42a0f625…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6a6f718c9fa844de…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `333e2096e1cf0153…` |
| Wrappers Start/Stop (externo) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` na main (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helper fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — helper `0x1b88980` (pad único compartilhado).
- **U2** — `Reset` não medido.
- **U4** — chamada virtual em `[owner,#0x80]`, fonte do quaternion, offset estático de `dst`, mapeamento delegate→lambda (b__0/b__1).
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 232/232, 38/38 e 22/22, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 18 das 38 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier, o pad de nulo, 1 chamada virtual em `[owner,#0x80]` e o ctor de delegate. Diferença estrutural em relação aos irmãos: máquina de UM estado só, sem yield — o `ThrowDogBall` completa na primeira chamada de `MoveNext`.

## Ressalvas para a revisão

- Factory/ctor/Dispose/Current/Reset **não foram medidos** nesta rodada —
  as linhas T0/T1/T2/T7/T8/T9 registram isso explicitamente em vez de
  importar SHAs de outros filhos (os corpos idênticos do piloto não foram
  assumidos aqui).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary`). Além disso, a certificação final depende de
  T024/T025 (U9).
- O done deste filho depende de revisão independente (fila:
  `attempts=[]`, `review=null`).
