# Notas — T026/STATE_MACHINE/02001403 (filho 2/5 do lote 23)

Máquina: `<TestStorePackItemAsync_Internal>d__12`, typedef 5121, token
`0x02001403`, dono `PWC.QA.RTA.RTAStoreTester`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: `accept_exclusion_record`, `hidden_dependency_proof: PROVEN`.**
Este filho TEM bytes de MoveNext: janela de 14356 B, 3068 instruções
alcançáveis no censo, 633 chamadas inventariadas, dispatch de 28 estados
resolvido. A exclusão foi revista contra bytes medidos, o `.cs` do dono
e a cadeia de chamadores medida — e não esconde dependência exigida.
Não é um contrato de lifecycle: estados/transições/efeitos semânticos não
são certificados (U4). Este filho alcança **mais código de jogo** que o
filho 1 (ver § Checagem central) — cada alcance está listado com site, e
o porquê de nenhum deles ser uma dependência exigida escondida está
registrado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001403.json` (687.662 bytes,
   SHA `859313dc14ba17e98bcbf26caf8740a27b1995502574a94fca08c65e84611366`,
   re-verificado; **bate exatamente com a spec**). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29037, token `0x0600716e`, rid 29038,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22290fc`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x22290fc`, exclusive_stop `0x222c910`, 14356 bytes, capped
   false, `complete_body_proven: false`, `next_metadata_start`
   `0x222c910`. Fluxo: 3068 instruções alcançáveis, 3355 arestas
   (fallthrough 3005, taken 348, BR 1, RET 1), 633 chamadas (todas BL),
   `unknown_control: []`, `exception_edges_recovered: false`.
   O "bytes: 14356" da spec é o tamanho da janela (`.bin`), não do JSON
   (687.662 bytes) — sem divergência de conteúdo.
2. **Bin do censo** — `out/recon/t026-flow-census/02001403.bin`
   (14356 bytes, SHA
   `5703211a354d2fc39cf2e4d586626e34d7335ef35bbd773bf8ff402cf5be012a`,
   re-verificado; bate com `inspection.sha256`). Desmontado de forma
   independente com capstone 5.0.7, base `0x22290fc`.
3. **Desassembly independente (capstone)** — 3589 instruções em varredura
   linear vs 3068 alcançáveis no censo; todo endereço alcançável está na
   desmontagem, mas 521 slots em 13 corridas são decodificados e não
   alcançados pelo grafo do censo (ver § Divergências). Contagens:
   BL 642, BLR 0, B 396, B.cond 21, CBZ/CBNZ 215, TBZ/TBNZ 59, RET 1
   (em `0x222bf7c`), BR 1 (em `0x2229550`). Os 9 BLs a mais que o censo
   (642 vs 633) estão nas corridas não alcançáveis (`0x222b9b0`,
   `0x222b9bc`, `0x222b9ec`, `0x222b9fc`, `0x222c8c0`, `0x222c8c8`,
   `0x222c8f4`, `0x222c900`, `0x222c90c`) e **não** foram contados como
   chamadas. RET é nomeado separadamente e nunca contado como taken.
4. **Dispatch de estados (BR) resolvido** — `ldr w24, [x19]`
   (`0x2229518`), `cmp w24, #0x1b` (27, `0x2229534`),
   `b.hi #0x2229908` (default), `adr x9, #0x2229554`,
   `ldrh w10, [x8, x24, lsl #1]`, `add x9, x9, x10, lsl #2`,
   `br x9` (`0x2229550`). A tabela de 16 bits está em vaddr `0xB56698`
   (página efetiva do adrp `0xB56000`, em `.rodata`, add `#0x698`),
   lida do `il2cpp_in/libil2cpp.so` no offset de arquivo `0xB56698`
   (`.rodata`: vaddr == offset, delta 0) — **com o método corrigido
   após a correção do filho 1** (a página efetiva do ADRP, decodificação
   crua, não o imediato como offset). Entradas:
   `[0, 67, 79, 37, 134, 152, 85, 186, 49, 180, 30, 43, 146, 24, 73, 17,
   92, 158, 198, 114, 140, 192, 2962, 207, 61, 55, 458, 11]`. Alvos
   (alvo = `0x2229554` + half×4, cada um verificado como instrução real,
   todos blocos de restauração de awaiter — `ldr x8, [x19, #0x68/0x70/
   0x78/0x88]`): estado 0 → `0x2229554`, 1 → `0x2229660`,
   2 → `0x2229690`, 3 → `0x22295e8`, 4 → `0x222976c`, 5 → `0x22297b4`,
   6 → `0x22296a8`, 7 → `0x222983c`, 8 → `0x2229618`, 9 → `0x2229824`,
   10 → `0x22295cc`, 11 → `0x2229600`, 12 → `0x222979c`,
   13 → `0x22295b4`, 14 → `0x2229678`, 15 → `0x2229598`,
   16 → `0x22296c4`, 17 → `0x22297cc`, 18 → `0x222986c`,
   19 → `0x222971c`, 20 → `0x2229784`, 21 → `0x2229854`,
   22 → `0x222c39c`, 23 → `0x2229890`, 24 → `0x2229648`,
   25 → `0x2229630`, 26 → `0x2229c7c`, 27 → `0x2229580`,
   default → `0x2229908`. **27 dos 28 alvos NÃO estão no conjunto
   alcançável do censo** — só o estado 22 (`0x222c39c`) é alcançável.
