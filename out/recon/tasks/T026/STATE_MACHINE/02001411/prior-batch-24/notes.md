# Notas — T026/STATE_MACHINE/02001411 (filho 2/5 do lote 24)

Máquina: `<TrySwipeAsync>d__3`, typedef 5135, token `0x02001411`,
dono `PWC.QA.RTA.RTAInput`, kind `async_metadata_interface`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração
na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão
registrada é consistente com o dono (`PWC.QA.RTA`) e com todos os callees
nomeados (só QA/UnityEngine/mscorlib), mas 74 dos 91 call sites não têm
identidade de metadados e 10 dos alvos sem nome são prólogos de funções
reais cuja declaring type não pode ser fixada sem `metadata_methods.jsonl`
(404 no main). Nenhum contrato de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001411.json` (102.425 bytes,
   SHA `9d045de47a8832260e1a6d8d6d7735efb3522a55e7bd9f04864a54330c37e5d7`,
   conferido contra a spec ANTES de usar): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`, 465
   instruções alcançáveis, 501 arestas (fallthrough 456, taken 43, BR 1,
   RET 1), 91 chamadas, `unknown_control: []`, `complete_body_proven:
   false`, `exception_edges_recovered: false`. Método MoveNext:
   `method_definition_index` 29087, token `0x060071a0`, rid 29088, slot 4,
   flags 481, `vaddr: 0x223312c`. Janela de inspeção: início `0x223312c`,
   `exclusive_stop: 0x2233980`, 2132 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x2233980`.
   Mesmas três assumptions do censo do filho 02001410.
2. **Bin do censo** — `out/recon/t026-flow-census/02001411.bin` (2132
   bytes, SHA `2683cadd8c461186ebc9ca46d25667b77e84b44808e25389d495ae8c35502551`,
   conferido contra `inspection.sha256` ANTES de desmontar).
3. **Desassembly independente (capstone 5.0.7)** — 533 instruções em
   varredura linear vs 465 alcançáveis no censo. Diferença exata de 68:
   - Bloco 1, `0x2233234–0x2233294` (25 instruções): região de resume
     entrada pelo dispatch indireto (ver item 4) — por isso fora do
     conjunto alcançável do censo, que não modela alvos de `br`.
   - Bloco 2, `0x2233814–0x22338bc` (43 instruções `b #0x22338c0`):
     tabela morta de saltos, sem entrada (ver item 4).
   - 91 `bl`, 0 `blr` — bate com as 91 chamadas do censo; 29 alvos
     distintos.
   - 1 `ret`, no endereço `0x22337f0`, contado separadamente (nunca como
     taken).
   - Prólogo: `sub sp, sp, #0x80`, saves de `d12`, `d11/d10`, `d9/d8`,
     `x30/x25`, `x24/x23`, `x22/x21`, `x20/x19`, guarda de init estático
     (`adrp x20`, `ldrb w8` offset `0x706`, `tbnz w8, #0, #0x2233200`),
     depois sequências `adrp+ldr+bl #0x1b886e8` de inicialização.
   - `x19` guarda `this` (`mov x19, x0` em `0x2233154`). `<>1__state` é
     `[x19]` (offset 0x0): `ldr w8, [x19]` em `0x2233208`. Acessos batem
     com os offsets do Cpp2IL: `[x19, #0x20]` component, `[x19, #0x28]`
     `swipeXDelta` (float, `ldr s12`), `[x19, #0x2c]` `worldPos`
     (Vector2, `stp s0, s1` / `ldp s9, s8`), `[x19, #0x38]`
     `eventData`, `[x19, #0x40]` awaiter `<>u__1`, `[x19, #0x48]`
     awaiter `<>u__2`.
   - Cauda do epílogo: `0x2233968 bl #0x3f93ab0`, `0x223396c mov x20, x0`,
     `0x2233970 bl #0x3f939f0`, `0x2233974 mov x0, x20`, `0x2233978 bl
     #0x1c4d150`, `0x223397c bl #0x1914dc0` (última instrução da janela).
   - Quirk do censo registrado: o conjunto alcançável inclui 8 endereços
     depois do `ret` em `0x22337f0` (`0x22337f4–0x2233810`: sete `bl
     #0x1b88980` e um `b #0x22338c0`) — fallthrough após `ret` no modelo
     do censo, não fluxo real.
