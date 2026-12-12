# Notas — T026/STATE_MACHINE/02000c8b (filho 13/20 do sub-lote 6)

Máquina: `<TryColorOtherCharacters>d__8`, typedef 3209, token `0x02000c8b`,
dono `Game.Level.ContextualAnimation.LevelCAHairColorSprayItemHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (728 bytes, SHA `ee8d751c35ef8a79…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `4c923df16022406c…`).
   Cruzamento com o censo: **170/170 endereços
   alcançáveis, 34/34 calls, 22/22
   taken edges idênticos** ao `census.json` (SHA
   `c7507fe2e47b7cd7…`). Janela
   `0x1f91ff8..0x1f922d0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 12
   (calls lineares extras: 0).
2. **Tabela de transições T0–T9**: T0/T1/T2/T7/T8/T9 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #1` + `b.hi` → epílogo compartilhado; estados 0 e 1 caem no MESMO bloco (`0x1f9209c`); retorno via `cset w0,lo` após `cmp w23,#2` (1 se estado de entrada < 2, senão 0); censo 170/170 endereços, 34/34 calls, 22/22 taken edges.
- **T4 (estados 0 e 1, bloco compartilhado)** — scan de personagens (enumerador `0x2cf12b4`, loop head `0x29c0b20`): pula o `holderCharacter` (`op_Equality`); `CanAffectCharactger` (metadata) decide ForceEnter vs ForceExit; HashSet `_affectingCharacters` via calls `0x2b5b5a0`/`0x2b5ac7c` (Add/Remove apenas hipótese, U4); yield **null** (`Current=xzr`), `state=1`, `true`.
- **T5/T6** — estado > 1 → `false` (epílogo compartilhado); nulos → 6 pads `bl 0x1b88980` (U1).
- A coroutine NUNCA termina sozinha: estados 0 e 1 sempre voltam a `state=1` com yield null; término só externo (`StopTryColorOtherCharacters` / `StopCoroutine`). 11 stubs `b 0x1f9225c` lineares extras + rotina compartilhada sem branch medido (U5).
3. **Cpp2IL** — `owner.cs` (2236 bytes, SHA `49eecccfc51dd7ca…`,
   re-verificado): d__8 class lines 6-41 (4 fields: <>1__state, <>2__current, holderCharacter +0x20, <>4__this +0x28); factory TryColorOtherCharacters lines 69-70 (takes LevelCharacter holderCharacter); owner fields _hairColorSpray (L44, +0x88), _coroutine (L45, +0x90), _affectingCharacters HashSet<LevelCharacter> (L46, +0x98); StopTryColorOtherCharacters L67
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 170 instr., 728 B, arestas, calls | `census.json` + `move-next.bin` | `c7507fe2e47b7cd7…` / `ee8d751c35ef8a79…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `4c923df16022406c…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `49eecccfc51dd7ca…` |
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
- **U4** — identidades das calls `0x2cf12b4`, `0x29c0b20`, `0x2b5b5a0`, `0x2b5ac7c`, `0x29c0b1c`, tipo-fonte do enumerador; hipótese Add/Remove não provada.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção/rotina compartilhada, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` de duração e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 170/170, 34/34 e 22/22. Observações de estrutura: (1) estados 0 e 1 compartilham um único bloco e o retorno vem do epílogo compartilhado (`cset w0,lo`); (2) a coroutine não tem caminho de término próprio — yield null a cada resume; (3) 11 stubs `b 0x1f9225c` lineares extras + rotina compartilhada (U5).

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
