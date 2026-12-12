# Notas — T026/STATE_MACHINE/020013c9 (lote 22, filho 2/5)

Máquina: `<ClickOnGameObjectWhenPossible>d__2`, typedef 5063, token
`0x020013c9`, dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma
alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — a exclusão foi revista como registrada, mas
`hidden_dependency_proof` é NOT PROVEN.** Os callees nomeados diretos
são todos UnityEngine-framework ou QA, mas os corpos dos três helpers QA
não foram medidos, o helper `0x1b8885c` (2 sites) não está identificado,
e não há como enumerar quem chama a função de início `public static`
sem o índice de metadados (404 no main). Nenhum contrato semântico de
lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` (SHA
   `30183ccb9a275c22acb4823bacc365bfd08902025954f7057dc25bdc4f1877d3`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28806, token `0x06007087`, rid
   28807, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fbab4`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: `0x21fbab4..0x21fbc2c`, 376 bytes, SHA
   `9a032e5c001be2f85152042b0bc5f2bedb3678e963cee7742094f0885edb05bd`,
   `next_metadata_start 0x21fbc2c`, `capped: false`,
   `complete_body_proven: false`. 94 instruções alcançáveis, 18 arestas
   taken, 1 RET, 15 chamadas.
2. **Bin + desassembly independente** — `census.bin` (376 bytes, SHA
   `9a032e5c…`, re-verificado contra o SHA da janela do censo),
   desmontado com capstone 5.0.7: 94/94 endereços batem com
   `reachable_addresses` do censo; 18 instruções de desvio batem com as
   18 arestas taken; 1 RET em `0x21fbc24` (contado separadamente, nunca
   como taken); 15 chamadas batem com as 15 do censo (sites conferidos
   um a um).
   - Guarda de init de classe na entrada (`0x21fbabc`–`0x21fbadc`, BL
     `0x1b886e8` em `0x21fbad4`).
   - Despacho de estado: `0x21fbae0 ldr w8,[x19,#0x10]`;
     `0x21fbae4 cmp w8,#2`; `0x21fbae8 b.eq 0x21fbb68` (state==2);
     `0x21fbaec cmp w8,#1`; `0x21fbaf0 b.eq 0x21fbb78` (state==1);
     `0x21fbaf4 cbnz w8,0x21fbc18` (outros estados, incl. -1, retornam
     false).
   - Estado 0 (`0x21fbaf8`): state=-1; null check do campo GameObject
     (+0x20) via `Object.op_Equality` (BL `0x3ccb8d8` em `0x21fbb28`;
     `tbnz w0,#0,0x21fbc18` → false); `get_activeInHierarchy` (BL
     `0x3ccae18` em `0x21fbb3c`; `tbz` → false); BL
     `QAAutoPlayUtils.WaitForGameObject 0x21fa9a8` em `0x21fbb48`;
     resultado em Current (+0x18) com write barrier (BL `0x1b88694` em
     `0x21fbb58`); state=1 e retorno true (`0x21fbb5c`–`0x21fbb64`,
     `b 0x21fbc1c`). O store pré-indexado em `0x21fbb4c`
     (`str x0,[x19,#0x18]!`) rebasa x19 para this+0x18, por isso o
     `stur w0,[x19,#-8]` em `0x21fbb60` escreve o campo de estado
     (+0x10).
   - Estado 1 (`0x21fbb78`): state=-1; mesmos re-checks de null/ativo
     (BL `op_Equality` em `0x21fbba8`, BL `get_activeInHierarchy` em
     `0x21fbbbc`); BL `QAAutoPlayUtils.TryClickOnGameObject 0x21fadc4`
     em `0x21fbbc8`; `tbz w0,#0,0x21fbbf8` (não clicou → caminho
     Current=null); se clicou: `get_transform` (BL `0x3ccacdc` em
     `0x21fbbdc`) + `get_position` (BL `0x3cd4584` em `0x21fbbe8`) +
     float de .rodata (`adrp 0xb2f000`, `ldr s2,[x8,#0xdfc]` em
     `0x21fbbec`–`0x21fbbf0`, valor não lido) + BL
     `QAAutoPlayUtils.SetPointerIndicatorPosition 0x21faa3c` em
     `0x21fbbf4`; Current=null (`str xzr,[x19,#0x18]!` em `0x21fbbf8`);
     write barrier; state=2; retorno true (`b 0x21fbc1c`).
   - Estado 2 (`0x21fbb68`): w0=0, state=-1, retorno false.
   - Epílogo `0x21fbc1c`–`0x21fbc24` RET. Helper de falha de null BL
     `0x1b88980` em `0x21fbc28`, alcançado via os cbz em `0x21fbb34`,
     `0x21fbbb4`, `0x21fbbd4` e `0x21fbbe0`. Nenhum BLR nesta janela.
   - Chamadas nomeadas (alvos de metadados do censo, verbatim):
     `UnityEngine.Object.op_Equality` (2x), `GameObject.get_activeInHierarchy`
     (2x), `QAAutoPlayUtils.WaitForGameObject` (1x),
     `QAAutoPlayUtils.TryClickOnGameObject` (1x),
     `GameObject.get_transform` (1x), `Transform.get_position` (1x),
     `QAAutoPlayUtils.SetPointerIndicatorPosition` (1x). Helpers sem
     alvo de metadados: `0x1b886e8` (1x), `0x1b8885c` (2x),
     `0x1b88694` (2x), `0x1b88980` (1x).
