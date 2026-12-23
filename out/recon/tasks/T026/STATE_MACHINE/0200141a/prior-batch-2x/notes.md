# Notas — T026/STATE_MACHINE/0200141a (filho 5/5 do lote 24)

Máquina: `<SafeDelayAsync>d__0`, typedef 5144, token `0x0200141a`,
dono `PWC.QA.RTA.RTATasksUtils`, kind `async_metadata_interface`. Base:
fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências `T022,
T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão
registrada é consistente com o dono (`PWC.QA.RTA`) e com todos os callees
nomeados (só primitivas de timing System/UnityEngine), e esta máquina é
um helper compartilhado chamado pelos irmãos QA do mesmo lote — mas 32
dos 48 call sites não têm identidade de metadados e 4 dos alvos sem nome
são prólogos de funções reais cuja declaring type não pode ser fixada sem
`metadata_methods.jsonl` (404 no main). Nenhum contrato de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/0200141a.json` (60.216 bytes,
   SHA `49c9c91982ea7ca72be287e29a665ba75ecdbe9a8d667a338225b6aefcebc283`,
   conferido contra a spec ANTES de usar): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`, 261
   instruções alcançáveis, 285 arestas (fallthrough 251, taken 33, RET 1),
   48 chamadas, `unknown_control: []`, `complete_body_proven: false`,
   `exception_edges_recovered: false`. Método MoveNext:
   `method_definition_index` 29109, token `0x060071b6`, rid 29110, slot 4,
   flags 481, `vaddr: 0x2235720`. Janela de inspeção: início `0x2235720`,
   `exclusive_stop: 0x2235b74`, 1108 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x2235b74`.
   Mesmas três assumptions do censo dos filhos anteriores.
2. **Bin do censo** — `out/recon/t026-flow-census/0200141a.bin` (1108
   bytes, SHA `6eab8a619b1a6915fb769527a8a706e7a98224f6b74537f3b69112e4cbaafbb9`,
   conferido contra `inspection.sha256` ANTES de desmontar).
3. **Desassembly independente (capstone 5.0.7)** — 277 instruções em
   varredura linear vs 261 alcançáveis no censo. Diferença exata de 16:
   um bloco contíguo `0x2235a90–0x2235acc` com 16 instruções
   `b #0x2235ad0`, fora do conjunto alcançável do censo. Nenhum alvo de
   salto cai dentro do bloco e não há nenhuma instrução `br` indireta na
   janela — o bloco não tem entrada dentro da janela e foi registrado
   como inalcançável, não interpretado como dispatch de estados.
   - 48 `bl`, 0 `blr` — bate com as 48 chamadas do censo; 26 alvos
     distintos.
   - 1 `ret`, no endereço `0x2235a84`, contado separadamente (nunca como
     taken).
   - Prólogo: `sub sp, sp, #0x40`, `str d8`, saves de `x30/x21, x20/x19`,
     guarda de init estático (`adrp x20`, `ldrb w8` offset `0x717`,
     `tbnz w8, #0, #0x2235784`), depois sequências `adrp+ldr+bl
     #0x1b886e8` de inicialização.
   - `x19` guarda `this` (`mov x19, x0` em `0x2235738`). `<>1__state` é
     `[x19]` (offset 0x0): `ldr w8, [x19]` em `0x2235798`. Acessos batem
     com os offsets do Cpp2IL: `[x19, #0x20]` miliseconds (float,
     `ldr s0`), `[x19, #0x24]` seconds, `[x19, #0x28]` elapsed,
     `[x19, #0x2c]` awaiter `<>u__1` (`YieldAwaiter`, acessos de byte
     `ldrb`/`strb`), `[x19, #0x30]` awaiter `<>u__2` (`TaskAwaiter`).
   - Cauda do epílogo: `0x2235b5c bl #0x3f93ab0`, `0x2235b60 mov x20, x0`,
     `0x2235b64 bl #0x3f939f0`, `0x2235b68 mov x0, x20`, `0x2235b6c bl
     #0x1c4d150`, `0x2235b70 bl #0x1914dc0` (última instrução da janela).
4. **Chamadas nomeadas (16 sites, 12 distintos)** — todas com
   `metadata_targets` no censo, nenhuma fora de System/UnityEngine:
   `YieldAwaiter.GetResult` (`0x3285b9c`, 2),
   `YieldAwaiter.get_IsCompleted` (`0x3285840`, 2),
   `YieldAwaitable.GetAwaiter` (`0x3285838`, 2), `Task.Yield`
   (`0x33d1e68`, 2), `Task.Delay` (`0x33d5628`, 1), `Task.GetAwaiter`
   (`0x33cbf2c`, 1), `TaskAwaiter.GetResult` (`0x3283bd0`, 1),
   `get_IsCompleted` (`0x3283b04`, 1), `AsyncTaskMethodBuilder.SetResult`
   (`0x32849c0`, 1), `SetException` (`0x3284a64`, 1),
   `UnityEngine.Time.get_deltaTime` (`0x3cd1b3c`, 1),
   `get_timeScale` (`0x3cd1bdc`, 1). O loop de delay lê o delta time do
   frame escalado por `timeScale` — timing de engine, não código de jogo.
