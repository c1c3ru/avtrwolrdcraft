# Notas — T026/STATE_MACHINE/02000e6d (filho 15/20 do sub-lote 6)

Máquina: `<LobTennisBall>d__35`, typedef 3691, token `0x02000e6d`,
dono `Game.Level.ContextualAnimation.LevelCATennisballItemHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (1756 bytes, SHA `179a0d998bf22838…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `3c6e55d8dc8839a9…`).
   Cruzamento com o censo: **439/439 endereços
   alcançáveis, 70/70 calls, 58/58
   taken edges idênticos** ao `census.json` (SHA
   `2d296634eccbc09b…`). Janela
   `0x204f364..0x204fa40`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T13**: T0/T1/T2/T11/T12/T13 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.eq` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 439/439 endereços, 70/70 calls, 58/58 taken edges, ZERO extras lineares.
- **T4 (estado 0)** — aloca `<>c__DisplayClass35_0`, `hasOpponent=false`, `_passNumber++`, yield `WaitForSeconds(delay)` (parâmetro da factory, campo `+0x28`), `state=1`.
- **T5 (estado 1, parte 1)** — `_targetCharacter=null`, `GetCourtArea`; área nula → praticando: `_targetCharacter=_currentCharacter` + distância literal `0xb2fc8c` (U10); senão `UpdateClosesCharacter`; lista de oponentes não vazia → sorteio via `_random` (slot `+0x198`, U4) + distância 2D.
- **T6 (estado 1, parte 2)** — chamada virtual em `[owner,#0x80]` (U4), `set_rotation`, `SetSortingOrder(100)`, `flightTime = min(distância / _flightSpeed, literal 0xb30018)` (U10), `src` = posição do dono.
- **T7 (estado 1, parte 3)** — área nula → T8; senão sorteio de hit point → `dst`, `didOtherCatchAnimation=false`, `didOtherCatchingSucceeded = (Random.Next(0,10) < 9 - _passNumber)` se `canGameEnd` senão `true`; `TryCancelTween`, `LeanTween.value(0, 1, flightTime)` + `onUpdate`/`onComplete`, `_throwTweenID = get_id()`, `false`.
- **T8/T9/T10** — fallback `PerformBasicDrop` + `_isThrowing=false`; estado inválido → `false`; nulos → pad único `bl 0x1b88980` (U1).
3. **Cpp2IL** — `owner.cs` (6296 bytes, SHA `46f83d64f05bbc55…`,
   re-verificado): d__35 class lines 70-107 (5 fields: <>1__state, <>2__current, <>4__this, delay +0x28, <>8__1 display class 35_0 +0x30); factory LobTennisBall(float delay) lines 180-181; public void LobTennisBall() line 183; display class 35_0 lines 6-17 (src +0x10, dst +0x18, <>4__this +0x20, hasOpponent +0x28, tennisCourtArea +0x30, flightTime +0x38, didOtherCatchAnimation +0x3c, didOtherCatchingSucceeded +0x3d, <>9__3 Action<Single> +0x40, <>9__4 Action +0x48; lambdas b__0/b__1/b__3/b__4/b__6, local function g__PlayerReaction|2); display classes 35_1 (useBackhand +0x10, locals1 +0x18), 37_0/37_1 are used by other methods/lambdas, NOT allocated by MoveNext; owner fields _flightSpeed +0x88 (L115), arcFactor +0x8c, forehandTime +0x90, backhandTime +0x94, backhandChance +0x98, canGameEnd +0x9c (L125), _soundPlayer +0xa0, _particleSystem +0xa8, _particleSpawnLogic +0xb0, _requiredCourtType +0xb4, _currentCharacter +0xb8 (L134), _targetCharacter +0xc0 (L135), _throwTweenID +0xc8 (L136), _isThrowing +0xcc (L137), _isPracticing +0xcd (L138), _passNumber +0xd0 (L139), _random +0xd8 (L140); the [owner,#0x80] object is a BASE-class field (LevelCAItemHandlerBase), not declared in this owner.cs — its identity is NOT measured (U4)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 439 instr., 1756 B, arestas, calls | `census.json` + `move-next.bin` | `2d296634eccbc09b…` / `179a0d998bf22838…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `3c6e55d8dc8839a9…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `46f83d64f05bbc55…` |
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
- **U4** — chamadas virtuais em `_random` e `[owner,#0x80]`, indexer `0x2cf044c`, fonte do quaternion, retorno de `UpdateClosesCharacter`, mapeamento delegate→lambda, string do `LogError`.
- **U10** — literais `.rodata` `0xb2fc8c` (distância praticando) e `0xb30018` (teto de `flightTime`).
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U12: nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 439/439, 70/70 e 58/58, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 28 das 70 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier, o pad de nulo, 3 chamadas virtuais em `_random`, 1 virtual em `[owner,#0x80]`, 2 indexers de lista e o ctor de delegate.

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
