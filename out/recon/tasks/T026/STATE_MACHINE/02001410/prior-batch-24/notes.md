# Notas — T026/STATE_MACHINE/02001410 (filho 1/5 do lote 24)

Máquina: `<TryClickAsync>d__2`, typedef 5134, token `0x02001410`,
dono `PWC.QA.RTA.RTAInput`, kind `async_metadata_interface`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração
na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão
registrada é consistente com o dono (`PWC.QA.RTA`, ferramenta de QA) e com
todos os callees nomeados (só QA/UnityEngine/mscorlib), mas 63 dos 78 call
sites não têm identidade de metadados e 9 dos alvos sem nome são prólogos
de funções reais cuja declaring type não pode ser fixada sem
`metadata_methods.jsonl` (404 no main). Nenhum contrato de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001410.json` (88.131 bytes,
   SHA `6fdd6735261785a4997e7ccc22fc759893e7f283d3f876665291b55e8899c444`,
   conferido contra a spec ANTES de usar): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`, 394
   instruções alcançáveis, 430 arestas (fallthrough 384, taken 45, RET 1),
   78 chamadas, `unknown_control: []`, `complete_body_proven: false`,
   `exception_edges_recovered: false`. Método MoveNext:
   `method_definition_index` 29085, token `0x0600719e`, rid 29086, slot 4,
   flags 481, `vaddr: 0x2232a00`. Janela de inspeção: início `0x2232a00`,
   `exclusive_stop: 0x22330b0`, 1712 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x22330b0`.
   Três assumptions registradas no censo: todas as chamadas podem retornar
   para o grafo local; a faixa é um limite de inspeção, não prova de
   extensão do corpo; semântica de dispatch/yield/campos não recuperada.
2. **Bin do censo** — `out/recon/t026-flow-census/02001410.bin` (1712
   bytes, SHA `2703d7d090a80f84d4ef3d6487fdfe2677e79339592c97f9198299fcf81b8089`,
   conferido contra `inspection.sha256` ANTES de desmontar).
3. **Desassembly independente (capstone 5.0.7)** — 428 instruções em
   varredura linear vs 394 alcançáveis no censo. Diferença exata de 34:
   um bloco contíguo `0x2232f78–0x2232ffc` com 34 instruções
   `b #0x2233000`, fora do conjunto alcançável do censo. Nenhum alvo de
   salto (varredura capstone de todos os `b`/`b.cond`/`cbz`/`cbnz`/
   `tbz`/`tbnz`, e nenhuma aresta taken do censo) cai dentro do bloco, e
   não há nenhuma instrução `br` indireta na janela — o bloco não tem
   entrada dentro da janela e foi registrado como inalcançável, não
   interpretado como dispatch de estados. Não foi contado como fluxo.
   - 78 `bl`, 0 `blr` — bate com as 78 chamadas do censo; 28 alvos
     distintos.
   - 1 `ret`, no endereço `0x2232d08`, contado separadamente (nunca como
     taken).
   - Prólogo: `sub sp, sp, #0x50`, saves de `x30/x25, x24/x23, x22/x21,
     x20/x19`, guarda de init estático (`adrp x20`, `ldrb w8`,
     `tbnz w8, #0, #0x2232ac8`), depois 13 sequências `adrp+ldr+bl
     #0x1b886e8` de inicialização.
   - `x19` guarda `this` (`mov x19, x0` em `0x2232a1c`). `<>1__state` é
     `[x19]` (offset 0x0): `ldr w8, [x19]` em `0x2232ad0`; escritas em
     `0x2232afc`, `0x2232b20`, `0x2232b38`. `[x19, #0x20]` é o campo
     `component`, `[x19, #0x28]` e `[x19, #0x30]` os dois awaiters —
     batem com os offsets do Cpp2IL (0x0/0x20/0x28/0x30).
   - Cauda do epílogo: `0x22330a4 mov x0, x20`, `0x22330a8 bl #0x1c4d150`,
     `0x22330ac bl #0x1914dc0` (última instrução da janela; sem `ret`
     dentro da janela nesse caminho).
