# Notas — T026/STATE_MACHINE/02000222 (sub-lote 15 do lote 4, T026)

Máquina: `<StartSlideAnimation>d__23`, typedef 544, token `0x02000222`,
dono `PazuCore.ScreenLoader`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2140 bytes, SHA `646c6d0dbb76e70260e7a9bbab980fc25919da9cbe22bedcf9e3170c63d8bc2a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **535/535 endereços alcançáveis, 93/93 calls, arestas taken idênticas (78/78)**, RET 1/1, ao `census.json` (SHA `c3b41056a7a8493d41fd7cc49abcc1fd01e2e665fc2076c94cbc7184e5001594`). Janela `0x1cabd6c..0x1cac5c8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cabe70`, `cmp #1` → estado 1 (`0x1cabfac`), `cbnz -> 0x1cac58c` (qualquer outro estado → `false`). Guarda lazy-init de 17 classes antes do despacho (`0x1cabda4-0x1cabe64`, flag byte `[x20,#0xd38]`).

   - Estado 0 (`0x1cabe84`): `state=-1`; aloca `<>c__DisplayClass23_0` (guarda `async` +0x10 e `<>4__this` +0x18); resolve a tela atual (`currentCanvas -> GetChild(0) -> helper 0x24f0700` → `<currentScreen>5__2`, `get_renderMode` → `<currentCanvasRenderMode>5__3`); aloca o delegate `Func<bool>` (helper `0x2b2b114`, ponteiro de método com double-deref do slot `[0x41af000+0xa90]`, presumido `b__0`); aloca `WaitUntil` e chama `WaitUntil..ctor(delegate)`; `Current = WaitUntil` (+0x18, com write barrier); `state=1` (via `stur [x19,#-8]` após o writeback pré-indexado de `+0x18`); `return true`.

   - Estado 1, setup (`0x1cabfac`): `state=-1`; se `renderMode != 0`, `currentCanvas.worldCamera = Camera.main`; `nextCanvas = getCurrentCanvas()` (+0x30 de `<>4__this`); primeiro filho de `nextCanvas` mantido só se a classe for exatamente a do slot `[0x41af000+0xa88]` (senão null); `nextCanvas.sortingOrder = currentCanvas.sortingOrder + 1`; larguras dos rects (`get_rect` nas duas telas) e `direction == 1` decidem os sinais: próxima tela em `x = ±largura`, tela atual com destino `x = ∓largura`; `set_localPosition(próxima, (s8, 0, 0))`.

   - Estado 1, tweens (`0x1cac0c4`): invoke indireto (`blr x9`) de um evento estático `Action<GameObject>` com `objectToMove` (qual dos dois eventos, desconhecido — U2); `object[6]` com 3 pares chave/valor → `iTween.Hash` → `iTween.MoveTo(tela atual)`; `object[8]` com 4 pares (inclui `Action` onComplete, presumido `b__1`) → `iTween.Hash` → `iTween.MoveTo(próxima tela)`; `return false`. `Current` nunca é limpo.

   - Sumidouros: 19 `cbz` → `BL 0x1b88980` em `0x1cac5b4` (null); 14 `b.ls` → `BL 0x1b88988` em `0x1cac5b8` (bounds); 14 `cbz` após os checks `0x1b88860` → `BL 0x1b889a4` em `0x1cac5bc` (cast). Os três BLs formam uma cadeia de fallthrough que termina em `mov x1,xzr; BL 0x1b8884c` em `0x1cac5c4` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 95–109; getters com hint `//Length: 8` nas linhas 85/91 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__23` nas linhas 70–111 (8 campos: `async` +0x20, `<>4__this` +0x28, `direction` +0x30, `duration` +0x34, `<>8__1` +0x38, `<currentScreen>5__2` +0x40, `<currentCanvasRenderMode>5__3` +0x48), factory `StartSlideAnimation` nas linhas 191–192 com `[IteratorStateMachine]`; display class `<>c__DisplayClass23_0` (linhas 17–28: `async` +0x10, `<>4__this` +0x18; `b__0` linha 24, `b__1` linha 26).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 535 instr. (censo), 2140 B, arestas, 93 calls (censo) | `census.json` + `census.bin` | `c3b41056…` / `646c6d0d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `_evidence.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `20620222…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

Observações (não são divergências): os três sumidouros formam uma cadeia de fallthrough (`0x1cac5b4 -> 0x1cac5b8 -> 0x1cac5bc -> mov x1,xzr; BL 0x1b8884c`); o filho da próxima tela passa por um teste de classe exata (`cmp` de ponteiros de classe + `csel`, em `0x1cac02c-0x1cac038`); os dois arrays do `iTween.Hash` têm 6 e 8 elementos, com os valores boxeados por `0x1b88864` e cada store guardada pelo check `0x1b88860`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null), 0x1b88988 (bounds), 0x1b889a4 (cast) e 0x1b8884c (fim da cadeia de sumidouros) — semântica exata nos caminhos de falha desta máquina.

- **U2** — Alvos sem metadados (0x24f0700, 0x2b2b114, 0x1b887cc, 0x1b88860, 0x1b88864, 0x1b8885c), os ponteiros de método com double-deref dos slots `[0x41af000+0xa90]` (presumido `b__0`) e `[0x41af000+0xa98]` (presumido `b__1`), qual evento estático o `blr` invoca, a classe do slot `[0x41af000+0xa88]` e as identidades das 17 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity para `yield return new WaitUntil(predicate)` e StartCoroutine — duração, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (WaitUntil..ctor, GetChild, get_renderMode, get_rect, getCurrentCanvas, iTween.Hash/MoveTo, b__0/b__1); em particular o que b__0 verifica — presumido `async.isDone`, NÃO provado — o que b__1 faz ao fim do tween, e o que as chaves do hash significam.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b887cc (alocação de array), 0x1b88860 (check de tipo do store), 0x1b88864 (boxing) e 0x1b8885c (guarda pré-chamada).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. WaitUntil, delegate, closure, arrays e os dois tweens iniciados ficam no lugar em todos os caminhos de saída.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se limpar), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (blocker do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, generics, contratos de scheduler) está fora deste recorte.

- **U10** — Identidades estáticas e significados de enum: quais strings os quatro slots de chave do hash guardam, qual classe o slot `[0x41af000+0xa88]` guarda, qual evento estático o `blr` invoca, o que os ponteiros de tipo do boxing são, e o que o valor 1 de `ScreenTransitionDirection` denota.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