5. **Chamadas (633, todas BL)** — 135 com `metadata_targets` resolvidos,
   498 sem. Resolvidos de jogo (todos com sites no `result.json`):
   `Game.Store.StoreManager.add_TryOverrideOnClaimItemSuccessAction`
   (site `0x2229a64`, vaddr `0x1d7c0b8`),
   `TryOverrideOnClaimSuccessDelegate..ctor` (`0x2229a58`,
   `0x1d8212c`), `PWC.Level.LevelConsumerAreaBase.GetImmediateChildrenItems`
   (3×, `0x227b1f8`), `PWC.Level.Maker.LevelMakerItemsMenuUtils.
   WillBeAnimatedToLevelMakerMenuWithNoPackName` (2×, `0x2376aa4`),
   `PWC.UGC.UGCManager.ToggleEditMode` (`0x222bd78`, `0x209a8f8`),
   `PWC.PWCUtils.GetRandomNumberInRange` (`0x222c24c`, `0x2083e3c`),
   `PazuCore.WindowManager.ShowClickBlocker` (7×, `0x1cb12dc`),
   `PazuCore.WindowManager.HideClickBlocker` (`0x2229bfc`, `0x1cb12f8`).
   Resolvidos QA: `RTAGameUtils` (`LoadSceneAsync` 4×,
   `GetCurrentWorldSceneName` 4×, `WaitUntilScenesLoadedAsync` 3×,
   `TryClickBackButtonAsync`, `WaitUntilSceneUnloadedAsync`,
   `GetAllWorldTypesSceneNames`, `IsSceneLoaded`), `RTAInput.TryClickAsync`
   (6×), `RTAInput.TrySwipeAsync`, `RTAStoreTester.TryClaimItem_Internal`
   (irmão 02001404), `RTAStoreTester.IsCurrentSceneAvatarMaker_Internal`,
   `RTALogger`, `RTAScreenCapturer.SaveScreenCaptureAsync` (7×),
   `RTATasksUtils.SafeDelayAsync` / `WaitUntilAsync`,
   `<>c__DisplayClass12_0.<TestStorePackItemAsync_Internal>
   g__ClickStoreButton|1` (irmão 020013fe). O resto é mscorlib/System/
   UnityEngine (`Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted/GetResult`
   9× cada, `String.Concat` 12×, `Debug.Log/LogError/LogWarning`,
   `Object.get_name/op_Equality/op_Inequality`).
6. **Não resolvidos caracterizados** — 4 veneers PLT (`0x3f939e0`,
   `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0` → `__cxa_*`, mesma resolução
   `.rela.plt` do filho 1); cluster `0x1b88xxx` (377 sites, thunks de
   runtime IL2CPP); 4 helpers genéricos de await `0x23ed9f4` (8 sites),
   `0x23ff114` (9), `0x23f8288` (10), `0x23ecd64` (1) — prólogos de 64 B
   byte-idênticos (`sub sp, sp, #0x120; stp x29, x30; ...; ldr x8, [x3,
   #0x38]`), mesma família do filho 1 (U1); 25 alvos gerenciados de
   aparência framework (U2), com prólogos corroborados pelo arquivo
   compartilhado `batch-23/unnamed_targets.json` (só-leitura) para
   `0x25baf74`, `0x2b2b114`, `0x2fc0e34`, `0x2fc0e64`, `0x2fda800`,
   `0x2fdf860`, `0x307bb90`, `0x307bdc0`.
7. **file_offset (re-derivado do próprio filho)** — todos os 135
   `metadata_targets` resolvidos têm `vaddr − file_offset = 0x4000`
   (sem exceção). MoveNext: vaddr `0x22290fc` → file_offset `0x22250fc`.
   Todos os 633 alvos de chamada estão no segmento RX, logo
   `file_offset = target − 0x4000` em `methods.move` e em `calls[]`.
