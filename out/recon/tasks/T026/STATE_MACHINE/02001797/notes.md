# Notas — T026/STATE_MACHINE/02001797 (filho 6/9 do sub-lote 9)

Máquina: `<InWaterRoutineCoroutine>d__6`, typedef 6037, token `0x02001797`,
dono `PWC.Level.Water.LevelWaterAreaStationaryItemHandler`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA
     `678a0b87efe174a34554415c354dd6d53716c6c50946039d31e2adff18884157`
     (confere com a spec; 12.321 bytes; 50 instruções alcançáveis).
   - `movenext.bin` — SHA
     `e321dfd4bf21f74c500fd5e6701a48acc5d8c70276267acf429eefac7049a808`
     (confere com o `inspection.sha256` do census; 200 bytes).
   - `owner.cs`
     (`PWC/Level/Water/LevelWaterAreaStationaryItemHandler.cs`) — SHA
     `d53a4ab18a2371284f46d49d9a53f28aed8a9fd591de1a57bce8504d217a13d2`
     (1.782 bytes).
2. **Desassembly independente de MoveNext** — o `.bin` (200 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `f89de0df08eb82dc94c3f28af611ece5d4b20e4dbb1fcfee364b401fe05bcbb7`,
   1.363 bytes). Cruzamento com o censo: **50/50 endereços alcançáveis,
   5/5 calls, 11/11 taken edges idênticos** ao `census.json` — e o
   desassembly linear dá exatamente 50 instruções, **sem nenhuma palavra
   extra** (sem jump table, sem bloco finally, sem words mortas). Janela
   `0x23510d8..0x23511a0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   MoveNext: mdi 34741, token `0x060087b6`, vaddr `0x23510d8`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo mínimo (só `str`/`stp`, sem locals zerados) + despacho
     `cmp #2` / `cmp #1` / `cbnz -> return false`. **Ausência medida:**
     não há guarda lazy-init nesta janela (nenhum BL `0x1b886e8`, nenhuma
     checagem de flag) e nenhum call ao helper de guarda `0x1b8885c`.
   - Estado 0: `state=-1`, `<>4__this` nulo → helper `0x1b88980`
     (`0x235119c`); senão `SyncWaterPosition()` (`0x2350f60`) uma vez,
     `state=1`, `return true`.
   - Estado 1: `state=-1`, nulo → helper; senão calcula o flag de
     deep-water (`ldp s1,s0,[x0,#0x40]`, `fcmp s0,s1`, `cset w8,mi`,
     `strb` em `+0x28`) e cai no compare compartilhado **no mesmo
     MoveNext`.
   - Compare compartilhado (T6, entrado do estado 1 e do estado 2):
     recarrega os dois floats, recalcula o flag (`cset w20,mi`),
     compara com o cached (`cmp w8,w20`): igual → `SyncWaterLine()`
     (`0x2351004`); diferente → `SyncWaterPosition()` + armazena o novo
     flag. Depois o epílogo de yield (`Current=null`, `state=2`,
     `return true`).
   - **Determinismo do estado 1 (medido, não assumido):** no caminho do
     estado 1 o flag é armazenado em `0x2351140` e recalculado em
     `0x2351144–0x2351150` a partir dos **mesmos dois floats, sem nenhum
     call ou escrita intermediária** — logo o `cmp` em `0x2351154` é
     sempre igual e o `b.ne` em `0x2351158` nunca é tomado: o estado 1
     **sempre** toma o ramo `SyncWaterLine`. Só os resumes do estado 2
     podem tomar o ramo `SyncWaterPosition`.
   - Estado 2: `state=-1`, nulo → helper; senão salta direto para o
     compare compartilhado (self-loop ilimitado — sem contador/timer no
     grafo).
   - `fcmp` + `cset mi`: o flag é 1 quando `s0 < s1`, e também 1 quando
     qualquer operando é NaN (`fcmp` unordered seta C=1, e `mi` testa C).
     Os dois floats comparados (`this+0x40/+0x44`) são campos da classe
     base e **não** foram nomeados (U4).
   - Sem delegates no MoveNext (nenhum `BLR`); 5 calls no total:
     `SyncWaterPosition` ×2, `SyncWaterLine` ×1, write barrier ×1, helper
     de nulo ×1.
4. **Cpp2IL** — `LevelWaterAreaStationaryItemHandler.cs` (1.782 bytes, SHA
   `d53a4ab1…`): classe `d__6` nas linhas 6–42, só **4 campos** (linhas
   8–11: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20,
   `<cachedIsInDeepWater>5__2` 0x28 — sem locais além do flag); factory
   `InWaterRoutineCoroutine()` com
   `[IteratorStateMachine(typeof(<InWaterRoutineCoroutine>d__6))]` nas
   linhas 54–55; `SyncWaterLine()`/`SyncWaterPosition()` linhas 63/65.
   O dono **não declara nenhum método Start/Stop** (diferente do dono do
   filho 5, que tem `StartInWaterRoutine()`/`StopInWaterRoutine()`); ele
   declara `Awake`/`Init`/`OnDestroy`/`OnLevelPostInit` (linhas
   50/52/57/59), mas nenhum é afirmado como iniciador da coroutine —
   corpos não medidos (U7). `ShouldShowWaterLine()` (linha 61) existe no
   dono mas **não é chamado** no MoveNext (ausência medida).
5. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`):
   identidades do wrapper StartCoroutine/StopCoroutine citadas só como
   externos.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 50 instr., 200 B, arestas, 5 calls | `census.json` + `movenext.bin` | `678a0b87…` / `e321dfd4…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f89de0df…` (capstone 5.0.7) |
