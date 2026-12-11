# Notas — T026/STATE_MACHINE/02000d54 (filho 7/20 do sub-lote 6)

Máquina: `<StartCustomRail>d__7`, typedef 3410, token `0x02000d54`,
dono `Game.Level.ContextualAnimation.LevelCARailRollerSkatesDropAreaHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (880 bytes, SHA `a46f3d8617241042…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `1bdc4eaf9749cda9…`).
   Cruzamento com o censo: **44/44 endereços
   alcançáveis, 6/6 calls, 2/2
   taken edges idênticos** ao `census.json` (SHA
   `7979281b0bc6f3ef…`). Janela
   `0x1fe9620..0x1fe9990`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 176
   (calls lineares extras: 21).
2. **Tabela de transições T0–T12**: T0/T1/T2/T10/T11/T12 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
   - Despacho por jump table: `ldr state` em `0x1fe9690`, `cmp #3`,
     `b.hi -> 0x1fe9974` (estado > 3 → `false`); tabela em `0xb55aa1`,
     base `0x1fe96b8`, `br x10` em `0x1fe96b4` (o censo registra a
     aresta BR com alvo nulo — não a seguiu). Alcance verificado pelo censo:
     só prólogo + despacho + epílogo (44/44); os blocos são decodificação
     linear do `.bin` verificado (176 instruções extras, 21 calls extras).
   - Bloco A (estado 0 inferido): `state=-1`; checagem de tipo em runtime
     (falha → `false` silencioso); calls `0x22a3d14` / `0x3cc84e4` /
     `0x3cd3ba4` / `0x1c788b8` (identidades desconhecidas, U4);
     `<timeTillLandOnRail> = 0.6f` (mov/movk); `WaitForSeconds` com literal
     em `0xb2fdc4` (valor desconhecido, U10); `Current = wait`, `state = 1`,
     `return true`.
   - Bloco B (estado 1 inferido): `PlaySound` (`0x2251be8`);
     `<timeTillEndRail> = 0.6f`; `WaitForSeconds` (mesmo literal `0xb2fdc4`,
     U10); `state = 2`, `return true`.
   - Bloco C (estado 2 inferido): `PlaySound`; espera = `ramp+0x80` −
     0.6f − 0.6f (`fsub`); `WaitForSeconds` dessa duração; `state = 3`,
     `return true`.
   - Bloco D (estado 3 inferido): call virtual (`blr`, slot `+0x198`,
     `w1=2`), call `0x225320c`, call virtual (`blr`, slot `+0x208`), call
     `0x224ea78` (`w1=1, w2=1`); `return false`. `Current` nunca é limpo.
   - Nulos em qualquer bloco → pad único `0x1fe998c` (`BL 0x1b88980`,
     U1). `x20` é reaproveitado como scratch dentro do bloco A.
3. **Cpp2IL** — `owner.cs` (3296 bytes, SHA `1711cbfab50b8495…`,
   re-verificado): d__7 class lines 6-44 (6 fields: <>1__state, <>2__current, <>4__this, ramp +0x28, <timeTillLandOnRail>5__2 +0x30, <timeTillEndRail>5__3 +0x34); factory StartCustomRail lines 104-105; owner field _skateboardHandler (L85, +0x80, LevelRollerBladesItemHandler)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 44 instr., 880 B, arestas, calls | `census.json` + `move-next.bin` | `7979281b0bc6f3ef…` / `a46f3d8617241042…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `1bdc4eaf9749cda9…` (capstone 5.0.7) |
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

- **U1** — helper `0x1b88980` (nulos). Mesmo endereço do U1 do piloto.
- **U2** — corpo do Reset e se ele lança (nada medido).
- **U3** — semântica do scheduler Unity (yields, StartCoroutine, parada,
  destruição do host); comportamento do engine para esperas <= 0/NaN.
- **U4** — identidades/corpos das calls `0x22a3d14`, `0x3cc84e4`,
  `0x3cd3ba4`, `0x1c788b8`, `0x225320c`, `0x224ea78`; alvos das duas calls
  virtuais do bloco D; mapeamento/corpo de `PlaySound`; checagem de tipo do
  bloco A; campo `+0x80` do ramp.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88970`,
  `0x1b88694`, `0x1b88980`, `0x1b8885c`).
- **U7** — Dispose não medido.
- **U8** — identidades/corpos nativos de factory, ctor, Dispose, Current e
  Reset; estado inicial da factory; se o chamador usa StartCoroutine.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — duração dos WaitForSeconds dos blocos A e B: literal float32
  em `0xb2fdc4`, valor não presente na evidência.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — mapeamento jump-table estado→bloco: inferido dos next-states
  (1/2/3/terminal) e da ordem na janela, NÃO lido dos bytes da tabela
  (`0xb55aa1`, ausente).

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 44/44, 6/6 e 2/2.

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
