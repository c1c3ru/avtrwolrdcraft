# Notas — T026/STATE_MACHINE/02000e75 (filho 17/20 do sub-lote 6)

Máquina: `<ThrowBeachBall>d__17`, typedef 3699, token `0x02000e75`,
dono `Game.Level.ContextualAnimation.LevelCAVollyballItemHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (2008 bytes, SHA `7ac4da431fe39751…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `0043e672c7e5080c…`).
   Cruzamento com o censo: **502/502 endereços
   alcançáveis, 76/76 calls, 61/61
   taken edges idênticos** ao `census.json` (SHA
   `3c3d05cc25c4e15d…`). Janela
   `0x205224c..0x2052a24`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T12**: T0/T1/T2/T10/T11/T12 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.eq` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 502/502 endereços, 76/76 calls, 61/61 taken edges, ZERO extras lineares.
- **T4 (estado 0)** — aloca `<>c__DisplayClass17_0`, `_passNumber++`, yield `WaitForSeconds(delay)` (parâmetro da factory, campo `+0x28`), `state=1`.
- **T5 (estado 1, parte 1)** — área via `0x24f0dbc` (U4); `_passNumber==1` → `GetAllOpponentCharacters`, senão `GetAllRelevantCharacters` + helpers + `Debug.Log`; área nula + praticando → `_targetCharacter=_currentCharacter` + literal `0xb2fc8c` (U10); lista vazia ou área nula sem praticar → `UpdateClosesCharacter`; sorteio + distância 2D.
- **T6 (estado 1, parte 2)** — alvo nulo → `_isThrowing=false`, `false`; receiver via `0x24f0700` (U4, 2×) + chamada virtual, `set_rotation`, `SetSortingOrder(100)`, `flightTime = (distância / _flightSpeed) * 1.5` e `arcFactor = distância * 3.0` (imediatos `fmov`, fixos), `src`, `dst` = posição do alvo + offset estático (U4).
- **T7 (estado 1, parte 3)** — `didOtherCatchingSucceeded = (Random.Next(0,20) < 19)`; `TryCancelTween`; `flightTime <= 1.0` → `flightTime := 1.0` e `arcFactor /= flightTime` antigo; `useUnderhand = (Random.Next(0,10) < 7)`; `dst.y += 1.5` (underhand) ou `1.0`; `dst.x ± 1.0` pelo byte `[target,#0x280]` (U4); `LeanTween.value(0, 1, flightTime)` + `onUpdate`/`onComplete`, `_throwTweenID = get_id()`, `false`.
- **T8/T9** — estado inválido → `false`; nulos → pad único `bl 0x1b88980` (U1).
3. **Cpp2IL** — `owner.cs` (3812 bytes, SHA `abdb5c69af26d8f1…`,
   re-verificado): d__17 class lines 48-67 (5 fields: <>1__state, <>2__current, <>4__this, delay +0x28, <>8__1 display class 17_0 +0x30); factory ThrowBeachBall(float delay) lines 127-128; display class 17_0 lines 6-15 (src +0x10, dst +0x18, arcFactor +0x20, <>4__this +0x28, useUnderhand +0x30, flightTime +0x34, didOtherCatchAnimation +0x38, didOtherCatchingSucceeded +0x39; lambdas b__0/b__1); display classes 17_1 (friendly +0x10) and 17_2 (opponent +0x10) are used by other methods/lambdas, NOT allocated by MoveNext; owner fields _flightSpeed +0x88 (L88), _currentCharacter +0x90 (L89), _targetCharacter +0x98 (L90), _throwTweenID +0xa0 (L91), _isThrowing +0xa4 (L92), _isPracticing +0xa5 (L93), _passNumber +0xa8 (L94), _random +0xb0 (L95)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 502 instr., 2008 B, arestas, calls | `census.json` + `move-next.bin` | `3c3d05cc25c4e15d…` / `7ac4da431fe39751…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `0043e672c7e5080c…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `abdb5c69af26d8f1…` |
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
- **U4** — chamadas `0x24f0dbc`/`0x24f0700`, virtuais em `_random` e no receiver, helpers de lista, fonte do quaternion, offset estático de `dst`, byte `[target,#0x280]`, retorno de `UpdateClosesCharacter`, mapeamento delegate→lambda.
- **U10** — literal `.rodata` `0xb2fc8c` (distância praticando).
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U12: nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 502/502, 76/76 e 61/61, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 29 das 76 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier, o pad de nulo, 3 chamadas virtuais em `_random`, 1 virtual no receiver, `0x24f0dbc`/`0x24f0700`, helpers de lista, indexer e ctor de delegate.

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