4. **Dispatch de estados — medido em parte (U6)** — a sequência existe e
   foi lida:
   - `0x2233208 ldr w8, [x19]` (estado); `0x2233214 cmp w8, #3`;
     `0x2233218 b.hi #0x2233298` (caminho de primeira execução, estado -1
     como unsigned); `0x223321c adrp x9, #0xb56000`; `0x2233220 add x9,
     x9, #0x6d6` (tabela no vaddr `0x2d896d6`); `0x2233224 adr x10,
     #0x2233234`; `0x2233228 ldrb w11, [x9, x8]`; `0x223322c add x10,
     x10, x11, lsl #2`; `0x2233230 br x10` (aresta BR do censo, target
     null).
   - Bytes da tabela lidos do `.so` do repo no file offset `0x2d856d6`
     (`probe_dispatch_table.bin`, 16 bytes): `[183, 151, 84, 0]` →
     alvos computados `0x2233510` (estado 0), `0x2233490` (estado 1),
     `0x2233384` (estado 2), `0x2233234` (estado 3).
   - Os quatro blocos de resume (cada um: carrega o awaiter de `[x19,
     #0x40]` ou `[x19, #0x48]`, guarda no stack, zera o campo, põe
     estado -1 e salta para uma continuação com `GetResult`) estão em
     `0x2233234`, `0x223324c`, `0x2233264`, `0x223327c`, com continuações
     em `0x22332f8`, `0x223355c`, `0x2233648`, `0x2233474` (estas últimas
     ESTÃO no conjunto alcançável). Só o alvo do estado 3 coincide com
     um início de bloco (`0x2233234`); os outros três blocos não têm
     entrada medida (nenhum salto direto cai neles; os alvos computados
     do `br` não os incluem). O mapeamento estado→bloco de resume
     **não reconcilia** e foi registrado como unknown (U6), não
     interpretado como dispatch. Nenhuma afirmação de estados/transições
     foi feita a partir disso.
5. **Chamadas nomeadas (17 sites, 9 distintos)** — todas com
   `metadata_targets` no censo, nenhuma fora de QA/UnityEngine/mscorlib:
   `RTAInput.GetComponentPosition_Internal` (`0x223210c`, 1 site),
   `RTAInput.PrepareInteractionAsync_Internal` (`0x223228c`, 2),
   `RTATasksUtils.SafeDelayAsync` (`0x2234fbc`, 2),
   `UnityEngine.Component.get_gameObject` (`0x3cc84e4`, 3),
   `UnityEngine.Object.op_Inequality` (`0x3ccab90`, 1),
   `UnityEngine.Cursor.set_lockState` (`0x3cbbd00`, 2),
   `System.Threading.Tasks.Task.GetAwaiter` (`0x33cbf2c`, 2),
   `TaskAwaiter.get_IsCompleted` (`0x3283b04`, 2),
   `TaskAwaiter.GetResult` (`0x3283bd0`, 2).
6. **Chamadas sem nome (74 sites, 20 alvos distintos)** — caracterizadas
   por leitura de faixa (HTTP 206, 64 bytes em
   `file_offset = vaddr - 0x4000`) em `il2cpp_in/libil2cpp.so` e
   desassembly capstone (forma, não nome):
   - Thunks/stubs/wrappers (50 sites): `0x1b88694` (8, `b #0x1b7edbc`),
     `0x1b886fc` (3, `b #0x1bc8270`), `0x1b8885c` (16, tabela de 5 `b`
     consecutivos), `0x1b88dac` (1, `b #0x1bc3df0`), `0x3f939e0` (1),
     `0x3f939f0` (2), `0x3f93aa0` (1), `0x3f93ab0` (1) — stubs GOT na
     seção `.plt`; `0x1b886e8` (17, wrapper de 5 instruções com `dmb
     ish` + `ret`).
   - Prólogos de função real, identidade não fixada (23 sites, 10
     alvos): `0x1b88980` (7), `0x1c4d150` (1), `0x23e2fe0` (2),
     `0x23e3624` (2), `0x25256dc` (3), `0x2fc1134` (2), `0x2fc1164` (2),
     `0x2fdf860` (2), `0x3077750` (1), `0x3077980` (1). Os dois alvos
     `0x23e2fe0`/`0x23e3624` diferem dos do filho 02001410
     (`0x23e2dc4`/`0x23e3408`) mas têm o mesmo formato de prólogo
     (`sub sp, sp, #0x90`...).
   - Alvo em bytes não-código (1 site): `0x1914dc0` — mesmos primeiros
     bytes (`b32213e2…`) do filho 02001410 (U3).
   - Arquivos de prova: `probe_<alvo>.bin` (64 bytes cada) neste diretório.
