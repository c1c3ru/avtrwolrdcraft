# Notas — T026/STATE_MACHINE/020013cc (lote 22, filho 5/5)

Máquina: `<MoveCameraToTheRight>d__4`, typedef 5066, token `0x020013cc`,
dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 2210, main
HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma
alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — a exclusão foi revista como registrada, mas
`hidden_dependency_proof` é NOT PROVEN, e neste filho o motivo é
concreto.** O MoveNext medido chama DIRETAMENTE código de jogo:
`PWC.CameraMovementClampper.TweenToXPosition` — com alvo X = 1000.0f
(decodificado dos bytes da instrução). A máquina anima a câmera através
do sistema de clamp de movimento do jogo. Tem ainda uma chamada direta
sem identificação (BL `0x2b2b114`). Nenhum contrato semântico de
lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` (SHA
   `32a1df68789fcc8bc588f6b9cdf9a84b5effcd54a9356340bfae0b1ee43c5fe7`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28824, token `0x06007099`, rid
   28825, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fc864`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: `0x21fc864..0x21fca0c`, 424 bytes, SHA
   `58dd62c51908c5c7efe3499ad30f7c3269ae70a7a6e61acfba17cc378bf43ed0`,
   `next_metadata_start 0x21fca0c`, `capped: false`,
   `complete_body_proven: false`. 106 instruções alcançáveis, 7 arestas
   taken, 1 RET, 17 chamadas.
2. **Bin + desassembly independente** — `census.bin` (424 bytes, SHA
   `58dd62c5…`, re-verificado contra o SHA da janela do censo),
   desmontado com capstone 5.0.7: 106/106 endereços batem com
   `reachable_addresses` do censo; 7 instruções de desvio batem com as
   7 arestas taken; 1 RET em `0x21fca04` (contado separadamente, nunca
   como taken); 17 chamadas batem com as 17 do censo (sites conferidos
   um a um).
   - Guardas de init de classe na entrada (BL `0x1b886e8` em
     `0x21fc888`–`0x21fc8b8`).
   - Despacho de estado: `0x21fc8c4 ldr w8,[x19,#0x10]`;
     `0x21fc8cc cmp w8,#1`; `0x21fc8d0 b.eq 0x21fc9f0` (state==1);
     `0x21fc8d4 cbnz w8,0x21fc9f8` (outros estados, incl. -1, retornam
     false).
   - Estado 0 (`0x21fc8d8`): state=-1; alocação de closure (BL
     `0x1b88970` + `System.Object..ctor` em `0x21fc8ec`/`0x21fc8f8`);
     build de um delegate `System.Action` (BL `0x1b88970` em
     `0x21fc944` + `System.Action..ctor` em `0x21fc960`); BL
     `PWC.CameraMovementClampper.TweenToXPosition 0x206d4bc` em
     `0x21fc984` com s0 = 1000.0f (`mov w8,#0x447a0000`; `fmov s0,w8`
     em `0x21fc970`–`0x21fc974`, decodificado dos bytes da instrução) e
     s1 = float de .rodata (`adrp 0xb30000`, `ldr s1,[x8,#0x110]` em
     `0x21fc968`–`0x21fc96c`, valor não lido);
     `Environment.get_StackTrace` (BL `0x339e360` em `0x21fc98c`);
     build dos argumentos do WaitFor (BL `0x2b2b114` em `0x21fc9c0`);
     BL `QAAutoPlayUtils.WaitFor 0x21f9880` em `0x21fc9d0`; resultado
     em Current (+0x18) com write barrier; state=1 e retorno true
     (`0x21fc9e4`–`0x21fc9ec`, `b 0x21fc9f4`). O store pré-indexado em
     `0x21fc9dc` (`str x1,[x0,#0x18]!`) rebasa x0 para this+0x18; o
     estado é escrito em `0x21fc9f4` com `str w8,[x19,#0x10]` (x19 não
     rebasado neste caminho).
   - Estado 1 (`0x21fc9f0`): state=-1, retorno false.
   - Epílogo `0x21fc9f8`–`0x21fca04` RET. Helper de falha de null BL
     `0x1b88980` em `0x21fca08`, alcançado via os cbz em `0x21fc8fc` e
     `0x21fc964`. Nenhum BLR nesta janela: o delegate é construído e
     entregue ao tween, não invocado aqui.
   - Chamada de código de jogo (alvo de metadados do censo, verbatim):
     `PWC.CameraMovementClampper.TweenToXPosition` (1x, `0x206d4bc`).
     Demais nomeados: `System.Object..ctor`, `System.Action..ctor`,
     `System.Environment.get_StackTrace`, `QAAutoPlayUtils.WaitFor`.
     Helpers sem alvo de metadados: `0x1b886e8` (6x), `0x1b88970`
     (3x), `0x1b88694` (1x), `0x1b88980` (1x) — e 1 site sem alvo e sem
     padrão de helper: `0x2b2b114` (`0x21fc9c0`).