5. **Chamadas sem nome (32 sites, 14 alvos distintos)** — caracterizadas
   por leitura de faixa (HTTP 206, 64 bytes) em `il2cpp_in/libil2cpp.so`:
   - Thunks/stubs/wrappers (26 sites): `0x1b88694` (1), `0x1b886e8` (5,
     wrapper com `dmb ish` + `ret`), `0x1b886fc` (2), `0x1b8885c` (12,
     tabela de 5 `b`), `0x1b88dac` (1), `0x3f939e0` (1), `0x3f939f0` (2),
     `0x3f93aa0` (1), `0x3f93ab0` (1) — stubs GOT na `.plt`.
   - Prólogos de função real, identidade não fixada (5 sites, 4 alvos):
     `0x1b88980` (1), `0x1c4d150` (1), `0x24d15ac` (1), `0x24d3cec` (2).
     Os dois últimos têm o mesmo formato de prólogo do alvo `0x24d1438`
     do filho 02001416.
   - Alvo em bytes não-código (1 site): `0x1914dc0` — mesmos primeiros
     bytes (`b32213e2…`) dos filhos anteriores (U3).
   - Arquivos de prova: `probe_<alvo>.bin` (64 bytes cada) neste diretório.
6. **file_offset (delta 0x4000, re-derivado)** — todos os 16
   `metadata_targets` do próprio filho mostram
   `vaddr - file_offset = 0x4000` (conferido por programa, 0 divergências).
   MoveNext: vaddr `0x2235720` → file_offset `0x2231720`. O delta foi
   provado pelos program headers ELF (lidos na rodada do filho 02001410
   e reutilizados aqui) e pela igualdade de bytes `.so` == `.bin` no
   filho 02001410. `file_offset` incluído em `methods.move` e em cada
   entrada de `calls[]` (e nos probes).
7. **.cs do dono — MESMO arquivo do filho 02001419, copiado e SHA
   re-verificado** — `RTATasksUtils.cs` (2681 bytes, 80 linhas, SHA
   `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf`):
   - Struct `<SafeDelayAsync>d__0 : IAsyncStateMachine` (linhas 33–50):
     `<>1__state` int 0x0 (35), `<>t__builder`
     `AsyncTaskMethodBuilder` 0x8 (36), `miliseconds` float 0x20 (37),
     `<seconds>5__2` float 0x24 (38), `<elapsed>5__3` float 0x28 (39),
     `<>u__1 YieldAwaiter` 0x2C (40), `<>u__2 TaskAwaiter` 0x30 (41).
     `MoveNext()` vazio (43); `SetStateMachine` com `[DebuggerHidden]`
     vazio (46).
   - Função de início: `[AsyncStateMachine(typeof(<SafeDelayAsync>d__0))]`
     (73), `public static Task SafeDelayAsync(float miliseconds)` (74),
     corpo vazio no Cpp2IL. **A função de início sozinha NÃO certifica a
     coroutine** — e aqui nem é coroutine `IEnumerator`: é async baseada
     em `Task`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine`** (grep: 0).
   - Tipos no arquivo: `float`, `Task`, `TaskAwaiter`, `YieldAwaiter`
     (System) e QA-internos. Nenhum tipo de namespace de jogo aparece no
     arquivo.
   - Nenhum chamador de `SafeDelayAsync` dentro deste arquivo — mas os
     censos dos irmãos do mesmo lote nomeiam `SafeDelayAsync` como callee
     de `TryClickAsync` (2 sites, filho 02001410), `TrySwipeAsync` (2
     sites, filho 02001411) e `SaveScreenCaptureAsync` (2 sites, filho
     02001416). A fábrica `SafeDelayAsync` está no vaddr `0x2234fbc`
     (é onde termina a janela do filho 02001416). Esta máquina é um
     helper compartilhado dos irmãos — e a direção da dependência é
     invertida aqui: os irmãos dependem dela (U5).
8. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
   `c1c36dfa…`): estado `pending`, dependências `T022/T023/T024/T025`, 0
   attempts, `lease=null`, `review=null`, `scope.reason`: "Existing
   explicit QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
9. **Inputs externos** — sondas HEAD feitas na rodada do filho 02001410
   e válidas para este filho (mesmos caminhos): `global-metadata.dat`
   404, `metadata_methods.jsonl` 404, `out/recon/il2cpp/libil2cpp.so`
   404, `il2cpp_in/libil2cpp.so` 200.

## A checagem central, item por item

- (a) Callees alcançam código de jogo? **Não fecha.** Os 16 sites
  nomeados: não (só System/UnityEngine). Os 32 sites sem nome: 26 são
  thunks/stubs/wrappers por forma, mas 5 são prólogos de funções reais
  sem nome e 1 aponta para bytes não-código — sem
  `metadata_methods.jsonl` não dá para provar que nenhum deles é código
  de jogo. Forma não é nome.
- (b) A máquina é acionada por código de jogo ou só pelo harness de QA?
  **Não fecha.** Os chamadores diretos conhecidos são QA (os três
  irmãos do lote), mas os chamadores últimos dessas entradas não são
  visíveis no arquivo do dono; o método é `public static` e, em
  princípio, chamável de qualquer lugar.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Fecha dentro
  do arquivo do dono.** Campos só com `float` e awaiters System; nenhum
  tipo de namespace de jogo.
- (d) O motivo de exclusão registrado bate com bytes + .cs? **Bate como
  consistência, não como prova.** Dono em `PWC.QA.RTA`, helper de delay
  usado pelos irmãos QA, callees nomeados só de System/engine — tudo
  consistente com "QA/automation exclusion". Mas consistência não é a
  prova pedida, porque (a) e (b) não fecham.

## Divergências encontradas

1. **spec desatualizada sobre o `.so`**: mesma divergência dos filhos
   anteriores — `out/recon/il2cpp/libil2cpp.so` é 404, mas o arquivo ESTÁ
   no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3).
2. **277 vs 261 instruções**: diferença exata do bloco inalcançável de
   16 instruções (`0x2235a90–0x2235acc`); não é erro do censo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de 32 call sites / 14 alvos sem nome. Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — se algum dos 4 prólogos reais sem nome é código de jogo
  (5 sites). Resolve com U1 + checagem de namespace por alvo.
- **U3** — o que faz o `bl #0x1914dc0` final, cujos bytes não são código
  ARM64 no `.so` verificado. Resolve com identificação com símbolos/
  metadados desse endereço.
