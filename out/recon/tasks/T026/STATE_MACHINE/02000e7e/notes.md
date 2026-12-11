# Notas — T026/STATE_MACHINE/02000e7e (filho 18/20 do sub-lote 6)

Máquina: `<Start>d__5`, typedef 3708, token `0x02000e7e`,
dono `Game.Home.GameAchievementsButton`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (500 bytes, SHA `bf8437e994260f01…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `84b0dcb0a876fb47…`).
   Cruzamento com o censo: **125/125 endereços
   alcançáveis, 16/16 calls, 23/23
   taken edges idênticos** ao `census.json` (SHA
   `f7b165395f7e4ff5…`). Janela
   `0x2056adc..0x2056cd0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T13**: T0/T1/T2/T11/T12/T13 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.eq` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 125/125 endereços, 16/16 calls, 23/23 taken edges, ZERO extras lineares.
- **T4 (estado 0)** — `SetActive(_graphic, false)` + `SetInteractable(false)`, cai na cauda compartilhada na MESMA chamada (sem yield).
- **T5 (cauda, não pronto)** — `IsDataReady() == false` → yield `null`, `state=1`, `true` — polling por frame, sem espera de tempo.
- **T6 (cauda, string vazia)** — `IsNullOrEmpty` da string remota → `false` (botão segue oculto/desabilitado).
- **T7 (cauda, hunt encontrado)** — carrega `_serverHunts` via `0x25d6358` (U4) se nulo/vazio; loop por `op_Inequality` do campo `+0x18` vs string remota; match → `_targetHunt`, `_targetLevel = [elemento,#0x40]`, `SetActive(true)`, `SetInteractable(true)`, `false`.
- **T8/T9/T10** — sem match ou lista vazia → `false`; estado inválido → `false`; nulos → pad `bl 0x1b88980` (U1), índice fora do range → pad `bl 0x1b88988` (U6).
3. **Cpp2IL** — `owner.cs` (1708 bytes, SHA `87a60d2cf1ac668f…`,
   re-verificado): d__5 class lines 6-41 (only 3 fields: <>1__state, <>2__current, <>4__this — NO display-class field); factory Start() lines 58-59; owner fields _graphic +0x20 (L45), _serverHunts +0x28 (L46), _targetHunt +0x30 (L47), _targetLevel +0x38 (L48); const SERVER_HUNT_DATA_RESOURCES_PATH = "Achievements/SeverDependentHunts" (L43) — its use as an argument is NOT observed in this window
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 125 instr., 500 B, arestas, calls | `census.json` + `move-next.bin` | `f7b165395f7e4ff5…` / `bf8437e994260f01…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `84b0dcb0a876fb47…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `87a60d2cf1ac668f…` |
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

- **U1** — helper `0x1b88980` (pad de nulo).
- **U2** — `Reset` não medido.
- **U4** — identidade da string remota, do loader `0x25d6358` e dos campos `HuntData +0x18`/`+0x40`.
- **U6** — helpers de runtime, incluindo o pad de bounds `0x1b88988`.
- **U3/U5/U7/U8/U9/U11** — scheduler, regiões de exceção, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 125/125, 16/16 e 23/23, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 7 das 16 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier, o pad de nulo, o pad de bounds e o loader `0x25d6358`. Diferença estrutural: máquina de polling — o único yield é `null` (sem `WaitForSeconds`), e os estados 0 e 1 compartilham a mesma cauda.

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
