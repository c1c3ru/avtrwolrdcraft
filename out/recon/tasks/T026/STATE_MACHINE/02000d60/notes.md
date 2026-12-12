# Notas — T026/STATE_MACHINE/02000d60 (filho 6/20 do sub-lote 6)

Máquina: `<RouteCoroutine>d__9`, typedef 3422, token `0x02000d60`,
dono `Game.Level.ContextualAnimation.LevelCARampSnowboardDropAreaHandler`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (320 bytes, SHA `f7016a1af9998165…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `20451482e3a44289…`).
   Cruzamento com o censo: **80/80 endereços
   alcançáveis, 11/11 calls, 11/11
   taken edges idênticos** ao `census.json` (SHA
   `ec2dbac2ecc4233b…`). Janela
   `0x1fec110..0x1fec250`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T9**: T0/T1/T2/T7/T8/T9 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
   - Despacho: `ldr state` em `0x1fec154`, `cmp #1`, `b.eq 0x1fec1f4`
     (estado 1), `cbnz -> 0x1fec238` (qualquer outro estado → `false`,
     via `w20=0`).
   - Estado 0: `state=-1` em `0x1fec16c`; `<>4__this`/handler/campo
     `+0x38` nulos → helper `0x1b88980`; `PlaySound` (`BL 0x1fec198`,
     `x0=[handler,#0x38]`, `s0=0.0f`, `x1=[GOT]`, `x2=xzr` — mapeamento de
     parâmetros não resolvido, U4); flag do handler `+0x50 = 1`
     (`0x1fec1a8`); `ramp` guardado em handler `+0x58` com write barrier
     (`0x1fec1b0`/`0x1fec1b4`); `WaitForSeconds` com duração =
     literal em `0xb30110` (valor **desconhecido**, U10); `Current = wait`,
     `state = 1`, `return true` (via `w20`).
   - Estado 1: `state=-1` em `0x1fec1f8`; invoke de delegate opcional
     (`BLR 0x1fec220`, pulado se o objeto for nulo — alvo desconhecido,
     U4); `StartRoute` (`BL 0x1fec234`); `return false`. `Current` nunca
     é limpo.
   - Retorno via `w20` (1 no yield, 0 nos demais caminhos) — verificado
     instrução por instrução, não assumido do piloto.
3. **Cpp2IL** — `owner.cs` (2152 bytes, SHA `14f7b1a19c5909cd…`,
   re-verificado): d__9 class lines 6-42 (4 fields: <>1__state, <>2__current, <>4__this, ramp +0x28); factory RouteCoroutine lines 67-68; owner field _skateboardHandler (L46, +0x80)
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 80 instr., 320 B, arestas, calls | `census.json` + `move-next.bin` | `ec2dbac2ecc4233b…` / `f7016a1af9998165…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `20451482e3a44289…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `14f7b1a19c5909cd…` |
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

- **U1** — helper `0x1b88980` (<>4__this/handler/campo nulo). Mesmo
  endereço do U1 do piloto, fora da faixa gerenciada.
- **U2** — corpo do Reset e se ele lança (nada medido).
- **U3** — semântica do scheduler Unity (yield, StartCoroutine, parada,
  destruição do host).
- **U4** — mapeamento/corpo de `PlaySound`; alvo do delegate opcional;
  corpo de `StartRoute`; nomes dos campos do handler `+0x38/+0x50/+0x58`
  (o .cs do handler não faz parte da evidência da spec).
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88970`,
  `0x1b88694`, `0x1b88980`).
- **U7** — Dispose não medido: não se afirma que seja no-op nem que limpe
  nada (nem o armamento do handler).
- **U8** — identidades/corpos nativos de factory, ctor, Dispose, Current e
  Reset; estado inicial da factory; se o chamador usa StartCoroutine.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — duração do WaitForSeconds: literal float32 em `0xb30110`,
  valor não presente na evidência.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 80/80, 11/11 e 11/11.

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
