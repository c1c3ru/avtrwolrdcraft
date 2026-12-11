# Notas — T026/STATE_MACHINE/02000d66 (filho 4/20 do sub-lote 6)

Máquina: `<FallCoroutine>d__17`, typedef 3428, token `0x02000d66`,
dono `Game.Level.ContextualAnimation.LevelCASnowboardDropAreaHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (220 bytes, SHA `8f8a857646db94fb…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `5a760dcca6fd83cf…`).
   Cruzamento com o censo: **55/55 endereços
   alcançáveis, 7/7 calls, 9/9
   taken edges idênticos** ao `census.json` (SHA
   `4d31060c509c1075…`). Janela
   `0x1fef6a0..0x1fef77c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T9**: T0/T1/T2/T7/T8/T9 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
   - Despacho: `ldr state` em `0x1fef6cc`, `cmp #1`, `b.eq 0x1fef73c`
     (estado 1), `cbnz -> 0x1fef764` (qualquer outro estado → `false`,
     via `w20=0`).
   - Estado 0: `state=-1` em `0x1fef6e4`; `<>4__this` nulo → helper
     `0x1b88980`; `_isFalling = 1` em `[x21,#0xb0]` (`0x1fef6f4`);
     helper nulo → helper; `PWC.Level.LevelSkateboardItemHandlerBase.StartFallingFromRamp` (`BL 0x1fef700`);
     `WaitForSeconds(1.0f)` alocado (`0x1fef710`, `fmov s0,#1.0` em
     `0x1fef714`, `.ctor` em `0x1fef720`); `Current = wait` com write
     barrier; `state = 1`, `return true` (via `w20`).
   - Estado 1: `state=-1` em `0x1fef740`; `PWC.Level.LevelSkateboardItemHandlerBase.FallFromRamp`
     (`BL 0x1fef754`); `_isFalling = 0` (`0x1fef75c`); `return false`.
     `Current` nunca é limpo.
   - Retorno via `w20` (1 no yield, 0 nos demais caminhos) — verificado
     instrução por instrução, não assumido do piloto.
3. **Cpp2IL** — `owner.cs` (2902 bytes, SHA `fd186b04d566ba4b…`,
   re-verificado): d__17 class lines 6-41 (3 fields: <>1__state, <>2__current, <>4__this); factory FallCoroutine lines 65-66; owner fields _skateboardHandler (L56, +0x98) and _isFalling (L60, +0xb0)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 55 instr., 220 B, arestas, calls | `census.json` + `move-next.bin` | `4d31060c509c1075…` / `8f8a857646db94fb…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `5a760dcca6fd83cf…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `fd186b04d566ba4b…` |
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

- **U1** — helper `0x1b88980` (<>4__this/helper nulo). Mesmo endereço do U1
  do piloto, fora da faixa gerenciada.
- **U2** — corpo do Reset e se ele lança (nada medido).
- **U3** — semântica do scheduler Unity (yield de 1.0s, StartCoroutine,
  parada, destruição do host).
- **U4** — corpos/efeitos de `PWC.Level.LevelSkateboardItemHandlerBase.StartFallingFromRamp`/`PWC.Level.LevelSkateboardItemHandlerBase.FallFromRamp`; leitores do flag
  `_isFalling`; onde o helper (`owner+0x98`) é criado.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88970`,
  `0x1b88694`, `0x1b88980`).
- **U7** — Dispose não medido: não se afirma que seja no-op nem que limpe
  nada (nem `_isFalling`).
- **U8** — identidades/corpos nativos de factory, ctor, Dispose, Current e
  Reset; estado inicial da factory; se o chamador usa StartCoroutine.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 55/55, 7/7 e 9/9.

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
