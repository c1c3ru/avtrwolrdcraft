# Notas — T026/STATE_MACHINE/020013bd (lote 22, filho 1/5)

Máquina: `<WaitFor>d__58`, typedef 5051, token `0x020013bd`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — a exclusão foi revista como registrada, mas
`hidden_dependency_proof` é NOT PROVEN.** O motivo não é falta de bytes:
o MoveNext tem 92 bytes medidos e desmontados. O motivo é que duas das
quatro checagens centrais não fecham com a evidência disponível: não há
como enumerar quem chama a função de início `public static` sem o índice
de metadados (404 no main), e o corpo do único callee direto não foi
medido nesta rodada. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` (6.145 bytes, SHA
   `0031d2b19ef31778d8841bcbb14dc443c61fe1a7d9b6e064588e2ab0f810c93a`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28741, token `0x06007046`, rid
   28742, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f9824`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: `0x21f9824..0x21f9880`, 92 bytes, SHA
   `a7e11583445a532c4d7e2a5b16cb272723e2cecdf1dce94e0346efd48e4b16fa`,
   `next_metadata_start 0x21f9880`, `capped: false`,
   `complete_body_proven: false`. 23 instruções alcançáveis, 3 arestas
   taken, 1 RET.
2. **Bin + desassembly independente** — `census.bin` (92 bytes, SHA
   `a7e11583…`, re-verificado contra o SHA da janela do censo),
   desmontado com capstone 5.0.7: 23/23 endereços batem com
   `reachable_addresses` do censo; 3 instruções de desvio batem com as 3
   arestas taken; 1 RET em `0x21f987c` (contado separadamente, nunca como
   taken); 2 chamadas batem com as 2 do censo (sites `0x21f9850` e
   `0x21f9860`).
   - Despacho de estado: `0x21f9828 ldr w8,[x0,#0x10]`;
     `0x21f9834 cmp w8,#1`; `0x21f9838 b.eq 0x21f9870` (state==1);
     `0x21f983c cbnz w8,0x21f9878` (outros estados, incl. -1, retornam
     false).
   - Estado 0 (`0x21f9840`): `ldp x0,x1,[x19,#0x20]` (condition,
     stackTrace); `0x21f9848 fmov s0,wzr` (extraTimeToWait 0.0f, o
     terceiro argumento da chamada a WaitFor — casa com o default `= 0`
     da assinatura no .cs, linha 426); state=-1 (`0x21f984c`); BL
     QAAutoPlayUtils.WaitFor em `0x21f9850`; resultado guardado em
     Current (+0x18) em `0x21f985c` (store pré-indexado com writeback, o
     que rebasa o registrador base para this+0x18); write barrier BL
     `0x1b88694` em `0x21f9860`; state=1 e retorno true (`0x21f9864`–
     `0x21f986c`, `b 0x21f9874`).
   - Estado 1 (`0x21f9870`): state=-1; epílogo em `0x21f9878`; RET em
     `0x21f987c`; w0 foi zerado na entrada (`0x21f9830 mov w0,wzr`), logo
     este caminho retorna false.
   - Chamadas: BL em `0x21f9850` → `0x21f9880`
     (QAAutoPlayUtils.WaitFor, alvo de metadados no censo: token
     `0x0600705e`, def idx 28765, 3 parâmetros, file_offset
     `0x21f5880`); BL em `0x21f9860` → `0x1b88694` (write barrier, sem
     alvo de metadados). Nenhum BLR nesta janela.
3. **file_offset** — re-derivado dos `metadata_targets` do censo DESTE
   filho: o único alvo com metadados dá delta `0x4000`
   (`0x21f9880 − 0x21f5880`). MoveNext: vaddr `0x21f9824` → file_offset
   `0x21f5824`. O mesmo delta aparece em `calls[]` (copiado verbatim do
   censo) e em `methods.move`.