7. **file_offset (delta 0x4000, re-derivado)** — todos os 17
   `metadata_targets` do próprio filho mostram
   `vaddr - file_offset = 0x4000` (conferido por programa, 0 divergências).
   MoveNext: vaddr `0x223312c` → file_offset `0x222f12c`. O delta foi
   provado pelos program headers ELF (segmento executável LOAD, file
   offset `0x1910d6c`, vaddr `0x1914d6c`, lidos na rodada do filho
   02001410 e reutilizados aqui) e pela igualdade de bytes `.so` == `.bin`
   no filho 02001410. `file_offset` incluído em `methods.move` e em cada
   entrada de `calls[]` (e nos probes).
8. **.cs do dono — MESMO arquivo do filho 02001410, copiado e SHA
   re-verificado** — `RTAInput.cs` (2576 bytes, 76 linhas, SHA
   `839d6d18c5d24a308b9ce709dd133558e1ec42c39ba33b983587c97e8edcd849`):
   - Struct `<TrySwipeAsync>d__3 : IAsyncStateMachine` (linhas 39–55):
     `<>1__state` int 0x0 (41), `<>t__builder`
     `AsyncTaskMethodBuilder<Boolean>` 0x8 (42), `component` 0x20 (43),
     `swipeXDelta` float 0x28 (44), `<worldPos>5__2` Vector2 0x2C (45),
     `<eventData>5__3` PointerEventData 0x38 (46), `<>u__1
     TaskAwaiter<PointerEventData>` 0x40 (47), `<>u__2 TaskAwaiter` 0x48
     (48). `MoveNext()` vazio (50); `SetStateMachine` com
     `[DebuggerHidden]` vazio (53).
   - Função de início: `[AsyncStateMachine(typeof(<TrySwipeAsync>d__3))]`
     (72), `public static Task<Boolean> TrySwipeAsync(Component component,
     float swipeXDelta)` (73), corpo vazio no Cpp2IL. **A função de
     início sozinha NÃO certifica a coroutine** — e aqui nem é coroutine
     `IEnumerator`: é async baseada em `Task`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine`** (grep: 0).
   - Tipos referenciados: `Component`, `PointerEventData`, `Vector2`,
     `Camera` (UnityEngine) e `Task`/`TaskAwaiter` (mscorlib). Nenhum
     tipo de namespace de jogo aparece no arquivo.
   - Nenhum chamador de `TrySwipeAsync` visível no arquivo (U4).
9. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
   `c1c36dfa…`): estado `pending`, dependências `T022/T023/T024/T025`, 0
   attempts, `lease=null`, `review=null`, `scope.reason`: "Existing
   explicit QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
10. **Inputs externos** — sondas HEAD feitas na rodada do filho 02001410
    e válidas para este filho (mesmos caminhos): `global-metadata.dat`
    404, `metadata_methods.jsonl` 404, `out/recon/il2cpp/libil2cpp.so`
    404, `il2cpp_in/libil2cpp.so` 200.

## A checagem central, item por item

- (a) Callees alcançam código de jogo? **Não fecha.** Os 17 sites
  nomeados: não (só QA/UnityEngine/mscorlib). Os 74 sites sem nome: 50
  são thunks/stubs/wrappers por forma, mas 23 são prólogos de funções
  reais sem nome e 1 aponta para bytes não-código — sem
  `metadata_methods.jsonl` não dá para provar que nenhum deles é código
  de jogo. Forma não é nome.
- (b) A máquina é acionada por código de jogo ou só pelo harness de QA?
  **Não fecha.** Nenhum chamador de `TrySwipeAsync` é visível no arquivo
  do dono; o método é `public static` e, em princípio, chamável de
  qualquer lugar.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Fecha dentro
  do arquivo do dono.** Campos só com tipos UnityEngine
  (`Component`, `PointerEventData`, `Vector2`, `Camera`) e
  `AsyncTaskMethodBuilder`/`TaskAwaiter`; nenhum tipo de namespace de
  jogo.
- (d) O motivo de exclusão registrado bate com bytes + .cs? **Bate como
  consistência, não como prova.** Dono em `PWC.QA.RTA`, máquina async de
  simulação de input de QA, callees nomeados só de QA/engine/mscorlib —
  tudo consistente com "QA/automation exclusion". Mas consistência não é
  a prova pedida, porque (a) e (b) não fecham.

## Divergências encontradas

1. **spec desatualizada sobre o `.so`**: mesma divergência do filho
   02001410 — `out/recon/il2cpp/libil2cpp.so` é 404, mas o arquivo ESTÁ
   no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3).
2. **533 vs 465 instruções**: diferença exata de 68 (região de resume
   entrada por `br` + tabela morta de 43 saltos); não é erro do censo.
3. **Conjunto alcançável inclui endereços pós-`ret`**: 8 endereços
   (`0x22337f4–0x2233810`) estão no `reachable_addresses` do censo
   embora venham depois do `ret` em `0x22337f0` — quirk de modelagem do
   censo, registrado, não interpretado como fluxo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de 74 call sites / 20 alvos. Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — se algum dos 10 prólogos reais sem nome é código de jogo
  (23 sites). Resolve com U1 + checagem de namespace por alvo.
- **U3** — o que faz o `bl #0x1914dc0` final, cujos bytes não são código
  ARM64 no `.so` verificado. Resolve com identificação com símbolos/
  metadados desse endereço.
