# Notas — T026/STATE_MACHINE/020013ca (lote 22, filho 3/5)

Máquina: `<DragGameObjectTo>d__12`, typedef 5064, token `0x020013ca`,
dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 2210, main
HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma
alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — a exclusão foi revista como registrada, mas
`hidden_dependency_proof` é NOT PROVEN, e neste filho o motivo é
concreto, não só procedural.** O MoveNext medido chama DIRETAMENTE
código de jogo: `PWC.DragDropItemBase.remove/add_TryOverrideGetPointerPositionForDragAction`
e `LeanTween.value` / `LTDescr.setOnUpdate` / `LTDescr.setOnComplete`.
A máquina engancha/desengancha um delegate de override de drag num
componente de gameplay e anima esse componente com LeanTween. Uma
reimplementação desta máquina precisaria de DragDropItemBase e de
LeanTween. A exclusão registrada ("QA/automation/lobby") documenta a
proveniência QA, mas não estabelece que nenhuma dependência exigida
esteja escondida atrás dela. Nenhum contrato semântico de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` (SHA
   `f24e774fe8ccd910ee3d8c60fef12a3024258ab428f240217091ca8d9fee8b2a`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28812, token `0x0600708d`, rid
   28813, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fbc78`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: `0x21fbc78..0x21fc4dc`, 2.148 bytes, SHA
   `ab1fe151b46fc44e71aedc9ea9e295dd82b6cfc1c5f9f284f3ca6a2aa081ad47`,
   `next_metadata_start 0x21fc4dc`, `capped: false`,
   `complete_body_proven: false`. 537 instruções alcançáveis, 77
   arestas taken, 1 RET, 85 chamadas.
