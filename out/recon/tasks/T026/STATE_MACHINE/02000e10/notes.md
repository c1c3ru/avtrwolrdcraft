# Notas — T026/STATE_MACHINE/02000e10 (filho 11/20 do sub-lote 6)

Máquina: `<WaitForRain>d__13`, typedef 3598, token `0x02000e10`,
dono `Game.Level.ContextualAnimation.LevelCAWaterCannonDropAreaHandlerBase`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (2148 bytes, SHA `bba4a89ad1fc4ba1…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `3a02c43a8fc9dae9…`).
   Cruzamento com o censo: **95/95 endereços
   alcançáveis, 18/18 calls, 3/3
   taken edges idênticos** ao `census.json` (SHA
   `aea22169f16dcfde…`). Janela
   `0x2029554..0x2029db8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 442
   (calls lineares extras: 73).
2. **Tabela de transições T0–T12**: T0/T1/T2/T10/T11/T12 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: prologue (18 BLs lazy init), `cmp #3` + `b.hi` → return false, jump table `0xb55aae` (16-bit entries, `ldrh`), dispatch base `0x202969c`; census 95/95 endereços, 18/18 calls, 3/3 taken edges.
- **T4 (estado 0)** — yield `WaitForSeconds(3.0f)` (`fmov` imediato, fixo), `state=1`, sem null check.
- **T5 (estado 1)** — scan completo de avatares: enumerador via `0x2cf12b4`, loop head `0x29c0b20`, dois dispatches de método de interface por item, skip do `_currentAvatar`, gate de distância `sqrt((s9-s8)^2+(s10+s12)^2) < 15.5` (s12 = literal `0xb30048`, valor desconhecido, U10); caminho near-avatar aloca 2 objetos + cadeia de calls desconhecidas; saída do loop: dispose do enumerador + yield `WaitForSeconds(1.0f)`, `state=3`.
- **T6 (estado 2)** — call delegate-chain `0x1caea7c` (s0=1.0, s1=1.0), retorno `false`.
- **T7 (estado 3)** — call `0x3d0e9a0` no `_rainParticaleSystem`, yield `WaitForSeconds(2.0f)`, `state=2`.
- **T8/T9** — `state > 3` → `false` via `b.hi`; nulos → 18 pads `bl 0x1b88980` (U1).
- Blocos de caso são decodes lineares do `.bin` verificado (442 instruções extras, 73 calls extras); mapeamento estado→bloco inferido (U12). Região pós-pads (37 `b 0x2029d44` + rotina compartilhada) sem branch medido — desconhecida (U5).
3. **Cpp2IL** — `owner.cs` (5332 bytes, SHA `74bbf40b4b816aae…`,
   re-verificado): d__13 class lines 60-98 (3 fields: <>1__state, <>2__current, <>4__this); factory WaitForRain lines 171-172; owner fields _waterCannon (L140, +0x80, SkeletonAnimation), _waterCannonParticaleSystem (L144, +0x90), _rainParticaleSystem (L146, +0x98, ParticleSystem), _waterCannonSound (L148, +0xA8), _currentAvatar (L149, +0xB0, ILevelAvatar)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 95 instr., 2148 B, arestas, calls | `census.json` + `move-next.bin` | `aea22169f16dcfde…` / `bba4a89ad1fc4ba1…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `3a02c43a8fc9dae9…` (capstone 5.0.7) |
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

- **U1** — helper `0x1b88980` (18 pads de nulo).
- **U2** — `Reset` não medido.
- **U4** — identidades/corpos de ~30 calls (enumerador, loop, interfaces, near-path, delegate-chain, `0x3d0e9a0`).
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção (incl. a rotina compartilhada `0x2029d44` + 37 stubs, sem branch medido — detalhe em `exception_and_error`), helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- **U10** — valor do literal `0xb30048` (s12 no gate de distância).
- **U12** — mapeamento estado→bloco da jump table inferido, não lido dos bytes da tabela (`0xb55aae`, ausente).

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 95/95, 18/18 e 3/3. Observação de estrutura: este filho tem 18 pads de nulo separados (não um pad compartilhado como nos outros jump-table) e uma região pós-janela com 37 stubs `b 0x2029d44` + rotina compartilhada sem branch medido (U5).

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
