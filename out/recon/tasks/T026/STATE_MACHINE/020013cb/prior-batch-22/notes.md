# Notas — T026/STATE_MACHINE/020013cb (lote 22, filho 4/5)

Máquina: `<MoveCamera>d__3`, typedef 5065, token `0x020013cb`, dono
`PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma
alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — a exclusão foi revista como registrada, mas
`hidden_dependency_proof` é NOT PROVEN, e neste filho o motivo é
concreto, não só procedural.** O MoveNext medido chama DIRETAMENTE
código de jogo: `PWC.PWCUtils.GetCameraBounds` e
`PWC.CameraMovementClampper.TweenToXPosition`. A máquina lê os limites
da câmera do sistema de jogo e anima a câmera através do clamp de
movimento do jogo. Além disso ela invoca um delegate cujo alvo concreto
é desconhecido (BLR em `0x21fc71c`, campo `onLoopAction`) e tem uma
chamada direta sem identificação (BL `0x2b2b114`). Nenhum contrato
semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` (SHA
   `3dd359d2a6cee63a5f61abfebb82927fe9c6651381b7aed9e5168bcf5e7872d4`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28818, token `0x06007093`, rid
   28819, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fc528`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: `0x21fc528..0x21fc818`, 752 bytes, SHA
   `2978bffac34fba61663b515cf3e558f2bfc6bf5ead4bc96309d94f38b76326bc`,
   `next_metadata_start 0x21fc818`, `capped: false`,
   `complete_body_proven: false`. 188 instruções alcançáveis, 21
   arestas taken, 1 RET, 26 chamadas (25 BL + 1 BLR).
2. **Bin + desassembly independente** — `census.bin` (752 bytes, SHA
   `2978bffa…`, re-verificado contra o SHA da janela do censo),
   desmontado com capstone 5.0.7: 188/188 endereços batem com
   `reachable_addresses` do censo; 21 instruções de desvio batem com as
   21 arestas taken; 1 RET em `0x21fc810` (contado separadamente, nunca
   como taken); 26 chamadas batem com as 26 do censo (sites conferidos
   um a um, incluindo o BLR em `0x21fc71c` com alvo null no censo).
   - Entrada: `sub sp,sp,#0x70` com saves; guardas de init de classe
     (BL `0x1b886e8` em `0x21fc558`–`0x21fc594`, `0x21fc5f4`,
     `0x21fc64c`, `0x21fc730`).
   - Despacho de estado: `0x21fc5a0 ldr w8,[x19,#0x10]`;
     `0x21fc5a4 cmp w8,#1`; `0x21fc5a8 b.eq 0x21fc6e4` (state==1);
     `0x21fc5ac cbnz w8,0x21fc6dc` (outros estados, incl. -1, retornam
     false).
   - Estado 0 (`0x21fc5b0`): state=-1; alocação de closure (BL
     `0x1b88970` + `System.Object..ctor` em `0x21fc5c4`/`0x21fc5d0`);
     campo amount (+0x20) comparado com 0.0f (`ldr s0,[x19,#0x20]`;
     `fcmp s0,#0.0`; `b.eq 0x21fc6dc` em `0x21fc5d4`–`0x21fc5dc` —
     amount==0 retorna false); `Component.get_transform` (BL
     `0x3cc84a8` em `0x21fc61c`) + `Transform.get_position` (BL
     `0x3cd4584` em `0x21fc628`); `Camera.get_main` (BL `0x3ca4a80` em
     `0x21fc674`); BL `PWC.PWCUtils.GetCameraBounds 0x2081dbc` em
     `0x21fc6a8` (resultado nos limites, na pilha em sp+8); compares
     de float contra os limites (`b.le 0x21fc6f4`, `b.le 0x21fc720`);
     invoke do delegate `onLoopAction` — BLR x9 em `0x21fc71c`
     (x9=`[x8,#0x18]` method pointer, x0=`[x8,#0x40]` target,
     x1=`[x8,#0x28]`, carregados do campo em +0x28 em
     `0x21fc710`–`0x21fc718`) nos caminhos dentro do intervalo; build
     de um delegate `System.Action` (BL `0x1b88970` em `0x21fc754` +
     `System.Action..ctor` em `0x21fc770`) para o callback do tween; BL
     `PWC.CameraMovementClampper.TweenToXPosition 0x206d4bc` em
     `0x21fc790` com s0 = X calculado e s1 = float de .rodata (`adrp
     0xb30000`, `ldr s1,[x8,#0x110]` em `0x21fc778`–`0x21fc77c`, valor
     não lido); `Environment.get_StackTrace` (BL `0x339e360` em
     `0x21fc798`); build dos argumentos do WaitFor (BL `0x2b2b114` em
     `0x21fc7cc`); BL `QAAutoPlayUtils.WaitFor 0x21f9880` em
     `0x21fc7dc`; resultado em Current (+0x18) com write barrier;
     state=1 (`stur w0,[x19,#-8]` em `0x21fc7f4` — x19 rebasado para
     this+0x18 pelo store pré-indexado em `0x21fc7e0`); retorno true.
   - Estado 1 (`0x21fc6e4`): w0=0, state=-1, retorno false
     (`b 0x21fc7f8`).
   - Epílogo `0x21fc7f8`–`0x21fc810` RET. Helper de falha de null BL
     `0x1b88980` em `0x21fc814`, alcançado via os cbz em `0x21fc614`,
     `0x21fc620`, `0x21fc62c`, `0x21fc664` e `0x21fc774`.
   - Chamadas de código de jogo (alvos de metadados do censo, verbatim):
     `PWC.PWCUtils.GetCameraBounds` (1x, `0x2081dbc`),
     `PWC.CameraMovementClampper.TweenToXPosition` (1x, `0x206d4bc`).
     Demais nomeados: `System.Object..ctor`, `Component.get_transform`,
     `Transform.get_position`, `Camera.get_main`, `System.Action..ctor`,
     `System.Environment.get_StackTrace`, `QAAutoPlayUtils.WaitFor`.
     Helpers sem alvo de metadados: `0x1b886e8` (9x), `0x1b88970`
     (3x), `0x1b8885c` (1x, em `0x21fc694`), `0x1b88694` (1x),
     `0x1b88980` (1x) — e 1 site sem alvo e sem padrão de helper:
     `0x2b2b114` (`0x21fc7cc`).
3. **file_offset** — re-derivado dos `metadata_targets` do censo DESTE
   filho: todos os 9 alvos com metadados dão delta `0x4000` (ex.:
   `0x2081dbc − 0x207ddbc`, `0x206d4bc − 0x20694bc`,
   `0x21f9880 − 0x21f5880`). MoveNext: vaddr `0x21fc528` → file_offset
   `0x21f8528`. Os file_offsets de `calls[]` foram copiados verbatim do
   censo; o BLR tem `file_offset: null` (alvo desconhecido, sem alvo de
   metadados) e os helpers também (`file_offset: null`, sem alvo de
   metadados no censo).
4. **.cs do dono — EXISTE e foi lido** — `QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274…`, mesmo arquivo do piloto e dos filhos
   020013c9/020013ca). O que ele mostra:
   - Classe `private sealed class <MoveCamera>d__3 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 191–227).
   - Campos com offsets recuperados: `<>1__state` (`int`, 0x10),
     `<>2__current` (`object`, 0x18), `amount` (`float`, 0x20),
     `onLoopAction` (`Action`, 0x28) — batem com os acessos do
     desassembly (+0x10/+0x18/+0x20/+0x28; o BLR lê o delegate de
     +0x28).
   - A closure `<>c__DisplayClass3_0` (linhas 86–96) tem `didComplete`
     e os lambdas `<MoveCamera>b__0` (linha 92) e `<MoveCamera>b__1`
     (linha 94).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 213),
     `.ctor` (211), `Dispose` (225), `Reset` (222), ambos os
     `get_Current` (216, 219), ambas as propriedades `Current`
     (198, 204).
   - Função de início `MoveCamera()` (linhas 411–412) com
     `[IteratorStateMachine(typeof(<MoveCamera>d__3))]`, assinatura
     `public static IEnumerator MoveCamera(float amount, Action onLoopAction = null)`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (0 ocorrências). O nome `MoveCamera(` ocorre 1 vez como
     definição de função de início (linha 412); os nomes
     `<MoveCamera>b__0/b__1` (linhas 92–94) pertencem à closure, não a
     chamadores — nenhum chamador visível neste arquivo.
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
   method `MoveCamera`, vaddr `0x21fc528`, bytes 752,
   `wait_calls: ["CameraMovementClampper.TweenToXPosition"]`,
   `callee_count: 3` (os três callees nomeados do Assembly-CSharp:
   GetCameraBounds, TweenToXPosition, WaitFor). Não registra chamador
   nem scheduler.
7. **Especificação** — `specs_batch-22.json` (SHA `363eb118…`): o SHA
   do censo bate com o arquivo baixado.

## Checagem central (a)–(d)

- **(a) callees alcançam código de jogo?** NÃO FECHA: o MoveNext chama
  DIRETAMENTE `PWC.PWCUtils.GetCameraBounds` e
  `PWC.CameraMovementClampper.TweenToXPosition`, ambos Assembly-CSharp,
  namespace PWC. Invoca ainda um delegate de alvo concreto desconhecido
  (BLR em `0x21fc71c`, campo `onLoopAction`) e tem uma chamada direta
  sem identificação (BL `0x2b2b114`). Uma reimplementação desta máquina
  precisaria dos sistemas de limites de câmera e de clamp de movimento
  do jogo.
- **(b) acionada por código de jogo ou só pelo harness de QA?** NÃO
  FECHA: nenhum chamador da função de início é visível (0
  `StartCoroutine`; coroutines.jsonl não registra chamador). A função é
  `public static` — chamadores em qualquer lugar do assembly são
  possíveis e só seriam enumeráveis com `metadata_methods.jsonl` (404
  no main).
- **(c) tipos/campos compartilhados com sistemas de jogo?** SIM —
  COMPARTILHADO: os campos da máquina são `amount` (`float`, +0x20) e
  `onLoopAction` (`Action`, +0x28), e o código medido lê os limites da
  câmera de `PWC.PWCUtils` e aciona `PWC.CameraMovementClampper`. A
  máquina é o driver, pelo lado QA, do sistema de câmera do jogo — não
  uma rotina QA autocontida.
- **(d) o motivo de exclusão bate com bytes + .cs?** SÓ PARCIALMENTE:
  namespace `PWC.QA.Autoplay` e texto do motivo na fila concordam com
  a exclusão registrada, e a máquina É automação de QA. Mas o motivo
  registrado não diz nada sobre o acoplamento direto a sistemas de
  jogo PWC (`PWCUtils.GetCameraBounds`,
  `CameraMovementClampper.TweenToXPosition`) que os bytes mostram. A
  exclusão documenta a proveniência QA; não estabelece que nenhuma
  dependência exigida esteja escondida atrás dela.

## Divergências encontradas

**Uma, sobre `libil2cpp.so`** — idêntica à dos filhos anteriores: a
spec registra `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
versioned; user PC/Drive only)". Esse caminho continua 404 (confirmado
por HEAD request nesta rodada), MAS o arquivo agora existe no repo em
`il2cpp_in/libil2cpp.so` (200 no main, commit d59ef7f3, SHA
`b63661fa…`). `libil2cpp.so` NÃO foi baixado nem usado nesta rodada.
`global-metadata.dat` e `metadata_methods.jsonl` continuam 404 no main
(confirmado por HEAD request nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — prova de corpo completo do MoveNext (`complete_body_proven:
  false`).
- **U2** — alcance transitivo dos callees de código de jogo
  (GetCameraBounds, TweenToXPosition) e do helper QA WaitFor — corpos
  não medidos. A chamada direta já prova o acoplamento; a extensão
  transitiva não foi medida.
- **U3** — entrada/trigger: quem chama `MoveCamera`, se o enumerador é
  acionado como coroutine Unity, timing, parada/destruição do host. A
  função de início sozinha não certificaria a coroutine.
- **U4** — internos dos helpers (`0x1b886e8` 9x, `0x1b88970` 3x,
  `0x1b8885c` 1x, `0x1b88694` 1x, `0x1b88980` 1x) e identidade de BL
  `0x2b2b114`.
- **U5** — alvo concreto do delegate `onLoopAction` invocado em
  `0x21fc71c`; valor do float de .rodata (`0xb30000+0x110`); qual lambda
  o `System.Action` construído em `0x21fc754`–`0x21fc770` envolve (o
  par `b__0`/`b__1` da closure é candidato pela forma do .cs, não
  provado pelos bytes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta
  rodada; T024/T025 são blockers do aceite do pai.
- **U7** — fronteira QA/autoplay: a máquina aciona diretamente o sistema
  de câmera do jogo; não está resolvido se esse movimento de câmera é
  parte do comportamento requerido do jogo ou só scaffolding de teste.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar o veredito

1. Desassembly das janelas de GetCameraBounds (`0x2081dbc`) e
   TweenToXPosition (`0x206d4bc`), e resolução de BL `0x2b2b114` e do
   alvo do BLR via `metadata_methods.jsonl` (404 no main).
2. Resolução de call sites de `QAAutoPlayUtils.MoveCamera` (mesmo
   índice ausente) ou busca no call graph em `libil2cpp.so` (agora no
   repo em `il2cpp_in/`).
3. Decisão de escopo: o acoplamento de automação QA ao sistema de
   câmera do jogo está dentro ou fora da reimplementação exigida.
4. Revisão independente deste registro antes que o filho possa sair de
   pending.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, status, 188 instr., 21 taken, 1 RET, 26 calls) | `020013cb/census.json` | `3dd359d2…` |
| Bytes + desassembly independente (188/188 endereços, 21 taken, 1 RET, 26 calls) | `020013cb/census.bin` | `2978bffa…` |
| Classe/campos/closure/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `020013cb/QAAutoPlayUtils.cs` | `4736b274…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Linha T032 (vaddr, bytes, wait_calls, callee_count) | `batch-22/coroutines.jsonl` | `cd2f04fb…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-22.json` | `363eb118…` |
| Base (HEAD 5b583264, rev 2210, PR #204 aberta, libil2cpp.so em il2cpp_in/) | `batch-20-24/BASE_NOTE.md` | `b40c8fef…` |