2. **Bin + desassembly independente** — `census.bin` (2.148 bytes, SHA
   `ab1fe151…`, re-verificado contra o SHA da janela do censo),
   desmontado com capstone 5.0.7: 537/537 endereços batem com
   `reachable_addresses` do censo; 77 instruções de desvio batem com as
   77 arestas taken; 1 RET em `0x21fc07c` (contado separadamente, nunca
   como taken; é o epílogo comum em `0x21fc064`–`0x21fc07c`, e o código
   continua depois dele até `0x21fc4d8`); 85 chamadas batem com as 85
   do censo (sites conferidos um a um). O desassembly completo está em
   `disasm.txt` neste diretório.
   - Guardas de init de classe na entrada: 17x BL `0x1b886e8` em
     `0x21fbca8`–`0x21fbd68`.
   - Despacho de estado em `0x21fbd74`: `ldr w8,[x19,#0x10]`;
     `0x21fbd78 cmp w8,#2`; `0x21fbd7c b.eq 0x21fc010` (state==2);
     `0x21fbd80 cmp w8,#1`; `0x21fbd84 b.eq 0x21fc020` (state==1);
     `0x21fbd88 cbnz w8,0x21fc060` (outros estados, incl. -1, retornam
     false).
   - Estado 0 (de `0x21fbd8c`): alocação da closure
     `<>c__DisplayClass12_0` (BL `0x1b88970` + `System.Object..ctor` em
     `0x21fbda0`/`0x21fbdac`); null check e active check do GameObject
     (`op_Equality` em `0x21fbe20`, `get_activeInHierarchy` em
     `0x21fbe3c`); `get_transform`/`get_position` (em `0x21fbe78`/
     `0x21fbe84`); BL `QAAutoPlayUtils.GetEventData 0x21fb0c4` em
     `0x21fbe94`; par remove/add do delegate no DragDropItemBase (BL
     `0x206b498` em `0x21fbf28`, BL `0x206b3fc` em `0x21fbf64`, cada um
     com um `TryOverrideGetPointerPositionDelegate..ctor` em
     `0x21fbf14`/`0x21fbf50`); BL `SetPointerIndicatorPosition
     0x21faa3c` em `0x21fbff0` (s2 = -1.0f, `fmov` em `0x21fbfe4`);
     Current=null (`str xzr,[x19,#0x18]!` em `0x21fbff4`, store
     pré-indexado que rebasa x19 para this+0x18) com write barrier;
     state=1 (`stur w0,[x19,#-8]` em `0x21fc008`, w0=1 em `0x21fc004`);
     retorno true (`b 0x21fc064`).
   - Estado 1 (`0x21fc020`): state=-1; null check da closure;
     `op_Equality` no GameObject (BL `0x3ccb8d8` em `0x21fc058`);
     corpo longo de `0x21fc080`: GetEventData, `Camera.get_main` (BL
     `0x3ca4a80` em `0x21fc0d0`), `WorldToScreenPoint` x2 (BL
     `0x3ca4854` em `0x21fc108`/`0x21fc134`), matemática de posição do
     item arrastado com float compares e float de .rodata (`adrp
     0xb30000`, `ldr s0,[x9,#0x30]` em `0x21fc370`–`0x21fc374`),
     segundo par remove/add no DragDropItemBase (BL `0x206b498` em
     `0x21fc290`, BL `0x206b3fc` em `0x21fc2cc`), `LeanTween.value` (BL
     `0x1c79634` em `0x21fc3bc`, s4 de .rodata `0xb30000+0x110` em
     `0x21fc39c`–`0x21fc3a0`), `LTDescr.setOnUpdate` (BL `0x1d941cc` em
     `0x21fc40c`) e `LTDescr.setOnComplete` (BL `0x1d93e90` em
     `0x21fc458`) com builds de delegate via BL `0x28837a8` (em
     `0x21fc3f4`) e `System.Action..ctor` (BL `0x32cd13c` em
     `0x21fc444`), `Environment.get_StackTrace` (BL `0x339e360` em
     `0x21fc460`), BL `0x2b2b114` em `0x21fc498`, BL
     `QAAutoPlayUtils.WaitFor 0x21f9880` em `0x21fc4b0`; resultado em
     Current (+0x18) com write barrier; state=2 (`stur w8,[x19,#-8]`
     em `0x21fc4c8`, w8=2); retorno true (`b 0x21fc064`).
   - Estado 2 (`0x21fc010`): w0=0, state=-1, retorno false.
   - Helpers de falha de null BL `0x1b88980` em `0x21fc4d4` e BL
     `0x1b88988` em `0x21fc4d8` — as duas últimas instruções da janela,
     alcançadas via os muitos sites cbz; a execução após `0x21fc4d8`
     está fora da janela e não foi medida. Nenhum BLR nesta janela: os
     delegates são construídos e entregues ao LeanTween/DragDropItemBase,
     não invocados aqui.
   - Chamadas de código de jogo (alvos de metadados do censo, verbatim):
     `PWC.DragDropItemBase.remove_TryOverrideGetPointerPositionForDragAction`
     (2x, `0x206b498`), `PWC.DragDropItemBase.add_TryOverrideGetPointerPositionForDragAction`
     (2x, `0x206b3fc`), `LeanTween.value` (1x, `0x1c79634`),
     `LTDescr.setOnUpdate` (1x, `0x1d941cc`), `LTDescr.setOnComplete`
     (1x, `0x1d93e90`). Demais nomeados: `System.Object..ctor`,
     `UnityEngine.Object.op_Equality` (3x), `GameObject.get_activeInHierarchy`,
     `GameObject.get_transform` (2x), `Transform.get_position` (2x),
     `QAAutoPlayUtils.GetEventData` (2x), `TryOverrideGetPointerPositionDelegate..ctor`
     (4x), `QAAutoPlayUtils.SetPointerIndicatorPosition`,
     `Camera.get_main`, `Camera.WorldToScreenPoint` (2x),
     `Component.get_gameObject`, `Object.op_Inequality`,
     `System.Action..ctor`, `System.Environment.get_StackTrace`,
     `QAAutoPlayUtils.WaitFor`. Helpers sem alvo de metadados:
     `0x1b886e8` (19x), `0x1b88970` (8x), `0x1b88694` (9x),
     `0x1b8885c` (9x), `0x1b88980` (1x), `0x1b88988` (1x) — e 7 sites
     sem alvo e sem padrão de helper: `0x25cc588` (`0x21fbe5c`),
     `0x25751c8` (`0x21fbed8`), `0x25256dc` (`0x21fbfe0`, `0x21fc1c4`),
     `0x25cbf8c` (`0x21fc204`), `0x28837a8` (`0x21fc3f4`),
     `0x2b2b114` (`0x21fc498`).
3. **file_offset** — re-derivado dos `metadata_targets` do censo DESTE
   filho: todos os 20 alvos distintos com metadados dão delta `0x4000`
   (ex.: `0x206b498 − 0x2067498`, `0x1c79634 − 0x1c75634`,
   `0x21f9880 − 0x21f5880`). MoveNext: vaddr `0x21fbc78` → file_offset
   `0x21f7c78`. Os file_offsets de `calls[]` foram copiados verbatim do
   censo.
