# Notas — T026/STATE_MACHINE/02000d55 (filho 9/20 do sub-lote 6)

Máquina: `<StartRail>d__6`, typedef 3411, token `0x02000d55`,
dono `Game.Level.ContextualAnimation.LevelCARailRollerSkatesDropAreaHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (396 bytes, SHA `a3c9860321c8bffe…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `705c52fe23c4d419…`).
   Cruzamento com o censo: **27/27 endereços
   alcançáveis, 1/1 calls, 3/3
   taken edges idênticos** ao `census.json` (SHA
   `3b6e6545861b31b0…`). Janela
   `0x1fe99dc..0x1fe9b68`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 72
   (calls lineares extras: 10).
2. **Tabela de transições T0–T13**: T0/T1/T2/T11/T12/T13 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: lazy init (1 BL), `cmp #3` + `b.hi` → return false, jump table `0xb55aa5`, dispatch base `0x1fe9a30`; census 27/27 endereços, 1/1 call, 3/3 taken edges.
- **T4 (estado 0)** — arma o handler (flag `+0x50`=1, rampa em `+0x58`), yield **null** (`Current=xzr`), `state=1`.
- **T5 (estado 1, flag set)** — chama `0x1fe9360` (x0=<>4__this, x1=ramp) e dá yield do retorno como `Current`, `state=2`.
- **T6 (estado 1, flag clear)** — bloco E: virtual call (slot `+0x188` se `[ramp,#0x64]==3`, senão `+0x178`), yield `WaitForSeconds` novo (literal `0xb30110`, valor desconhecido, U10), `state=3`.
- **T7 (estado 2)** — retorno `false` imediato, sem call e sem yield.
- **T8 (estado 3)** — `StartRoute` (`0x2253570`), retorno `false`.
- **T9/T10** — `state > 3` → `false` via `b.hi`; nulos → pad compartilhado `bl 0x1b88980` (U1).
- Blocos de caso são decodes lineares do `.bin` verificado (74 instruções no total da janela; o censo só alcançou 27); mapeamento estado→bloco inferido (U12).
3. **Cpp2IL** — `owner.cs` (3296 bytes, SHA `1711cbfab50b8495…`,
   re-verificado): d__6 class lines 47-83 (4 fields: <>1__state, <>2__current, <>4__this, ramp +0x28); factory StartRail lines 107-108; owner field _skateboardHandler (L85, +0x80, LevelRollerBladesItemHandler)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 27 instr., 396 B, arestas, calls | `census.json` + `move-next.bin` | `3b6e6545861b31b0…` / `a3c9860321c8bffe…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `705c52fe23c4d419…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `1711cbfab50b8495…` |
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

- **U1** — helper `0x1b88980` (nulos → pad compartilhado).
- **U2** — `Reset` não medido.
- **U4** — identidades/corpos das calls `0x1fe9360`, `0x2253570`, calls virtuais (slots `+0x188`/`+0x178`); campos `+0x64`/`+0x70` da rampa, `+0x38` do handler.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- **U10** — valor do literal `0xb30110` (duração do `WaitForSeconds` do bloco E).
- **U12** — mapeamento estado→bloco da jump table inferido, não lido dos bytes da tabela (`0xb55aa5`, ausente).

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 27/27, 1/1 e 3/3. Diferença vs o irmão 02000d58: d55 NÃO tem a virtual call extra no bloco B e chama 0x1fe9360 (d58 chama 0x1fe9ee4); d55 usa x0 para <>4__this no dispatch, d58 usa x20.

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