3. **file_offset** — re-derivado dos `metadata_targets` do censo DESTE
   filho: todos os 5 alvos com metadados dão delta `0x4000` (ex.:
   `0x206d4bc − 0x20694bc`, `0x21f9880 − 0x21f5880`). MoveNext: vaddr
   `0x21fc864` → file_offset `0x21f8864`. Os file_offsets de `calls[]`
   foram copiados verbatim do censo.
4. **.cs do dono — EXISTE e foi lido** — `QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274…`, mesmo arquivo do piloto e dos filhos
   020013c9/020013ca/020013cb). O que ele mostra:
   - Classe `private sealed class <MoveCameraToTheRight>d__4 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 230–264).
   - Campos: só `<>1__state` (`int`, 0x10) e `<>2__current`
     (`object`, 0x18) — nenhum campo público. Bate com o desassembly
     (só +0x10/+0x18 acessados como campos da máquina).
   - A closure `<>c__DisplayClass4_0` (linhas 99–109) tem `didComplete`
     e os lambdas `<MoveCameraToTheRight>b__0` (linha 105) e
     `<MoveCameraToTheRight>b__1` (linha 107).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 250),
     `.ctor` (248), `Dispose` (262), `Reset` (259), ambos os
     `get_Current` (253, 256), ambas as propriedades `Current`
     (235, 241).
   - Função de início `MoveCameraToTheRight()` (linhas 414–415) com
     `[IteratorStateMachine(typeof(<MoveCameraToTheRight>d__4))]`,
     assinatura `public static IEnumerator MoveCameraToTheRight()`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (0 ocorrências). O nome `MoveCameraToTheRight(` ocorre 1
     vez como definição de função de início (linha 415); os nomes
     `<MoveCameraToTheRight>b__0/b__1` (linhas 105–107) pertencem à
     closure, não a chamadores — nenhum chamador visível neste arquivo.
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
   method `MoveCameraToTheRight`, vaddr `0x21fc864`, bytes 424,
   `wait_calls: ["CameraMovementClampper.TweenToXPosition"]`,
   `callee_count: 2` (os dois callees nomeados do Assembly-CSharp:
   TweenToXPosition, WaitFor). Não registra chamador nem scheduler.
7. **Especificação** — `specs_batch-22.json` (SHA `363eb118…`): o SHA
   do censo bate com o arquivo baixado.

## Checagem central (a)–(d)

- **(a) callees alcançam código de jogo?** NÃO FECHA: o MoveNext chama
  DIRETAMENTE `PWC.CameraMovementClampper.TweenToXPosition`
  (Assembly-CSharp, namespace PWC). Tem ainda uma chamada direta sem
  identificação (BL `0x2b2b114`). Uma reimplementação desta máquina
  precisaria do sistema de clamp de movimento da câmera do jogo.
- **(b) acionada por código de jogo ou só pelo harness de QA?** NÃO
  FECHA: nenhum chamador da função de início é visível (0
  `StartCoroutine`; coroutines.jsonl não registra chamador). A função é
  `public static` — chamadores em qualquer lugar do assembly são
  possíveis e só seriam enumeráveis com `metadata_methods.jsonl` (404
  no main).
- **(c) tipos/campos compartilhados com sistemas de jogo?** FECHA para
  a máquina em si: seus únicos campos são state e Current (nenhum campo
  público na classe, linhas 230–264). O acoplamento a sistemas de jogo
  é pela chamada direta a CameraMovementClampper, não por campos
  compartilhados — registrado em (a), não aqui.
- **(d) o motivo de exclusão bate com bytes + .cs?** SÓ PARCIALMENTE:
  namespace `PWC.QA.Autoplay` e texto do motivo na fila concordam com
  a exclusão registrada, e a máquina É automação de QA. Mas o motivo
  registrado não diz nada sobre o acoplamento direto a um sistema de
  jogo PWC (`CameraMovementClampper.TweenToXPosition`) que os bytes
  mostram. A exclusão documenta a proveniência QA; não estabelece que
  nenhuma dependência exigida esteja escondida atrás dela.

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
- **U2** — alcance transitivo do callee de código de jogo
  (TweenToXPosition) e do helper QA WaitFor — corpos não medidos. A
  chamada direta já prova o acoplamento; a extensão transitiva não foi
  medida.
- **U3** — entrada/trigger: quem chama `MoveCameraToTheRight`, se o
  enumerador é acionado como coroutine Unity, timing,
  parada/destruição do host. A função de início sozinha não
  certificaria a coroutine.
- **U4** — internos dos helpers (`0x1b886e8` 6x, `0x1b88970` 3x,
  `0x1b88694` 1x, `0x1b88980` 1x) e identidade de BL `0x2b2b114`.
- **U5** — valor do float de .rodata (`0xb30000+0x110`, parâmetro de
  duração do tween); qual lambda o `System.Action` construído em
  `0x21fc944`–`0x21fc960` envolve (o par `b__0`/`b__1` da closure é
  candidato pela forma do .cs, não provado pelos bytes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta
  rodada; T024/T025 são blockers do aceite do pai.
- **U7** — fronteira QA/autoplay: a máquina aciona diretamente o sistema
  de câmera do jogo; não está resolvido se esse movimento de câmera é
  parte do comportamento requerido do jogo ou só scaffolding de teste.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar o veredito

1. Desassembly da janela de TweenToXPosition (`0x206d4bc`) e resolução
   de BL `0x2b2b114` via `metadata_methods.jsonl` (404 no main).
2. Resolução de call sites de `QAAutoPlayUtils.MoveCameraToTheRight`
   (mesmo índice ausente) ou busca no call graph em `libil2cpp.so`
   (agora no repo em `il2cpp_in/`).
3. Decisão de escopo: o acoplamento de automação QA ao sistema de
   câmera do jogo está dentro ou fora da reimplementação exigida.
4. Revisão independente deste registro antes que o filho possa sair de
   pending.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, status, 106 instr., 7 taken, 1 RET, 17 calls) | `020013cc/census.json` | `32a1df68…` |
| Bytes + desassembly independente (106/106 endereços, 7 taken, 1 RET, 17 calls) | `020013cc/census.bin` | `58dd62c5…` |
| Classe/campos/closure/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `020013cc/QAAutoPlayUtils.cs` | `4736b274…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Linha T032 (vaddr, bytes, wait_calls, callee_count) | `batch-22/coroutines.jsonl` | `cd2f04fb…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-22.json` | `363eb118…` |
| Base (HEAD 5b583264, rev 2210, PR #204 aberta, libil2cpp.so em il2cpp_in/) | `batch-20-24/BASE_NOTE.md` | `b40c8fef…` |