- **U4** — quem chama `TrySwipeAsync`, em que timing, o que acontece em
  parada/destruição do host. Resolve com resolução de call-sites +
  observação em runtime.
- **U5** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial). Resolve com a reconciliação/aceite delas no plano do pai.
- **U6** — toda a semântica de lifecycle, incluindo o mapeamento
  estado→bloco de resume: a tabela lida (`[183, 151, 84, 0]`) não
  reconcilia com os quatro blocos de resume (só o estado 3 coincide).
  Resolve com prova de corpo completo + releitura reconciliada da
  tabela; depende de U1/U5.
- **U7** — por que o compilador emitiu o bloco morto de 43 `b`
  idênticos, e por que o censo inclui endereços pós-`ret`. Não afeta o
  fluxo medido.
- **U8** — cobertura global (outros 448 filhos, 458 eventos, 1147
  closures). Fora do escopo deste filho.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, janela, 465 instr., 91 chamadas, BR, assumptions | `out/recon/t026-flow-census/02001411.json` (local `census_02001411.json`) | `9d045de4…` |
| Bytes da janela (2132 B) | `out/recon/t026-flow-census/02001411.bin` (local `census_02001411.bin`) | `2683cadd…` |
| Desassembly independente, 533 instr., 1 RET, blocos, dispatch | capstone 5.0.7 sobre o `.bin` verificado | — |
| Tabela de dispatch (4 bytes) | `probe_dispatch_table.bin` (range read do `.so`) | — |
| Classe/struct/campos/métodos, linhas; ausência de StartCoroutine | `RTAInput.cs` | `839d6d18…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Spec do filho (SHA do censo conferido) | `specs_batch-24.json` | `7a2cc57d…` |
| Probes de alvos (64 B cada), headers ELF | `probe_<alvo>.bin`, `so_header.bin`, `so_shdrs.bin` | range reads 206 |

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025.
- O veredito é **partial**: a exclusão está documentada como consistente,
  não verificada como livre de dependência oculta. O que viraria
  `accept_exclusion_record`: nomear os 20 alvos sem nome (via
  `metadata_methods.jsonl`) com namespaces fora de jogo, identificar
  `0x1914dc0`, e evidência de chamador só-QA para `TrySwipeAsync` — ou
  uma decisão registrada de T024/T025 de que a caracterização por forma
  basta.
- O dispatch de estados foi medido em parte, mas o mapeamento
  estado→resume não reconcilia: nenhuma afirmação de estados/transições
  foi feita a partir dele, e o `result.json` não é um contrato temporal.