4. **.cs do dono — EXISTE e foi lido** — `QAAutoPlayLevel.cs`
   (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   re-verificado). O que ele mostra:
   - Classe `private sealed class <WaitFor>d__58 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1624–1660).
   - Campos com offsets recuperados: `<>1__state` (`int`, 0x10),
     `<>2__current` (`object`, 0x18), `condition` (`Func<Boolean>`,
     0x20), `stackTrace` (`string`, 0x28) — batem com os acessos do
     desassembly (+0x10/+0x18/+0x20/+0x28).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1646),
     `.ctor` (1644), `Dispose` (1658), `Reset` (1655), ambos os
     `get_Current` (1649, 1652), ambas as propriedades `Current`
     (1631, 1637).
   - Função de início `WaitFor()` (linhas 1815–1816) com
     `[IteratorStateMachine(typeof(<WaitFor>d__58))]`, assinatura
     `public static IEnumerator WaitFor(Func<Boolean> condition, string stackTrace)`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (0 ocorrências) — nada mostra como, ou se, a máquina é
     acionada. O nome `WaitFor(` ocorre 1 vez no arquivo: na própria
     definição (linha 1816) — nenhum chamador visível neste arquivo.
   - A classe dona `QAAutoPlayLevel` tem campos de tipos de jogo
     (`QAAutoPlayManager`, `Dictionary<LevelItem, Vector2>`,
     `Dictionary<ILevelConsumer, MonoBehaviour>`) e métodos de automação
     que operam sobre objetos do nível — mas este MoveNext toca só os
     campos da própria máquina. Isso é assunto da automação, não
     dependência deste MoveNext medido.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de espera, nenhum comportamento de
     término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
     factory/ctor, nenhuma evidência de que algo no jogo execute esta
     máquina.
5. **Fila (rev 2210)** — registro do filho lido em
   `tasks_main.json` (SHA `c1c36dfa…`, 4.567.858 bytes): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
6. **coroutines.jsonl (T032)** — baixado do main (87.603 bytes, SHA
   `cd2f04fb…`, bate com o `input_ref` da fila): linha deste filho —
   owner `PWC.QA.Autoplay.QAAutoPlayLevel`, method `WaitFor`,
   state_machine `<WaitFor>d__58`, vaddr `0x21f9824`, bytes 92,
   `wait_calls: []`, `callee_count: 1` (o único callee nomeado do
   Assembly-CSharp). Não registra chamador nem scheduler.
7. **Especificação** — `specs_batch-22.json` (SHA `363eb118…`): id,
   título, aceite, `allowed_paths`, `evidence.flow_census` (SHA
   `0031d2b1…`, bytes 92), `owner_cs` (caminho DiffableCs),
   `external_inputs_missing` (3 arquivos il2cpp), `batch: 22`. O SHA do
   censo bate com o arquivo baixado.

## Checagem central (a)–(d)

- **(a) callees alcançam código de jogo?** PARCIAL (só a janela direta):
  o único callee nomeado é `PWC.QA.Autoplay.QAAutoPlayUtils.WaitFor`
  (namespace QA) + 1 helper de runtime (write barrier). Nenhum callee
  de namespace de jogo no Assembly-CSharp aparece na janela medida.
  NÃO fecha transitivamente: o corpo da factory WaitFor e o MoveNext da
  máquina `<WaitFor>d__5` (020013cd) não foram medidos nesta rodada.
- **(b) acionada por código de jogo ou só pelo harness de QA?** NÃO
  FECHA: nenhum chamador da função de início é visível (nome ocorre 1
  vez no arquivo do dono; 0 `StartCoroutine`; coroutines.jsonl não
  registra chamador). A função é `public static` — chamadores em
  qualquer lugar do assembly são possíveis e só seriam enumeráveis com
  `metadata_methods.jsonl` (404 no main).
- **(c) tipos/campos compartilhados com sistemas de jogo?** FECHA para
  a máquina: só `Func<Boolean>` e `string` (tipos de framework). A
  classe dona tem campos de tipos de jogo, mas o MoveNext medido não os
  toca.
- **(d) o motivo de exclusão bate com bytes + .cs?** SIM: namespace
  `PWC.QA.Autoplay`, callee direto QA, texto do motivo na fila — tudo
  concorda com a exclusão registrada. A exclusão documenta a
  proveniência QA; não afirma nada sobre callees transitivos ou
  chamadores, que é exatamente onde a prova para.

## Divergências encontradas

**Uma, sobre `libil2cpp.so`.** A spec registra
`out/recon/il2cpp/libil2cpp.so` como "404 on main (not versioned; user
PC/Drive only)". Esse caminho continua 404 (confirmado por HEAD request
nesta rodada), MAS o arquivo agora existe no repo em
`il2cpp_in/libil2cpp.so` (200 no main, commit d59ef7f3, SHA
`b63661fa…`, conforme `BASE_NOTE.md`). A afirmação da spec sobre a
existência do arquivo está desatualizada; só o caminho antigo sumiu.
`libil2cpp.so` NÃO foi baixado nem usado nesta rodada (nenhuma jump
table precisou ser resolvida). `global-metadata.dat` e
`metadata_methods.jsonl` continuam 404 no main (confirmado por HEAD
request nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — prova de corpo completo do MoveNext (janela termina no próximo
  início de metadados; `complete_body_proven: false`).
- **U2** — alcance transitivo do callee direto (corpo da factory
  WaitFor + MoveNext de `<WaitFor>d__5`, não medidos).
- **U3** — entrada/trigger: quem chama `QAAutoPlayLevel.WaitFor`, se o
  enumerador é acionado como coroutine Unity, timing, parada/destruição
  do host. A função de início sozinha não certificaria a coroutine.
- **U4** — internos do helper de write barrier `0x1b88694` (papel
  assumido pelo padrão do store, não provado aqui).
- **U5** — nenhum para o layout de campos (offsets recuperados e batem
  com o desassembly); restam só os valores em runtime (não observáveis
  estaticamente).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U7** — fronteira QA/autoplay: nenhuma evidência de que algo no jogo
  execute esta máquina.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar o veredito

1. Resolução de call sites de `QAAutoPlayLevel.WaitFor`
   (`metadata_methods.jsonl`, 404 no main) ou busca no call graph em
   `libil2cpp.so` (agora no repo em `il2cpp_in/`).
2. Desassembly da factory `QAAutoPlayUtils.WaitFor` (`0x21f9880`) e do
   MoveNext de `<WaitFor>d__5` (censo 020013cd, vaddr `0x21fca58` segundo
   coroutines.jsonl).
3. Revisão independente deste registro antes que o filho possa sair de
   pending.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, status, 23 instr., 3 taken, 1 RET, 2 calls) | `020013bd/census.json` | `0031d2b1…` |
| Bytes + desassembly independente (23/23 endereços, 3 taken, 1 RET, 2 calls) | `020013bd/census.bin` | `a7e11583…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `020013bd/QAAutoPlayLevel.cs` | `e0654096…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Linha T032 (vaddr, bytes, wait_calls, callee_count) | `batch-22/coroutines.jsonl` | `cd2f04fb…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-22.json` | `363eb118…` |
| Base (HEAD 5b583264, rev 2210, PR #204 aberta, libil2cpp.so em il2cpp_in/) | `batch-20-24/BASE_NOTE.md` | `b40c8fef…` |

SHAs dos inputs externos fixados (não presentes localmente nos caminhos
antigos, não usados): `libil2cpp.so` `b63661fa…` (existe agora em
`il2cpp_in/`), `global-metadata.dat` `1ea14cf5…` (404),
`metadata_methods.jsonl` `7d6a73ce…` (404).