4. **Chamadas nomeadas (15 sites, 8 distintos)** — todas com
   `metadata_targets` no censo, nenhuma fora de QA/UnityEngine/mscorlib:
   `RTAInput.GetComponentPosition_Internal` (`0x223210c`, 1 site),
   `RTAInput.PrepareInteractionAsync_Internal` (`0x223228c`, 1),
   `RTATasksUtils.SafeDelayAsync` (`0x2234fbc`, 2),
   `UnityEngine.Component.get_gameObject` (`0x3cc84e4`, 3),
   `UnityEngine.Object.op_Inequality` (`0x3ccab90`, 2),
   `System.Threading.Tasks.Task.GetAwaiter` (`0x33cbf2c`, 2),
   `TaskAwaiter.GetResult` (`0x3283bd0`, 2),
   `TaskAwaiter.get_IsCompleted` (`0x3283b04`, 2).
5. **Chamadas sem nome (63 sites, 20 alvos distintos)** — caracterizadas
   por leitura de faixa (HTTP 206, 64 bytes em
   `file_offset = vaddr - 0x4000`) em `il2cpp_in/libil2cpp.so` e
   desassembly capstone. Forma não é nome — nenhum alvo sem nome foi
   identificado, só caracterizado:
   - Thunks/stubs/wrappers (50 sites): `0x1b88694` (3, `b #0x1b7edbc`),
     `0x1b886fc` (3, `b #0x1bc8270`), `0x1b8885c` (16, tabela de 5 `b`
     consecutivos), `0x1b88dac` (1, `b #0x1bc3df0`), `0x3f939e0` (1),
     `0x3f939f0` (2), `0x3f93aa0` (1), `0x3f93ab0` (1) — os quatro últimos
     são stubs GOT dentro da seção `.plt` (addr `0x3f939a0`, size
     `0x23e0`); `0x1b886e8` (16, wrapper de 5 instruções: `str x30`,
     `bl #0x1bc8270`, `dmb ish`, `ldr x30`, `ret`); `0x1b88980` (6,
     função pequena na região `0x1b48xxx`/`0x1b4axxx`).
   - Prólogos de função real, identidade não fixada (12 sites, 9 alvos):
     `0x1c4d150` (1), `0x23e2dc4` (1), `0x23e3408` (2), `0x25256dc` (3),
     `0x2fc1134` (1), `0x2fc1164` (1), `0x2fdf860` (1), `0x3077750` (1),
     `0x3077980` (1).
   - Alvo em bytes não-código (1 site): `0x1914dc0` — ver item 7 e U3.
   - Arquivos de prova: `probe_<alvo>.bin` (64 bytes cada) neste diretório.
6. **file_offset (delta 0x4000, re-derivado)** — todos os 15
   `metadata_targets` do próprio filho mostram
   `vaddr - file_offset = 0x4000` (conferido por programa, 0 divergências).
   MoveNext: vaddr `0x2232a00` → file_offset `0x222ea00`. O delta foi
   provado de duas formas independentes: (a) program headers ELF de
   `il2cpp_in/libil2cpp.so` — segmento executável LOAD com file offset
   `0x1910d6c`, vaddr `0x1914d6c`; (b) igualdade de bytes: o `.so` do repo
   no file offset `0x222ea00` é byte-idêntico ao `.bin` do censo (1712
   bytes, SHA `2703d7d0…`). `file_offset` incluído em `methods.move` e em
   cada entrada de `calls[]` (e nos probes). Nenhum alvo do filho
   precisou do delta do lote: 15 targets próprios o fixam.
7. **O alvo `0x1914dc0` (U3)** — último `bl` da janela (`0x22330ac`).
   Cai em `.text+0x54` (seção `.text`: addr `0x1914d6c`, size
   `0x33c4a4`). Os 64 bytes no file offset `0x1910dc0` não desmontam
   como ARM64 (0 instruções válidas); amostragem dos primeiros 16 KiB de
   `.text` dá 0–3 decodificações espúrias por 256 bytes, entropia ~7,6
   bits/byte. O `.so` do repo é provadamente o binário do censo (item 6b),
   então não é divergência de build: o propósito desse alvo é
   desconhecido e foi registrado como unknown, não interpretado.
