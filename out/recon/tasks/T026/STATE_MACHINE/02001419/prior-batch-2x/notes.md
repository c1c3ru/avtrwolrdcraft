# Notas — T026/STATE_MACHINE/02001419 (filho 4/5 do lote 24)

Máquina: `<<WaitUntilAsync>g__CheckPredicates|0>d`, typedef 5142, token
`0x02001419`, dono `PWC.QA.RTA.RTATasksUtils`, kind
`async_metadata_interface`. Base: fila revisão 2210, main HEAD `5b583264`,
filho em estado `pending`, disposição `excluded_reimplementation_scope_only`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma
escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script
do repo executado.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** Este filho é
o mais opaco do lote: ZERO dos 31 call sites é nomeado (0
`metadata_targets`), e 2 dos sites são invocações de delegate por `blr`
cujo alvo é dado em runtime — os predicados fornecidos pelo chamador, que
podem checar qualquer estado do jogo. Nenhum contrato de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001419.json` (33.460 bytes,
   SHA `ce261b9135b050f65e57c25f995d067ccd0323fed9127abdf31280d798e95e4b`,
   conferido contra a spec ANTES de usar): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`, 155
   instruções alcançáveis, 168 arestas (fallthrough 149, taken 18, RET 1),
   31 chamadas, `unknown_control: []`, `complete_body_proven: false`,
   `exception_edges_recovered: false`. Método MoveNext:
   `method_definition_index` 29107, token `0x060071b4`, rid 29108, slot 4,
   flags 481, `vaddr: 0x2235420`. Janela de inspeção: início `0x2235420`,
   `exclusive_stop: 0x22356a4`, 644 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x22356a4`.
   Mesmas três assumptions do censo dos filhos anteriores.
2. **Bin do censo** — `out/recon/t026-flow-census/02001419.bin` (644
   bytes, SHA `76925da8843caad4406b373d1c8cfe350facec420ee32a403345b4126e157441`,
   conferido contra `inspection.sha256` ANTES de desmontar).
3. **Desassembly independente (capstone 5.0.7)** — 161 instruções em
   varredura linear vs 155 alcançáveis no censo. Diferença exata de 6:
   um bloco contíguo `0x22355dc–0x22355f0` com 6 instruções
   `b #0x22355f4`, fora do conjunto alcançável do censo. Nenhum alvo de
   salto cai dentro do bloco e não há nenhuma instrução `br` indireta na
   janela — o bloco não tem entrada dentro da janela e foi registrado
   como inalcançável, não interpretado como dispatch de estados.
   - 29 `bl` + 2 `blr` = 31 chamadas — bate com o censo; 19 alvos
     distintos (18 diretos + null dos 2 `blr`).
   - 1 `ret`, no endereço `0x22355cc`, contado separadamente (nunca como
     taken).
   - Prólogo: `sub sp, sp, #0x30`, saves de `x30/x21, x20/x19`, guarda
     de init estático (`adrp x20`, `ldrb w8` offset `0x715`, `tbnz w8, #0,
     #0x223548c`), depois sequências `adrp+ldr+bl #0x1b886e8` de
     inicialização.
   - `x19` guarda `this` (`mov x19, x0` em `0x2235434`). `<>1__state` é
     `[x19]` (offset 0x0): `ldr w8, [x19]` em `0x2235494`. `[x19, #0x20]`
     é `<>4__this` (display class), `[x19, #0x28]` o awaiter `<>u__1`
     (`TaskAwaiter<Boolean>`) — batem com os offsets do Cpp2IL.
   - Cauda do epílogo: `0x223568c bl #0x3f93ab0`, `0x2235690 mov x20, x0`,
     `0x2235694 bl #0x3f939f0`, `0x2235698 mov x0, x20`, `0x223569c bl
     #0x1c4d150`, `0x22356a0 bl #0x1914dc0` (última instrução da janela).