- **U4** — quem chama os irmãos no topo (e portanto esta máquina).
  Resolve com resolução de call-sites + observação em runtime.
- **U5** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial). Nota: a direção é invertida — os irmãos dependem DESTA
  máquina, então o aceite dela destrava os deles. Resolve com a
  reconciliação/aceite delas no plano do pai.
- **U6** — toda a semântica de lifecycle (estados, yields, término,
  erro, cancelamento, arestas de exceção, corpo além da janela). O
  comportamento de timing (leituras de `deltaTime`/`timeScale`) é
  observado como chamadas nomeadas, não como sequência certificada.
  Resolve com prova de corpo completo; depende de U1/U5.
- **U7** — por que o compilador emitiu o bloco morto de 16 `b`
  idênticos. Não afeta o fluxo medido.
- **U8** — cobertura global (outros 448 filhos, 458 eventos, 1147
  closures). Fora do escopo deste filho.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, janela, 261 instr., 48 chamadas, assumptions | `out/recon/t026-flow-census/0200141a.json` (local `census_0200141a.json`) | `49c9c919…` |
| Bytes da janela (1108 B) | `out/recon/t026-flow-census/0200141a.bin` (local `census_0200141a.bin`) | `6eab8a61…` |
| Desassembly independente, 277 instr., 1 RET, bloco de 16 | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/struct/campos/métodos, linhas; ausência de StartCoroutine | `RTATasksUtils.cs` | `9521e9ad…` |
| SafeDelayAsync é callee dos irmãos 1410/1411/1416 | censos dos irmãos (neste lote) | — |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Spec do filho (SHA do censo conferido) | `specs_batch-24.json` | `7a2cc57d…` |
| Probes de alvos (64 B cada), headers ELF | `probe_<alvo>.bin`, `so_header.bin`, `so_shdrs.bin` | range reads 206 |

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025.
- O veredito é **partial**: a exclusão está documentada como consistente,
  não verificada como livre de dependência oculta. O que viraria
  `accept_exclusion_record`: nomear os 14 alvos sem nome (via
  `metadata_methods.jsonl`) com namespaces fora de jogo, e evidência de
  chamador só-QA no topo — ou uma decisão registrada de T024/T025 de que
  a caracterização por forma basta. Como esta máquina é dependência dos
  irmãos, o aceite dela destrava os deles.
- Nenhum estado, transição ou efeito de lifecycle foi afirmado: o
  `result.json` não é um contrato temporal.