8. **.cs do dono — EXISTE e foi lido** — `RTAInput.cs` (2576 bytes, 76
   linhas, SHA `839d6d18c5d24a308b9ce709dd133558e1ec42c39ba33b983587c97e8edcd849`):
   - `namespace PWC.QA.RTA` (linha 1); `public static class RTAInput`
     (linha 3).
   - Struct `<TryClickAsync>d__2 : IAsyncStateMachine` (linhas 23–36):
     `<>1__state` int 0x0 (25), `<>t__builder`
     `AsyncTaskMethodBuilder<Boolean>` 0x8 (26), `component` 0x20 (27),
     `<>u__1 TaskAwaiter<PointerEventData>` 0x28 (28), `<>u__2
     TaskAwaiter` 0x30 (29). `MoveNext()` vazio (32);
     `SetStateMachine` com `[DebuggerHidden]` vazio (35).
   - Função de início: `[AsyncStateMachine(typeof(<TryClickAsync>d__2))]`
     (69), `public static Task<Boolean> TryClickAsync(Component component)`
     (70), corpo vazio no Cpp2IL. **A função de início sozinha NÃO
     certifica a coroutine** — e aqui nem é coroutine `IEnumerator`: é
     async baseada em `Task` (`AsyncTaskMethodBuilder<Boolean>`).
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine`** (grep: 0).
   - Tipos referenciados: `Component`, `PointerEventData`, `Vector2`,
     `Camera` (UnityEngine) e `Task`/`TaskAwaiter` (mscorlib). Nenhum
     tipo de namespace de jogo aparece no arquivo.
   - Nenhum chamador de `TryClickAsync` visível no arquivo (U4).
   - O arquivo também declara os irmãos `<TrySwipeAsync>d__3` (linhas
     39–55) e `<PrepareInteractionAsync_Internal>d__5` (6–20), e os
     membros `GetCamera_Internal` (62), `GetComponentPosition_Internal`
     (64), `PrepareInteractionAsync_Internal` (67), `TrySwipeAsync` (73).
9. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
   `c1c36dfa…`): estado `pending`, dependências `T022/T023/T024/T025`, 0
   attempts, `lease=null`, `review=null`, `scope.reason`: "Existing
   explicit QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
10. **Inputs externos (sonda HEAD nesta rodada)** —
    `out/recon/il2cpp/global-metadata.dat`: 404.
    `out/recon/il2cpp/metadata_methods.jsonl`: 404.
    `out/recon/il2cpp/libil2cpp.so`: 404 (nesse caminho).
    `il2cpp_in/libil2cpp.so`: 200 — ver divergência abaixo.
11. **Checagem cruzada com censos de irmãos** — os arquivos já baixados
    por outros trabalhadores (`batch-24/02001422/census_02001422.json`,
    `batch-20/020000dc/census.json`, `batch-23/020013f6/census_020013f6.json`)
    foram consultados só para saber se algum nomeia os alvos
    compartilhados `0x1b886e8`/`0x1b8885c`/`0x1b88980`/`0x3f939e0`:
    nenhum nomeia. Nenhum conteúdo foi copiado deles.

## A checagem central, item por item

- (a) Callees alcançam código de jogo? **Não fecha.** Os 15 sites
  nomeados: não (só QA/UnityEngine/mscorlib). Os 63 sites sem nome: 50
  são thunks/stubs/wrappers por forma, mas 12 são prólogos de funções
  reais sem nome e 1 aponta para bytes não-código — sem
  `metadata_methods.jsonl` não dá para provar que nenhum deles é código
  de jogo. Forma não é nome.
- (b) A máquina é acionada por código de jogo ou só pelo harness de QA?
  **Não fecha.** Nenhum chamador de `TryClickAsync` é visível no arquivo
  do dono; o método é `public static` e, em princípio, chamável de
  qualquer lugar. Não há índice de call-sites no material do filho.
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

1. **spec desatualizada sobre o `.so`**: a spec (e os `input_refs` da
   fila) dizem `out/recon/il2cpp/libil2cpp.so` 404 "user PC/Drive only".
   Esse caminho é de fato 404, mas o arquivo ESTÁ no repo em
   `il2cpp_in/libil2cpp.so` (commit d59ef7f3, HEAD 200 nesta rodada; SHA
   `b63661fa…` fixado na spec/BASE_NOTE, não re-verificado por download
   completo). Leituras de faixa dele foram usadas só-leitura para
   caracterizar alvos e provar o delta 0x4000.
2. **428 vs 394 instruções**: diferença exata do bloco inalcançável de
   34 instruções (`0x2232f78–0x2232ffc`); não é erro do censo.
3. **Erro meu, corrigido e sem efeito**: um fetch de sonda inicial
   (`probe_mn.bin`) usou um offset decimal errado escrito à mão e foi
   apagado; a verificação correta (`probe_mn2.bin`, file offset
   `0x222ea00`) confirmou a igualdade de bytes com o `.bin` do censo.
   Nenhuma conclusão depende do fetch errado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de 63 call sites / 20 alvos. Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — se algum dos 9 prólogos reais sem nome é código de jogo.
  Resolve com U1 + checagem de namespace por alvo.
- **U3** — o que faz o `bl #0x1914dc0` final, cujos bytes não são código
  ARM64 no `.so` verificado. Resolve com identificação com símbolos/
  metadados desse endereço.
