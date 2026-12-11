# Notas — T026/STATE_MACHINE/02000c29 (filho 12/20 do sub-lote 6)

Máquina: `<ThrowBeachBall>d__9`, typedef 3111, token `0x02000c29`,
dono `Game.Level.ContextualAnimation.LevelCABeachBallItemHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (1776 bytes, SHA `72484f3b9a6d8afa…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `9cb300761f445338…`).
   Cruzamento com o censo: **433/433 endereços
   alcançáveis, 78/78 calls, 47/47
   taken edges idênticos** ao `census.json` (SHA
   `ec29dddb954d76bc…`). Janela
   `0x1f717a4..0x1f71e94`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 11
   (calls lineares extras: 0).
2. **Tabela de transições T0–T10**: T0/T1/T2/T8/T9/T10 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.eq` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 433/433 endereços, 78/78 calls, 47/47 taken edges.
- **T4 (estado 0)** — aloca `<>c__DisplayClass9_0`, guarda `<>4__this` em `display+0x28`, yield `WaitForSeconds(0.5f)` (`fmov` imediato, fixo), `state=1`.
- **T5 (estado 1)** — limpa `_closestCharacter`; scan de personagens (enumerador `0x2cf12b4`, loop head `0x29c0b20`): pula o `_currentCharacter` (id `#0x3c8`), distância 2D vs melhor (inicial literal `0xb2fc8c`, valor desconhecido, U10); sem item → `_isThrowing=false`, `false`; com item → virtual call (slot `+0x508`), `set_rotation`, `SetSortingOrder(100)`, preenche `display` (src, arcFactor=2×best, flightTime=best/_flightSpeed, dst+offset, `didOtherCatchAnimation=false`, `didOtherCatchingSucceeded=(random<7)`), `TryCancelTween`, `LeanTween.value` + onUpdate/onComplete, `_throwTweenID=get_id()`, `false`.
- **T6/T7** — estado inválido → `false`; nulos → 6 pads `bl 0x1b88980` (U1).
- 25 das 78 calls têm alvo de metadados no censo (get_transform, get_position, SetSortingOrder, GetRandomNumberInRange, TryCancelTween, LeanTween.value, LTDescr, op_Equality, ctors); 10 stubs `b 0x1f71e20` lineares extras + rotina compartilhada sem branch medido (U5).
3. **Cpp2IL** — `owner.cs` (2679 bytes, SHA `c535213983de4e5d…`,
   re-verificado): d__9 class lines 25-61 (4 fields: <>1__state, <>2__current, <>4__this, <>8__1 display class +0x28); factory ThrowBeachBall lines 85-86; display class <>c__DisplayClass9_0 lines 6-20 (src +0x10, dst +0x18, arcFactor +0x20, <>4__this +0x28, flightTime +0x30, didOtherCatchAnimation +0x34, didOtherCatchingSucceeded +0x35; lambdas b__0 L18, b__1 L20); owner fields _flightSpeed (L64, +0x88), _currentCharacter (L65, +0x90), _closestCharacter (L66, +0x98), _throwTweenID (L67, +0xA0), _isThrowing (L68, +0xA4)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 433 instr., 1776 B, arestas, calls | `census.json` + `move-next.bin` | `ec29dddb954d76bc…` / `72484f3b9a6d8afa…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `9cb300761f445338…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `c535213983de4e5d…` |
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

- **U1** — helper `0x1b88980` (6 pads de nulo).
- **U2** — `Reset` não medido.
- **U4** — identidades das calls `0x2cf12b4`, `0x29c0b20`, `0x24f0700`, `0x2881704`, `0x29c0b1c`, virtual call `+0x508`, tipo-fonte do enumerador, mapeamento de `LeanTween.value`.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção/rotina compartilhada, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- **U10** — valor do literal `0xb2fc8c` (distância inicial do scan).

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 433/433, 78/78 e 47/47. Observação de estrutura: este filho usa dispatch cmp/branch (não jump table) e tem 25 calls com alvo de metadados — o mais identificado do sub-lote até aqui. A cauda tem 10 stubs `b 0x1f71e20` lineares extras + rotina compartilhada (U5).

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