4. **.cs do dono — EXISTE e foi lido** — `QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274…`, mesmo arquivo do piloto e do filho
   020013c9). O que ele mostra:
   - Classe `private sealed class <DragGameObjectTo>d__12 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 150–188).
   - Campos com offsets recuperados: `<>1__state` (`int`, 0x10),
     `<>2__current` (`object`, 0x18), `gameObject` (`GameObject`,
     0x20), `destination` (`Vector2`, 0x28), `durationInTarget`
     (`float`, 0x30), `<>8__1` (`<>c__DisplayClass12_0`, 0x38) — batem
     com os acessos do desassembly.
   - A closure `<>c__DisplayClass12_0` (linhas 37–63) tem
     `pointerPosition`, `camera`, `gameObject`, `destination`,
     `durationInTarget`, `eventData`, `dragItem` (`DragDropItemBase`,
     linha 45), `didComplete` e um `Action`, além dos lambdas
     `<DragGameObjectTo>b__1/b__2/b__3/b__4` e do local
     `g__TryGetDragItemPosition|0` (linha 59).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 174),
     `.ctor` (172), `Dispose` (186), `Reset` (183), ambos os
     `get_Current` (177, 180), ambas as propriedades `Current`
     (159, 165).
   - Função de início `DragGameObjectTo()` (linhas 394–395) com
     `[IteratorStateMachine(typeof(<DragGameObjectTo>d__12))]`,
     assinatura `public static IEnumerator DragGameObjectTo(GameObject gameObject, Vector2 destination, float durationInTarget = 0)`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (0 ocorrências). O nome `DragGameObjectTo(` ocorre 1
     vez: na própria definição (linha 395) — nenhum chamador visível
     neste arquivo.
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
   method `DragGameObjectTo`, vaddr `0x21fbc78`, bytes 2148,
   `wait_calls: ["LeanTween.value"]`, `callee_count: 9` (os nove
   callees nomeados do Assembly-CSharp: GetEventData, delegate .ctor,
   DragDropItemBase remove/add, SetPointerIndicatorPosition,
   LeanTween.value, LTDescr.setOnUpdate/setOnComplete, WaitFor). Não
   registra chamador nem scheduler.
7. **Especificação** — `specs_batch-22.json` (SHA `363eb118…`): o SHA
   do censo bate com o arquivo baixado.

## Checagem central (a)–(d)

- **(a) callees alcançam código de jogo?** NÃO FECHA — e na direção
  forte: o MoveNext chama DIRETAMENTE `PWC.DragDropItemBase`
  (remove/add do override de drag, 2 sites cada) e LeanTween
  (`value`, `setOnUpdate`, `setOnComplete`), todos Assembly-CSharp.
  Além disso, 7 sites de chamada não têm alvo de metadados e não
  estão identificados (`0x25cc588`, `0x25751c8`, `0x25256dc` x2,
  `0x25cbf8c`, `0x28837a8`, `0x2b2b114`) — qualquer um deles pode ser
  mais código de jogo. A máquina engancha/desengancha um delegate de
  override de posição do ponteiro num componente de drag do jogo e
  anima esse componente com LeanTween.
- **(b) acionada por código de jogo ou só pelo harness de QA?** NÃO
  FECHA: nenhum chamador da função de início é visível (nome ocorre 1
  vez no arquivo do dono; 0 `StartCoroutine`; coroutines.jsonl não
  registra chamador). A função é `public static` — chamadores em
  qualquer lugar do assembly são possíveis e só seriam enumeráveis com
  `metadata_methods.jsonl` (404 no main).
- **(c) tipos/campos compartilhados com sistemas de jogo?** SIM —
  COMPARTILHADO: os campos da máquina são `GameObject` (+0x20),
  `Vector2` destination (+0x28), `float` durationInTarget (+0x30) e a
  closure `<>c__DisplayClass12_0` (+0x38), cujo campo `dragItem` é um
  `DragDropItemBase` (linha 45 do .cs). A máquina opera sobre um item
  de drag do jogo através do sistema de drag-drop PWC, não apenas via
  APIs UnityEngine.
- **(d) o motivo de exclusão bate com bytes + .cs?** SÓ PARCIALMENTE:
  namespace `PWC.QA.Autoplay` e texto do motivo na fila concordam com
  a exclusão registrada, e a máquina É automação de QA. Mas o motivo
  registrado não diz nada sobre o acoplamento direto a sistemas de
  jogo PWC (DragDropItemBase, LeanTween) que os bytes mostram. A
  exclusão documenta a proveniência QA; não estabelece que nenhuma
  dependência exigida esteja escondida atrás dela — nestes bytes, uma
  dependência de sistema de jogo está diretamente visível.

## Divergências encontradas

**Uma, sobre `libil2cpp.so`** — idêntica à dos filhos 020013bd e
020013c9: a spec registra `out/recon/il2cpp/libil2cpp.so` como "404 on
main (not versioned; user PC/Drive only)". Esse caminho continua 404
(confirmado por HEAD request nesta rodada), MAS o arquivo agora existe
no repo em `il2cpp_in/libil2cpp.so` (200 no main, commit d59ef7f3, SHA
`b63661fa…`). `libil2cpp.so` NÃO foi baixado nem usado nesta rodada.
`global-metadata.dat` e `metadata_methods.jsonl` continuam 404 no main
(confirmado por HEAD request nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — prova de corpo completo do MoveNext (`complete_body_proven:
  false`).
- **U2** — alcance transitivo dos callees de código de jogo
  (DragDropItemBase add/remove, LeanTween.value/setOnUpdate/setOnComplete)
  e dos helpers QA — corpos não medidos. A chamada direta já prova o
  acoplamento; a extensão transitiva não foi medida.
- **U3** — entrada/trigger: quem chama `DragGameObjectTo`, se o
  enumerador é acionado como coroutine Unity, timing,
  parada/destruição do host. A função de início sozinha não
  certificaria a coroutine.
- **U4** — internos dos helpers (19x `0x1b886e8`, 9x `0x1b8885c`, 9x
  `0x1b88694`, 8x `0x1b88970`, `0x1b88980`/`0x1b88988`) e identidade dos
  6 endereços sem alvo de metadados (`0x25cc588`, `0x25751c8`,
  `0x25256dc`, `0x25cbf8c`, `0x28837a8`, `0x2b2b114`).
- **U5** — valores dos dois floats de .rodata (`0xb30000+0x30` e
  `0xb30000+0x110`), conteúdo em runtime da closure (qual
  DragDropItemBase, qual câmera) e alvos concretos dos delegates
  construídos para o LeanTween e para o override de drag.
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta
  rodada; T024/T025 são blockers do aceite do pai.
- **U7** — fronteira QA/autoplay: a máquina aciona diretamente sistemas
  de drag e tween do jogo; não está resolvido se esses efeitos são
  parte do comportamento requerido do jogo ou só scaffolding de teste.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar o veredito

1. Desassembly das janelas de DragDropItemBase add/remove
   (`0x206b3fc`/`0x206b498`), LeanTween.value (`0x1c79634`) e
   LTDescr.setOnUpdate/setOnComplete (`0x1d941cc`/`0x1d93e90`), e
   resolução dos 6 endereços sem alvo de metadados via
   `metadata_methods.jsonl` (404 no main).
2. Resolução de call sites de `QAAutoPlayUtils.DragGameObjectTo`
   (mesmo índice ausente) ou busca no call graph em `libil2cpp.so`
   (agora no repo em `il2cpp_in/`).
3. Decisão de escopo: o acoplamento de automação QA a sistemas de jogo
   (drag/tween) está dentro ou fora da reimplementação exigida.
4. Revisão independente deste registro antes que o filho possa sair de
   pending.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, status, 537 instr., 77 taken, 1 RET, 85 calls) | `020013ca/census.json` | `f24e774f…` |
| Bytes + desassembly independente (537/537 endereços, 77 taken, 1 RET, 85 calls) | `020013ca/census.bin` | `ab1fe151…` |
| Desassembly completo legível (537 linhas) | `020013ca/disasm.txt` | gerado nesta rodada a partir do .bin |
| Classe/campos/closure/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `020013ca/QAAutoPlayUtils.cs` | `4736b274…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Linha T032 (vaddr, bytes, wait_calls, callee_count) | `batch-22/coroutines.jsonl` | `cd2f04fb…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-22.json` | `363eb118…` |
| Base (HEAD 5b583264, rev 2210, PR #204 aberta, libil2cpp.so em il2cpp_in/) | `batch-20-24/BASE_NOTE.md` | `b40c8fef…` |
