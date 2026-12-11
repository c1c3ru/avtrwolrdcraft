# Notas — T026/STATE_MACHINE/02000e11 (filho 14/20 do sub-lote 6)

Máquina: `<WaitForReaction>d__14`, typedef 3599, token `0x02000e11`,
dono `Game.Level.ContextualAnimation.LevelCAWaterCannonDropAreaHandlerBase`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (1440 bytes, SHA `f65a121033dfe7ca…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `5d6596197c0607be…`).
   Cruzamento com o censo: **360/360 endereços
   alcançáveis, 56/56 calls, 43/43
   taken edges idênticos** ao `census.json` (SHA
   `7a87af8ddd6eec8f…`). Janela
   `0x2029e04..0x202a3a4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T11**: T0/T1/T2/T9/T10/T11 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.eq` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 360/360 endereços, 56/56 calls, 43/43 taken edges, ZERO extras lineares.
- **T4 (estado 0)** — aloca `<>c__DisplayClass14_0`, guarda `<>4__this` em `14_0+0x10`, yield `WaitForSeconds(3.5f)` (`fmov` imediato, fixo), `state=1`.
- **T5 (estado 1, caminho principal)** — `GetSingleLevelItem(_otherWaterCannonDropArea)`; item nulo → `false`; aloca `14_1`, guarda toddler (ou nulo) via checks de interface; TrackEntry atual via `get_AnimationState` + `GetCurrent(0)`; grava `previousAnimationName` (14_0) e `loop` (14_1); dispatch em `_currentPlayAnimationName` (3 slots de string, valores não medidos, U4) → `SetAnimation` + `add_Complete` (delegate 14_1), `false`.
- **T6 (estado 1, caminho alternativo)** — item casa o tipo da interface (`b.eq`): `get_AnimationName` de `[item,#0x350]`; == slot `+0x170` → `false`; senão grava `previousAnimationName` e dispatch em `_currentPlayAnimationName` → `PlayAnimationAndReturnToPrevious` + `add_Complete` (delegate 14_0), `false`.
- **T7/T8** — estado inválido → `false`; nulos → pad único compartilhado `bl 0x1b88980` (U1).
3. **Cpp2IL** — `owner.cs` (5332 bytes, SHA `74bbf40b4b816aae…`,
   re-verificado): d__14 class lines 98-135 (4 fields: <>1__state, <>2__current, <>4__this, <>8__1 display class 14_0 +0x28); factory WaitForReaction lines 174-175; display class 14_0 lines 29-41 (<>4__this +0x10, previousAnimationName +0x18; lambdas b__0/b__1); display class 14_1 lines 43-56 (<toddler>5__2 +0x10, loop +0x18, CS$<>8__locals2 (14_0) +0x20; lambdas b__2/b__3); owner fields _otherWaterCannonDropArea (L142, +0x88), _currentPlayAnimationName (L148, +0xA0); owner string constants DUCK='CA/Water_Cannon/Duck', HUPPY_ACCIDENT_FACE, HUPPY_ACCIDENT_CHEST (L137-139)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 360 instr., 1440 B, arestas, calls | `census.json` + `move-next.bin` | `7a87af8ddd6eec8f…` / `f65a121033dfe7ca…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `5d6596197c0607be…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `74bbf40b4b816aae…` |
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
- **U4** — valores das strings nos slots GOT, mapeamento delegate→lambda (b__0–b__3), campos `[toddler,#0x348]`, `[item,#0x350]`, `[item,#0x390]`, TrackEntry `+0x10`/`+0x6c`, tipos das interfaces.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` de duração e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 360/360, 56/56 e 43/43, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 23 das 56 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier e o pad de nulo.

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