3. **file_offset** — re-derivado dos `metadata_targets` do censo DESTE
   filho: todos os 7 alvos com metadados dão delta `0x4000` (ex.:
   `0x3ccb8d8 − 0x3cc78d8`, `0x21fa9a8 − 0x21f69a8`). MoveNext: vaddr
   `0x21fbab4` → file_offset `0x21f7ab4`. Os file_offsets de `calls[]`
   foram copiados verbatim do censo.
4. **.cs do dono — EXISTE e foi lido** — `QAAutoPlayUtils.cs`
   (12.318 bytes, SHA
   `4736b274fb8fde52be6a133584f3e086fbcc370cc884236cd4fad9d967410e71`,
   re-verificado; **o mesmo arquivo do piloto**, mesmo SHA). O que ele
   mostra:
   - Classe `private sealed class <ClickOnGameObjectWhenPossible>d__2 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 112–147).
   - Campos com offsets recuperados: `<>1__state` (`int`, 0x10),
     `<>2__current` (`object`, 0x18), `gameObject` (`GameObject`,
     0x20) — batem com os acessos do desassembly (+0x10/+0x18/+0x20).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 133),
     `.ctor` (131), `Dispose` (145), `Reset` (142), ambos os
     `get_Current` (136, 139), ambas as propriedades `Current`
     (118, 124).
   - Função de início `ClickOnGameObjectWhenPossible()` (linhas
     391–392) com
     `[IteratorStateMachine(typeof(<ClickOnGameObjectWhenPossible>d__2))]`,
     assinatura `public static IEnumerator ClickOnGameObjectWhenPossible(GameObject gameObject)`.
   - Callees no mesmo arquivo: `WaitForGameObject` (linhas 428–429,
     `private static`, `[IteratorStateMachine]` →
     `<WaitForGameObject>d__7`), `TryClickOnGameObject` (linha 423,
     `public static bool`), `SetPointerIndicatorPosition` (linha 417,
     `public static void`).
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (0 ocorrências). O nome `ClickOnGameObjectWhenPossible(`
     ocorre 1 vez: na própria definição (linha 392) — nenhum chamador
     visível neste arquivo.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de espera, nenhum comportamento de
     término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
     factory/ctor, nenhuma evidência de que algo no jogo execute esta
     máquina.
5. **Fila (rev 2210)** — registro do filho lido em
   `tasks_main.json` (SHA `c1c36dfa…`): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.
6. **coroutines.jsonl (T032)** — (87.603 bytes, SHA `cd2f04fb…`):
   linha deste filho — owner `PWC.QA.Autoplay.QAAutoPlayUtils`,
   method `ClickOnGameObjectWhenPossible`, vaddr `0x21fbab4`, bytes
   376, `wait_calls: []`, `callee_count: 3` (os três callees nomeados
   do Assembly-CSharp: WaitForGameObject, TryClickOnGameObject,
   SetPointerIndicatorPosition). Não registra chamador nem scheduler.
7. **Especificação** — `specs_batch-22.json` (SHA `363eb118…`): o SHA
   do censo bate com o arquivo baixado.

## Checagem central (a)–(d)

- **(a) callees alcançam código de jogo?** PARCIAL (só a janela direta):
  callees nomeados são APIs UnityEngine-framework
  (`Object.op_Equality`, `GameObject.get_activeInHierarchy/get_transform`,
  `Transform.get_position`) e três helpers QA
  (`WaitForGameObject`, `TryClickOnGameObject`,
  `SetPointerIndicatorPosition`). Nenhum callee de namespace de jogo no
  Assembly-CSharp aparece na janela medida. NÃO fecha transitivamente:
  os corpos dos três helpers QA não foram medidos, e o helper
  `0x1b8885c` (2 sites, chamado após checagem de flag em `[x0,#0xe0]`)
  não está identificado.
- **(b) acionada por código de jogo ou só pelo harness de QA?** NÃO
  FECHA: nenhum chamador da função de início é visível (nome ocorre 1
  vez no arquivo do dono; 0 `StartCoroutine`; coroutines.jsonl não
  registra chamador). A função é `public static` — chamadores em
  qualquer lugar do assembly são possíveis e só seriam enumeráveis com
  `metadata_methods.jsonl` (404 no main).
- **(c) tipos/campos compartilhados com sistemas de jogo?** MISTO: o
  único campo público da máquina é um `GameObject` (tipo UnityEngine,
  linha 116, offset 0x20, confirmado pelo desassembly). A máquina lê o
  estado ativo e a posição do transform desse objeto e o clica: ela
  opera SOBRE um objeto do jogo via APIs UnityEngine — assunto da
  automação — mas não compartilha tipo ou campo próprio de sistema de
  jogo. Se isso conta como dependência compartilhada é questão de
  política de escopo, não resolvida por estes bytes.
- **(d) o motivo de exclusão bate com bytes + .cs?** SIM: namespace
  `PWC.QA.Autoplay`, callees diretos todos UnityEngine-framework ou QA,
  texto do motivo na fila — tudo concorda com a exclusão registrada. A
  exclusão não afirma nada sobre callees transitivos, chamadores ou o
  operando GameObject, que é exatamente onde a prova para.

## Divergências encontradas

**Uma, sobre `libil2cpp.so`** — idêntica à do filho 020013bd: a spec
registra `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
versioned; user PC/Drive only)". Esse caminho continua 404 (confirmado
por HEAD request nesta rodada), MAS o arquivo agora existe no repo em
`il2cpp_in/libil2cpp.so` (200 no main, commit d59ef7f3, SHA
`b63661fa…`). `libil2cpp.so` NÃO foi baixado nem usado nesta rodada.
`global-metadata.dat` e `metadata_methods.jsonl` continuam 404 no main
(confirmado por HEAD request nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — prova de corpo completo do MoveNext (`complete_body_proven:
  false`).
- **U2** — alcance transitivo dos três helpers QA (WaitForGameObject,
  TryClickOnGameObject, SetPointerIndicatorPosition) e da máquina
  `<WaitForGameObject>d__7` — corpos não medidos.
- **U3** — entrada/trigger: quem chama `ClickOnGameObjectWhenPossible`,
  se o enumerador é acionado como coroutine Unity, timing,
  parada/destruição do host. A função de início sozinha não
  certificaria a coroutine.
- **U4** — internos dos helpers, em especial `0x1b8885c` (2 sites,
  identidade desconhecida) e os helpers de init/write barrier/null
  (papéis assumidos pelo padrão, não provados aqui).
- **U5** — valor do float de .rodata (`0xb2f000+0xdfc`) passado a
  SetPointerIndicatorPosition; identidade em runtime do GameObject
  operando.
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta
  rodada; T024/T025 são blockers do aceite do pai.
- **U7** — fronteira QA/autoplay: nenhuma evidência de que algo no jogo
  execute esta máquina.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar o veredito

1. Resolução de call sites de `QAAutoPlayUtils.ClickOnGameObjectWhenPossible`
   (`metadata_methods.jsonl`, 404 no main) ou busca no call graph em
   `libil2cpp.so` (agora no repo em `il2cpp_in/`).
2. Desassembly dos três helpers QA e do MoveNext de
   `<WaitForGameObject>d__7` (censo 020013ce, vaddr `0x21fcbc8` segundo
   coroutines.jsonl), e identificação de `0x1b8885c`.
3. Revisão independente deste registro antes que o filho possa sair de
   pending.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, status, 94 instr., 18 taken, 1 RET, 15 calls) | `020013c9/census.json` | `30183ccb…` |
| Bytes + desassembly independente (94/94 endereços, 18 taken, 1 RET, 15 calls) | `020013c9/census.bin` | `9a032e5c…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `020013c9/QAAutoPlayUtils.cs` | `4736b274…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Linha T032 (vaddr, bytes, wait_calls, callee_count) | `batch-22/coroutines.jsonl` | `cd2f04fb…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-22.json` | `363eb118…` |
| Base (HEAD 5b583264, rev 2210, PR #204 aberta, libil2cpp.so em il2cpp_in/) | `batch-20-24/BASE_NOTE.md` | `b40c8fef…` |