4. **As invocações de delegate (o ponto central deste filho)** — 2 sites
   `blr x9` com target null no censo:
   - `0x22354bc blr x9` (predicado síncrono): contexto `ldr x20, [x19,
     #0x20]` (display class); `ldr x8, [x20, #0x10]` (campo `predicate`);
     `cbz x8, #0x22355d0`; `ldr x0, [x8, #0x40]`; `ldr x1, [x8, #0x28]`;
     `ldr x9, [x8, #0x18]`; `blr x9`; `tbz w0, #0, #0x22354cc`.
   - `0x22354e0 blr x9` (predicado assíncrono): `ldr x8, [x20, #0x18]`
     (campo `predicateAsync`); mesma sequência de carga (`ldr x0, [x8,
     #0x40]`; `ldr x1, [x8, #0x28]`; `ldr x9, [x8, #0x18]`); `blr x9`;
     `cbz x0, #0x22355d4`.
   - É o padrão IL2CPP de invocação de delegate por registrador: o
     método invocado é dado em runtime (`x9` = ponteiro de método do
     delegate). O `.cs` confirma os campos: `predicate Func<Boolean>`
     (linha 21, offset 0x10) e `predicateAsync Func<Task`1<Boolean>>`
     (linha 22, offset 0x18), fornecidos pelo chamador de `WaitUntilAsync`
     (linha 77). O que os predicados checam é dado de runtime e não pode
     ser nomeado a partir desta máquina (U2).
5. **Chamadas nomeadas: NENHUMA (0 sites)** — todos os 31 sites têm
   `metadata_targets` vazio (`metadata_targets_total: 0`). A checagem
   (a) não pode nem começar por nomes.
6. **Chamadas sem nome (31 sites)** — caracterizadas por leitura de
   faixa (HTTP 206, 64 bytes) em `il2cpp_in/libil2cpp.so`:
   - Diretas (29 sites, 18 alvos): thunks/stubs/wrappers (19 sites):
     `0x1b88694` (1), `0x1b886e8` (6, wrapper com `dmb ish` + `ret`),
     `0x1b886fc` (3), `0x1b8885c` (3, tabela de 5 `b`), `0x1b88dac` (1),
     `0x3f939e0` (1), `0x3f939f0` (2), `0x3f93aa0` (1), `0x3f93ab0` (1)
     — stubs GOT na `.plt`; prólogos de função real, identidade não
     fixada (9 sites, 8 alvos): `0x1b88980` (2), `0x1c4d150` (1),
     `0x23e2bb0` (1), `0x2fc0e34` (1), `0x2fc0e64` (1), `0x2fda800` (1),
     `0x3077750` (1), `0x3077980` (1); alvo em bytes não-código (1 site):
     `0x1914dc0` — mesmos primeiros bytes (`b32213e2…`) dos filhos
     anteriores (U3).
   - Indiretas (2 sites): os 2 `blr` acima, sem endereço estático para
     sondar.
   - Arquivos de prova: `probe_<alvo>.bin` (64 bytes cada) neste diretório.
7. **file_offset (delta 0x4000, HERDADO e sinalizado)** — este filho tem
   0 `metadata_targets`, então o delta NÃO pode ser re-derivado do
   próprio censo. Conforme a instrução da tarefa para esse caso, o delta
   foi julgado pelo lote e sinalizado explicitamente: ele repousa na
   prova do lote — program headers ELF do `.so` (segmento executável
   LOAD, file offset `0x1910d6c`, vaddr `0x1914d6c`, lidos na rodada do
   filho 02001410 e reutilizados aqui) + igualdade de bytes `.so` ==
   `.bin` no filho 02001410. MoveNext: vaddr `0x2235420` → file_offset
   `0x2231420` (por esse delta herdado). `file_offset` incluído em
   `methods.move` e em cada entrada de `calls[]` (e nos probes); nas
   entradas `blr` o `target_file_offset` é null (sem alvo estático).
8. **.cs do dono — EXISTE e foi lido** — `RTATasksUtils.cs` (2681 bytes,
   80 linhas, SHA
   `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf` —
   mesmo arquivo do filho 0200141a):
   - Display class `<>c__DisplayClass1_0` (linhas 6–30) contendo a
     struct `<<WaitUntilAsync>g__CheckPredicates|0>d : IAsyncStateMachine`
     (linhas 8–20): `<>1__state` int 0x0 (10), `<>t__builder`
     `AsyncTaskMethodBuilder<Boolean>` 0x8 (11), `<>4__this` 0x20 (12),
     `<>u__1 TaskAwaiter<Boolean>` 0x28 (13). `MoveNext()` vazio (15);
     `SetStateMachine` com `[DebuggerHidden]` vazio (18).
   - Campos da display class: `predicate Func<Boolean>` 0x10 (21),
     `predicateAsync Func<Task`1<Boolean>>` 0x18 (22).
   - Função de início: `[AsyncStateMachine(typeof(<<WaitUntilAsync>g__CheckPredicates|0>d))]`
     (27), `internal Task<Boolean> <WaitUntilAsync>g__CheckPredicates|0()`
     (28), corpo vazio no Cpp2IL. **A função de início sozinha NÃO
     certifica a coroutine** — e aqui nem é coroutine `IEnumerator`:
     é uma função local gerada pelo compilador, async baseada em `Task`,
     `internal` à display class de `WaitUntilAsync`.
   - O arquivo também declara os irmãos `<SafeDelayAsync>d__0` (linhas
     33–50) e `<WaitUntilAsync>d__1` (51–70, com os campos
     `predicate`/`predicateAsync` em 0x20/0x28 e o link `<>8__1` para a
     display class em 0x38), e as entradas `SafeDelayAsync(float
     miliseconds)` (74) e `WaitUntilAsync(float timeout, Func<Boolean>
     predicate = null, Func<Task`1<Boolean>> predicateAsync = null, int
     checkIntervalMilliseconds = 10)` (77).
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine`** (grep: 0).
   - Tipos no arquivo: `Func<Boolean>`, `Func<Task`1<Boolean>>`,
     `Task`, `TaskAwaiter` (System) e QA-internos. Nenhum tipo de
     namespace de jogo aparece no arquivo — mas os predicados invocados
     são delegates de chamador, então nenhuma afirmação de namespace
     pode ser feita sobre o que é de fato checado.
   - Nenhum chamador da função local fora da máquina-pai `WaitUntilAsync`
     é visível no arquivo (U4).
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

- (a) Callees alcançam código de jogo? **Não fecha — e nem pode começar
  por nomes.** Zero callees nomeados. Os 2 `blr` invocam predicados de
  chamador (dado de runtime) que podem checar qualquer estado do jogo;
  os 9 sites de prólogos reais sem nome também não podem ser descartados
  como jogo. Forma não é nome, e aqui nem forma há para os predicados.
- (b) A máquina é acionada por código de jogo ou só pelo harness de QA?
  **Não fecha.** A máquina é acionada pela máquina-pai QA
  (`WaitUntilAsync`), mas `WaitUntilAsync` é `public static` e seus
  predicados vêm do chamador dele — o gatilho último e as condições
  checadas estão abertos.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Fecha dentro
  do arquivo do dono** (só delegates `Func<>`/builder/awaiter e a display
  class QA) — mas os ALVOS dos delegates são desconhecidos, então a
  conclusão não se estende ao que é efetivamente checado.
- (d) O motivo de exclusão registrado bate com bytes + .cs? **Bate como
  consistência, não como prova.** Dono em `PWC.QA.RTA`, função local de
  um helper QA — tudo consistente com "QA/automation exclusion". Mas
  consistência não é a prova pedida, porque (a) e (b) não fecham.

## Divergências encontradas

1. **spec desatualizada sobre o `.so`**: mesma divergência dos filhos
   anteriores — `out/recon/il2cpp/libil2cpp.so` é 404, mas o arquivo ESTÁ
   no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3).
2. **161 vs 155 instruções**: diferença exata do bloco inalcançável de
   6 instruções (`0x22355dc–0x22355f0`); não é erro do censo.
3. **0 `metadata_targets` neste filho**: o delta 0x4000 do `file_offset`
   é herdado da prova do lote, não derivado do próprio censo — sinalizado
   explicitamente no `result.json` (`methods.move.file_offset_basis`).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de todos os 31 call sites (0 nomeados). Resolve
  com `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — se algum dos 8 prólogos reais sem nome é código de jogo, e —
  principal — o que os 2 predicados invocados por `blr` checam. Os
  predicados são de chamador; podem ler qualquer estado do jogo. Resolve
  com U1 + resolução de call-sites de `WaitUntilAsync` + observação em
  runtime.
