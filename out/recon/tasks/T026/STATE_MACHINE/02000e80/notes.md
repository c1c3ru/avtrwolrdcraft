# Notas — T026/STATE_MACHINE/02000e80 (filho 19/20 do sub-lote 6)

Máquina: `<Start>d__4`, typedef 3710, token `0x02000e80`,
dono `Game.Home.HomeClothesWidget`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (384 bytes, SHA `51b2b8ed0a7d7fca…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `e4a314abad8b3cb5…`).
   Cruzamento com o censo: **96/96 endereços
   alcançáveis, 11/11 calls, 16/16
   taken edges idênticos** ao `census.json` (SHA
   `dd42073ad25fcbf4…`). Janela
   `0x2056f10..0x2057090`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T11**: T0/T1/T2/T9/T10/T11 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #2` → estado 2, `cmp #1` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 96/96 endereços, 11/11 calls, 16/16 taken edges, ZERO extras lineares.
- **T4 (estado 0)** — `get_IsEditor()`: editor → checagem do singleton (T5); fora do editor → `tryCounter=0` e cauda de server-time (T6), na mesma chamada.
- **T5 (estado 1 / caminho editor)** — singleton nulo (`op_Equality`) → yield `null`, `state=1`, `true`; presente → `tryCounter=0` e cauda (T6).
- **T6 (estado 2 / cauda)** — `tryCounter++`; `TryGetServerTime(&owner._currentTime)`; sucesso ou `tryCounter >= 100` → `Init(owner)`, `false`; falha com `tryCounter < 100` → yield `null`, `state=2`, `true`. No máximo 101 tentativas (1 inicial + 100 retries).
- **T7/T8** — estado inválido → `false`; nulos → pad único `bl 0x1b88980` (U1). Singleton nulo NÃO vai ao pad: yield `null` (T5).
3. **Cpp2IL** — `owner.cs` (1548 bytes, SHA `51740a2ec214d1ee…`,
   re-verificado): d__4 class lines 6-26 (4 fields: <>1__state, <>2__current, <>4__this, <tryCounter>5__2 +0x28); factory Start() lines 57-58; owner fields _view +0x20 (L45), _icon +0x28 (L47), _currentTime +0x30 (L48, long), _levelType +0x38 (L49)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 96 instr., 384 B, arestas, calls | `census.json` + `move-next.bin` | `dd42073ad25fcbf4…` / `51b2b8ed0a7d7fca…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `e4a314abad8b3cb5…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `51740a2ec214d1ee…` |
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
- **U4** — identidade do singleton e da fonte de tempo de `TryGetServerTime`.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 96/96, 11/11 e 16/16, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 4 das 11 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier e o pad de nulo. Diferença estrutural: primeira máquina de TRÊS estados do sub-lote, com dois loops de polling por `null` (singleton e server-time com teto de 100 tentativas).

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