8. **`.cs` do dono — cópia do arquivo lido no filho 1**
   (`RTAStoreTester.cs`, 10.211 bytes, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`).
   Classe `private struct <TestStorePackItemAsync_Internal>d__12 :
   IAsyncStateMachine` (linhas 180–214), campos `<>1__state` (182),
   `<>t__builder` (`AsyncTaskMethodBuilder<List<String>>`, 183),
   `item` (`Item`, 184), `parentDirectory` (185),
   `<>8__1` (`<>c__DisplayClass12_0`, 186), `itemIndex` (187),
   `<errors>5__2` (188), `<name>5__3` (189), `<directory>5__4` (190),
   `<logger>5__5` (191), `<unloadStoreSceneError>5__6` (192),
   `<>u__1` (`TaskAwaiter<String>`, 193), `<>u__2` (194),
   `<>u__3` (`TaskAwaiter<ValueTuple<String, List<String>>>`, 196),
   `<currentWorldSceneName>5__7` (197),
   `<>u__4` (`TaskAwaiter<Boolean>`, 198),
   `<isAvatarMakerPack>5__8` (199), `<isFoundABox>5__9` (200),
   `<deliverySystemDrone>5__10` (201), `<dropArea>5__11` (202),
   `<childItems>5__12` (203), `<childItem>5__13` (204),
   `<>7__wrap13` (205), `<bulkDataPack>5__15` (206); `MoveNext()` vazio
   (208), `SetStateMachine` com `[DebuggerHidden]` (211). Função de
   início `TestStorePackItemAsync_Internal(int itemIndex, Item item,
   string parentDirectory)` com
   `[AsyncStateMachine(typeof(<TestStorePackItemAsync_Internal>d__12))]`
   (linhas 274–275), `private static`, corpo vazio no Cpp2IL.
   **Zero menções a `StartCoroutine`/`StopCoroutine`.** Nenhum chamador
   dentro do arquivo (só a declaração). A display class
   `<>c__DisplayClass12_0` declara
   `<TestStorePackItemAsync_Internal>g__SetResponse|0` (o método para o
   qual o delegate de override aponta) e
   `g__ClickStoreButton|1` (máquina aninhada, irmã 020013fe).
9. **Chamador medido (checagem b)** — o censo do filho 1 (`02001402`,
   SHA `dd50e82c…`, re-verificado) contém a chamada site `0x222855c` →
   `0x2223fb4`, resolvida para
   `PWC.QA.RTA.RTAStoreTester.TestStorePackItemAsync_Internal`. Ou seja:
   a máquina é acionada **só pelo harness de QA** (o `StartTestAsync`,
   que por sua vez só é chamado pelo gerenciador RTA — ver registro do
   filho 1). A função de início é `private static`; nenhum chamador de
   código de jogo medido.
10. **Fila (rev 2210, `tasks_main.json`)** — registro do filho lido:
    estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
    `lease=null`, `review=null`, `scope.reason`: "Existing explicit
    QA/automation/lobby exclusion; retain inventory and review
    dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, 3068 instr., 633 chamadas | `out/recon/t026-flow-census/02001403.json` | `859313dc…` |
| Bytes MoveNext, SHA da janela | `out/recon/t026-flow-census/02001403.bin` | `5703211a…` |
| Desassembly independente, contagens, corridas | capstone 5.0.7 sobre o `.bin` (base `0x22290fc`) | — |
| Tabela de 16 bits do BR, prólogos dos alvos sem nome | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAStoreTester.cs` | `618880f5…` |
| Chamador `StartTestAsync` → `TestStorePackItemAsync_Internal` | `out/recon/t026-flow-census/02001402.json` | `dd50e82c…` |
| Prólogos corroborados (só-leitura) | `batch-23/unnamed_targets.json` | lido |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 23 | `specs_batch-23.json` | lido |

SHAs dos inputs externos fixados: `libil2cpp.so` `b63661fa…`
(**presente** no repo em `il2cpp_in/`, ver divergências);
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404).

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo?** Sim — e é o ponto central
  deste filho: `Game.Store.StoreManager.add_TryOverrideOnClaimItemSuccessAction`
  (assinatura de um evento do jogo), `PWC.Level.*`,
  `PWC.UGC.UGCManager.ToggleEditMode`, `PWC.PWCUtils`,
  `PazuCore.WindowManager` (8 sites). Mas todos são **chamadas PARA
  DENTRO de classes de jogo com escopo próprio e independente**: um teste
  de pacote da loja precisa carregar cenas, clicar em botões, consultar
  o mundo e ligar/desligar o modo de edição — dirigir os sistemas do
  jogo é a função do teste, não lógica de jogo escondida na máquina.
  Excluir a máquina não remove nenhuma dessas classes nem seus métodos
  do escopo exigido. A única aresta jogo→QA é a assinatura, em tempo de
  teste, do evento de sucesso de claim do `StoreManager`, cujo delegate
  aponta para um método QA que só ajusta estado local de teste (ver U7);
  o evento é do jogo e permanece em escopo exigido por si só.