- **U3** — o que faz o `bl #0x1914dc0` final, cujos bytes não são código
  ARM64 no `.so` verificado. Resolve com identificação com símbolos/
  metadados desse endereço.
- **U4** — quem chama `WaitUntilAsync` (e portanto esta máquina) e com
  que predicados. Resolve com resolução de call-sites + observação em
  runtime.
- **U5** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial). Resolve com a reconciliação/aceite delas no plano do pai.
- **U6** — toda a semântica de lifecycle (estados, yields, término,
  erro, cancelamento, arestas de exceção, corpo além da janela).
  Resolve com prova de corpo completo; depende de U1/U5.
- **U7** — por que o compilador emitiu o bloco morto de 6 `b`
  idênticos. Não afeta o fluxo medido.
- **U8** — cobertura global (outros 448 filhos, 458 eventos, 1147
  closures). Fora do escopo deste filho.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, janela, 155 instr., 31 chamadas (0 nomeadas), assumptions | `out/recon/t026-flow-census/02001419.json` (local `census_02001419.json`) | `ce261b91…` |
| Bytes da janela (644 B) | `out/recon/t026-flow-census/02001419.bin` (local `census_02001419.bin`) | `76925da8…` |
| Desassembly independente, 161 instr., 1 RET, bloco de 6, 2 `blr` | capstone 5.0.7 sobre o `.bin` verificado | — |
| Contexto dos `blr` (delegate invoke) | capstone sobre o `.bin` + offsets dos campos no `.cs` | — |
| Classe/display class/struct/campos/métodos, linhas; ausência de StartCoroutine | `RTATasksUtils.cs` | `9521e9ad…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Spec do filho (SHA do censo conferido) | `specs_batch-24.json` | `7a2cc57d…` |
| Probes de alvos (64 B cada), headers ELF | `probe_<alvo>.bin`, `so_header.bin`, `so_shdrs.bin` | range reads 206 |

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025.
- O veredito é **partial**: a exclusão está documentada como consistente,
  não verificada como livre de dependência oculta — e neste filho a prova
  nem pode começar por nomes. O que viraria `accept_exclusion_record`:
  nomear os 18 alvos diretos sem nome (via `metadata_methods.jsonl`) com
  namespaces fora de jogo, e identificar os predicados invocados
  (call-sites de `WaitUntilAsync` + observação em runtime) — ou uma
  decisão registrada de T024/T025 sobre o ponto.
- Nenhum estado, transição ou efeito de lifecycle foi afirmado: o
  `result.json` não é um contrato temporal.
