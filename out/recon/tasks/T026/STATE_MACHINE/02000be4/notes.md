# Notas — T026/STATE_MACHINE/02000be4 (filho 1/20 do sub-lote 6)

Máquina: `<HideBubble>d__5`, typedef 3042, token `0x02000be4`,
dono `Game.Level.ContextualAnimation.LevelCAWaterPuddleDropAreaHandler`. Base:
main HEAD `9491571f`, fila revisão 1919 (per assignment); registro do filho
lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`,
dependências `T022, T023, T024, T025`, 0 attempts, `lease=null`,
`review=null`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma
alteração na fila, nenhum clone, nenhum script do repo executado. Primeiro
contrato deste filho — não há contrato anterior a reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (108 bytes,
   SHA `07f11a2d3c873fda…`, re-verificado) foi desmontado
   nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via
   pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA
   `60e12628f22802b1…`). Cruzamento com o censo: **27/27 endereços alcançáveis,
   3/3 calls, 5/5 taken edges idênticos** ao `census.json` (SHA
   `afda60afbd4cac10…`). Janela
   `0x1f62cb0..0x1f62d1c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9**: T0/T1/T2/T7/T8/T9 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); T3/T4/T5/T6 vêm do desassembly:
   - Despacho: `ldr state` em `0x1f62cb4`, `cmp #1`, `b.eq 0x1f62cf4`
     (estado 1), `cbnz -> 0x1f62d0c` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x1f62cd0` antes do null check; `<>4__this`
     nulo → helper `0x1b88980`; `Current = this._bubbleShowDuration`
     (campo readonly do dono, offset `0x90`, carregado em `0x1f62cd8`,
     store pré-indexado em `0x1f62cdc`, write barrier em `0x1f62ce4`);
     `state = 1`, `return true`. **Nenhum WaitForSeconds é alocado em
     MoveNext** — o objeto já existe no dono.
   - Estado 1: `state=-1` em `0x1f62cfc`; `bubble` nulo → helper;
     `LevelHintBubble.Hide()` (`BL 0x235171c`, token `0x060087c6`,
     mdi 34757) e `return false`. `Current` nunca é limpo.
   - Helper de nulo em `0x1f62d18` (`BL 0x1b88980`, mesmo endereço do U1 do
     piloto); semântica desconhecida (U1).
3. **Cpp2IL** — `owner.cs` (1957 bytes, SHA `46595e6769c3724a…`,
   re-verificado): classe `d__5` nas linhas 6–44 (4 campos, offsets
   `0x10/0x18/0x20/0x28` iguais ao endereçamento do MoveNext); factory
   `HideBubble` nas linhas 59–60 com
   `[IteratorStateMachine(typeof(<HideBubble>d__5))]`; campo do dono
   `_bubbleShowDuration` (readonly WaitForSeconds, offset `0x90`) na linha
   48. `get_Current` tem `Length: 8` no Cpp2IL (linhas 18/24) — corpo nativo
   **não** medido, portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 27 instr., 108 B, arestas, 3 calls | `census.json` + `move-next.bin` | `afda60afbd4cac10…` / `07f11a2d3c873fda…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `60e12628f22802b1…` (capstone 5.0.7) |
| 4 campos, factory, getters Length 8 | `owner.cs` | `46595e6769c3724a…` |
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

- **U1** — helper `0x1b88980` (<>4__this/bubble nulo). Mesmo endereço do U1
  do piloto, fora da faixa gerenciada.
- **U2** — corpo do Reset e se ele lança (nada medido; o helper `0x1b8884c`
  do piloto pertence a outra máquina e **não** foi citado aqui).
- **U3** — semântica do scheduler Unity (yield, StartCoroutine, parada,
  destruição do host).
- **U4** — corpo/efeitos de `LevelHintBubble.Hide()`; onde o
  `_bubbleShowDuration` do dono é criado (ctor do dono, fora da janela).
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b88694`, `0x1b88980`).
- **U7** — Dispose não medido: não se afirma que seja no-op nem que limpe
  nada (diferente dos filhos do piloto, onde o corpo foi medido).
- **U8** — identidades/corpos nativos de factory, ctor, Dispose, Current e
  Reset; em particular o estado inicial fornecido pela factory e se o
  chamador usa StartCoroutine.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados. A
  certificação final depende deles; o trabalho delimitado **não** esperou.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O
cruzamento censo == desassembly bateu em 27/27, 3/3 e 5/5.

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