- **(b) Quem aciona a máquina?** Só o harness de QA — medido: o
  `MoveNext` de `RTAStoreTester.<StartTestAsync>d__11` chama
  `TestStorePackItemAsync_Internal` (site `0x222855c`); o `StartTestAsync`
  por sua vez só é chamado por `RTAManager.<PerformTests_Internal>d__13`.
  Nenhum chamador de código de jogo medido. A máquina é
  `IAsyncStateMachine` (Task), não coroutine Unity (`StartCoroutine`:
  0 menções no arquivo do dono).
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Sim, como
  sujeitos do teste: `Item`, `DeliverySystemDrone`, `LevelDropArea`,
  `LevelItem`, `LevelPDBulkDataShopPack`, `StoreClaimItemCloudResponse`.
  São o pacote sob teste e os objetos do nível onde ele é reivindicado;
  nada no código exigido depende dos campos desta máquina — ela devolve
  `List<String>` (strings de erro) só ao chamador QA.
- **(d) O motivo registrado bate com bytes + `.cs`?** Sim: dono
  `PWC.QA.RTA`, orquestração de teste de pacote de loja nos bytes
  (carrega cenas, clica em botões da loja, reivindica o item, captura
  telas, coleta erros), cadeia de chamadores QA medida.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 4 helpers genéricos de await `0x23ed9f4` /
  `0x23ff114` / `0x23f8288` / `0x23ecd64` (28 sites). Resolve com
  `metadata_methods.jsonl`.
- **U2** — identidade de 25 alvos gerenciados sem nome + thunks de
  runtime `0x1b88xxx` sem nome (caracterizados, não identificados).
  Resolve com `metadata_methods.jsonl`.
- **U3** — cobertura do fluxo: 521 slots decodificados fora do conjunto
  alcançável do censo, incluindo 27 dos 28 alvos do BR e as corridas de
  continuação/epílogo + landing pads (notadamente `0x222b604..0x222ba04`,
  257 slots, e o fim da janela `0x222c848..0x222c90c`, 50 slots, cuja
  última instrução `0x222c90c bl #0x1914dc0` é o fim da janela).
- **U4** — semântica de lifecycle não certificada (por desenho: veredito
  de exclusão, não contrato).
- **U5** — offsets de campo do `.cs` citados como exibidos, não
  verificados contra metadados (ausentes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024 sem reconciliação, T025 parcial (blockers do aceite do pai).
- **U7** — contrato do lado do jogo do override de claim: a máquina
  constrói o delegate (site `0x2229a58`) e o assina no evento do
  `StoreManager` (site `0x2229a64`); o delegate aponta para
  `g__SetResponse|0` (QA, só ajusta estado local de teste, corpo vazio
  no Cpp2IL); o timing/argumentos exatos da invocação pelo `StoreManager`
  não foram medidos — é questão do contrato do `StoreManager`, não desta
  máquina.
- **U8** — cobertura global: 1 de 449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz 404 on main
   em `out/recon/il2cpp/libil2cpp.so` — o caminho está 404 mesmo, mas o
   arquivo **está no repo** em `il2cpp_in/libil2cpp.so` (commit d59ef7f3):
   74.680.624 bytes, SHA `b63661fa…` (confere com o SHA fixado).
   `global-metadata.dat` e `metadata_methods.jsonl` continuam 404.
2. **"bytes: 14356" da spec** é a janela de inspeção (`.bin`), não o JSON
   do censo (687.662 bytes). SHA do JSON bate exatamente — sem
   divergência de conteúdo.
3. **Censo × capstone**: 521 slots em 13 corridas decodificados pelo
   capstone mas fora do conjunto alcançável do censo. 7 corridas
   (158 slots) são os blocos de caso do BR; as outras 6 (363 slots) são
   código de continuação/epílogo não modelado e sequências uniformes de
   `b` (landing pads). 27 dos 28 alvos do BR são inalcançáveis no censo.
   O censo segue `bounded_flow_only` com `complete_body_proven: false` —
   a lacuna é documentada (U3), não disfarçada.
4. **BLs**: capstone 642 vs censo 633 — os 9 extras estão nas corridas
   não alcançáveis e não foram contados como chamadas.
5. **Método da tabela do BR**: lida no endereço correto já nesta rodada
   (`0xB56698`, `.rodata`, delta 0), com a correção estabelecida no
   filho 1 (página efetiva do ADRP, decodificação crua). Todos os 28
   alvos verificados como instruções reais.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro para
  certificação de lifecycle: ele revê a exclusão, não certifica
  lifecycle. Os unknowns U1/U2 (nomes de helpers), U3 (cobertura de
  fluxo) e U7 (contrato do override de claim) ficam registrados para
  re-checagem futura; nenhum deles, na evidência medida, indica lógica
  de jogo escondida atrás da exclusão — os alcances de jogo medidos são
  chamadas do teste para dentro de sistemas de jogo com escopo próprio.