- **U4** — quem chama `TryClickAsync`, em que timing, o que acontece em
  parada/destruição do host. Resolve com resolução de call-sites +
  observação em runtime.
- **U5** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial). Resolve com a reconciliação/aceite delas no plano do pai.
- **U6** — toda a semântica de lifecycle (estados, yields, término,
  erro, cancelamento, arestas de exceção, corpo além da janela).
  Resolve com prova de corpo completo + recuperação de exceções;
  depende de U1/U5.
- **U7** — por que o compilador emitiu o bloco morto de 34 `b`
  idênticos. Não afeta o fluxo medido; propósito não provado.
- **U8** — cobertura global (outros 448 filhos, 458 eventos, 1147
  closures). Fora do escopo deste filho.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, janela, 394 instr., 78 chamadas, assumptions | `out/recon/t026-flow-census/02001410.json` (local `census_02001410.json`) | `6fdd6735…` |
| Bytes da janela (1712 B) | `out/recon/t026-flow-census/02001410.bin` (local `census_02001410.bin`) | `2703d7d0…` |
| Desassembly independente, 428 instr., 1 RET, bloco de 34 | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/struct/campos/métodos, linhas; ausência de StartCoroutine | `RTAInput.cs` | `839d6d18…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Spec do filho (SHA do censo conferido) | `specs_batch-24.json` | `7a2cc57d…` |
| Probes de alvos (64 B cada), headers ELF | `probe_<alvo>.bin`, `so_header.bin`, `so_shdrs.bin` | range reads 206 |
| Igualdade `.so` == `.bin` no offset de MoveNext | `probe_mn2.bin` vs `census_02001410.bin` | `2703d7d0…` |

SHAs dos inputs externos fixados (não presentes no caminho antigo, não
usados como download completo): `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`), `global-metadata.dat` `1ea14cf5…` (404),
`metadata_methods.jsonl` `7d6a73ce…` (404).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025.
- O veredito é **partial**: a exclusão está documentada como consistente,
  não verificada como livre de dependência oculta. O que viraria
  `accept_exclusion_record`: nomear os 20 alvos sem nome (via
  `metadata_methods.jsonl`) com namespaces fora de jogo, identificar
  `0x1914dc0`, e evidência de chamador só-QA para `TryClickAsync` — ou
  uma decisão registrada de T024/T025 de que a caracterização por forma
  basta.
- Nenhum estado, transição ou efeito de lifecycle foi afirmado: o
  `result.json` não é um contrato temporal.