| 4 campos, offsets, factory + `[IteratorStateMachine]` | `owner.cs` | `d53a4ab1…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (50 instr., 200 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `3eb4c173…` (medido nesta rodada; o notes do piloto cita o SHA pré-fix-up `f90b96c3…`) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado do piloto (nem do filho 5)

Este filho **não tem contrato prévio de produtor**. Nada foi carregado
verbatim de outro filho: factory/ctor/Dispose/get_Current/Reset constam só
como declarações Cpp2IL, com `vaddr`/`token`/`method_definition_index` nulos
e corpos **não medidos** (U8). Em particular: Dispose **não** é afirmado
como um único `RET` e Reset **não** é afirmado como throw de
`NotSupportedException` nesta máquina. Os endereços de helper
`0x1b88694`/`0x1b88980` recorrem nesta janela e são referenciados, não
assumidos. A semelhança estrutural com o filho 5 (`02001793`, mesma
`InWaterRoutineCoroutine`, mesmos `SyncWaterPosition`/`SyncWaterLine`,
mesmo flag de deep-water) é só uma observação: **nada** do contrato do
filho 5 foi copiado — esta máquina é muito mais simples (50 instruções,
5 calls, sem scan, sem foreach, sem finally) e cada afirmação foi medida
na própria janela. A comparação `fcmp`/`cset mi` foi lida no nível da
instrução (incluindo o comportamento com NaN), não herdada da descrição
"ordered-<" do filho 5.

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (50/50, 5/5, 11/11),
sem palavras extras; os campos/offsets Cpp2IL batem com a identidade do
censo; o registro da fila rev 1919 bate com a spec. `divergences: []` no
contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (falha de nulo). Mesmo endereço do U1 do
  piloto; aqui é um **único site** (`0x235119c`, última instrução da
  janela), entrado dos três null checks.
- **U2** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`). Esta janela não tem helper de guarda,
  então U2 aqui é o unknown de regiões de exceção — mesma convenção do
  filho 4.
- **U3** — semântica do scheduler Unity (yield nulo, loop ilimitado,
  pausa/timescale, parada, destruição do host).
- **U4** — corpos/efeitos de `SyncWaterPosition`/`SyncWaterLine`;
  identidades dos dois floats base em `this+0x40/+0x44`; significado do
  resultado `cset mi` além da leitura no nível da instrução.
- **U5** — extensão do corpo além dos 200 bytes da janela; o que acontece
  se o helper de nulo em `0x235119c` retornar (a execução continuaria em
  `0x23511a0`, fora da janela).
- **U6** — internos dos helpers (`0x1b88694` write barrier, `0x1b88980`).
- **U7** — como a coroutine é iniciada (sem wrapper Start neste dono;
  `OnLevelPostInit` é só hipótese, corpo não medido), StopCoroutine,
  destruição do host, cancelamento; se Dispose cancela algo aqui é
  **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — quem escreve os floats base em `this+0x40/+0x44` e quando; se
  `SyncWaterPosition()`/`SyncWaterLine()` atualizam eles mesmos um dos
  floats (feedback para o compare do próximo frame).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- O revisor deve re-checar em particular a afirmação de **determinismo do
  estado 1** (sempre `SyncWaterLine`, nunca `SyncWaterPosition`) e a
  semântica `fcmp`/`cset mi` (incluindo NaN) — ver `review_gate` no
  contrato.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Esta é uma coroutine de **loop ilimitado por frame** (estado 2 self-loop):
  ela só termina por parada externa — consequência direta do grafo medido,
  não observada em execução. Diferente do filho 5, não há caminho
  `GetOutOfWater` terminal nesta máquina.
