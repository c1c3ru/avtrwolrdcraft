# Notas — T026/STATE_MACHINE/02001402 (filho 1/5 do lote 23)

Máquina: `<StartTestAsync>d__11`, typedef 5120, token `0x02001402`,
dono `PWC.QA.RTA.RTAStoreTester`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: `accept_exclusion_record`, `hidden_dependency_proof: PROVEN`.**
Este filho TEM bytes de MoveNext (ao contrário do slot nulo do piloto):
janela de 6624 B, 1482 instruções alcançáveis no censo, 301 chamadas
inventariadas. A exclusão foi revista contra bytes medidos, o `.cs` do
dono e o chamador medido — e não esconde dependência exigida. Não é um
contrato de lifecycle: estados/transições/efeitos semânticos não são
certificados (U4).

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001402.json` (329.450 bytes,
   SHA `dd50e82c4bad80ddc3849a71c537189a1eea6558f3cbc8bfcaeb8a2caffe8a7a`,
   re-verificado; **bate exatamente com a spec**). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29035, token `0x0600716c`, rid 29036,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22275d8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x22275d8`, exclusive_stop `0x2228fb8`, 6624 bytes, capped
   false, `complete_body_proven: false`, `next_metadata_start`
   `0x2228fb8`. Fluxo: 1482 instruções alcançáveis, 1616 arestas
   (fallthrough 1457, taken 157, BR 1, RET 1), 301 chamadas (todas BL),
   `unknown_control: []`, `exception_edges_recovered: false`.
   O "bytes: 6624" da spec é o tamanho da janela (`.bin`), não do JSON
   (329.450 bytes) — sem divergência de conteúdo.
2. **Bin do censo** — `out/recon/t026-flow-census/02001402.bin`
   (6624 bytes, SHA
   `9f44963373692eba5b9233003d8c4c2f6cc63673242cd7e60c99dd0d8fa62780`,
   re-verificado; bate com `inspection.sha256`). Desmontado de forma
   independente com capstone 5.0.7, base `0x22275d8`.
3. **Desassembly independente (capstone)** — 1656 instruções em varredura
   linear vs 1482 alcançáveis no censo; todo endereço alcançável está na
   desmontagem, mas 174 slots em 8 corridas são decodificados e não
   alcançados pelo grafo do censo (ver § Divergências). Contagens:
   BL 304, BLR 0, B 151, B.cond 17, CBZ/CBNZ 90, TBZ/TBNZ 30, RET 1
   (em `0x2228b78`), BR 1 (em `0x2227928`). Os 3 BLs a mais que o censo
   (304 vs 301) estão nas corridas não alcançáveis (`0x2228a78`,
   `0x2228a80`, `0x2228fa8`) e **não** foram contados como chamadas.
   RET é nomeado separadamente e nunca contado como taken.
4. **Dispatch de estados (BR) resolvido — CORRIGIDO** — `ldr w29, [x19]`
   (`0x22278f8`), `cmp w29, #5` (`0x2227908`), `b.hi #0x2227bc4`
   (default), `adr x9, #0x222792c`, `ldrb w10, [x8, x29]`,
   `add x9, x9, x10, lsl #2`, `br x9` (`0x2227928`). A tabela de bytes
   está em vaddr `0xB56692` (página efetiva do adrp `0xB56000`, em
   `.rodata`, add `#0x692`), lida do `il2cpp_in/libil2cpp.so` no offset
   de arquivo `0xB56692` (`.rodata`: vaddr == offset, delta 0, pelos
   section headers ELF): bytes `[0, 124, 12, 18, 6, 160]`. Alvos (alvo =
   `0x222792c` + byte×4, cada um verificado como instrução real, todos
   blocos de restauração de awaiter — `ldr x8, [x19, #0x48/0x50/0x70]`,
   estado −1, branch): estado 0 → `0x222792c`, 1 → `0x2227b1c`,
   2 → `0x222795c`, 3 → `0x2227974`, 4 → `0x2227944`, 5 → `0x2227bac`.
   **Nenhum dos 6 alvos está no conjunto alcançável do censo** — o grafo
   do censo não resolve nenhum alvo do BR; só o default (`b.hi` →
   `0x2227bc4`) é alcançável. **Correção**: a primeira versão deste
   registro leu a tabela do endereço errado (`0x2d7d692`) por interpretar
   o imediato do adrp como offset de página; o capstone reporta a página
   efetiva do ADRP, e a decodificação crua da instrução (imm21 −5841
   páginas) dá página efetiva `0xB56000`. Ver `result.json`
   (`state_dispatch.note`) e § Divergências.
5. **Chamadas (301, todas BL)** — 61 com `metadata_targets` resolvidos,
   240 sem. Resolvidos Assembly-CSharp: `RTAStoreTester.CacheStoreDataItems`
   (`0x2222884`), `RTAStoreTester.StartTestAsync` (`0x2223af8`),
   `RTAStoreTester.TestStorePackItemAsync_Internal` (`0x2223fb4`),
   `RTAManager.IsActive` (2×, `0x2220cb4`), `RTAManager.GetDirectoryPath`
   (`0x2221f10`), `RTAGameUtils.ResetWorld` (`0x2228fb8`),
   `RTATaskCoroutineBridge.WaitEndOfFrame` (2×, `0x2235098`),
   `RTALogger..ctor` (`0x22339fc`), `RTALogger.Stop` (2×, `0x2233cc4`),
   `RTAErrorData..ctor` (`0x21fd67c`); o resto é mscorlib/System/
   UnityEngine (`Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted/GetResult`,
   `String.Concat/Format/Join/IsNullOrEmpty`, `Directory.Exists/Delete`,
   `Stopwatch`, `TimeSpan`, `Debug.Log/LogError`, `Object..ctor`).
   Único callee fora de QA: `PazuCore.WindowManager.HideClickBlocker`
   (5 sites, `0x1cb12f8`) — chamada folha de UI do jogo a partir do fluxo
   de teste; unidirecional QA→jogo; o `WindowManager` permanece em escopo
   exigido independentemente (ver U7).
6. **Não resolvidos caracterizados a partir do `.so` verificado** —
   4 veneers PLT (`0x3f939e0`, `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0`:
   `adrp x16; ldr x17, [x16, #off]; add x16, x16, #off; br x17`)
   resolvidos via `.rela.plt`/`.dynsym` para `__cxa_begin_catch`,
   `__cxa_end_catch`, `__cxa_allocate_exception`, `__cxa_throw`
   (runtime C++ de exceções, não código de jogo). Cluster `0x1b88xxx`
   (202 sites): thunks de runtime IL2CPP — amostrados `0x1b886e8`
   (`str x30, [sp, #-0x10]!; bl #0x1bc8270; dmb ish; ...; ret`, thunk de
   write-barrier) e a região `0x1b88980` (tabela densa de stubs).
   Restam sem nome: os dois helpers genéricos de await `0x23fef00` /
   `0x23f8074` (6 sites, prólogos byte-idênticos de 64 B — U1) e 15 alvos
   gerenciados de aparência framework (U2).
7. **file_offset (re-derivado do próprio filho)** — todos os 61
   `metadata_targets` resolvidos têm `vaddr − file_offset = 0x4000`
   (sem exceção). Confirmado pelos program headers ELF do
   `il2cpp_in/libil2cpp.so` (SHA verificado): segmento RX LOAD
   off `0x1910d6c`, vaddr `0x1914d6c`, delta `0x4000`. MoveNext:
   vaddr `0x22275d8` → file_offset `0x22235d8`. Todos os 301 alvos de
   chamada estão no segmento RX (`0x1914d6c..0x3f95d80`), logo
   `file_offset = target − 0x4000` em `methods.move` e em `calls[]`.
8. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAStoreTester.cs`
   (10.211 bytes, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`,
   baixado da main nesta rodada). Classe
   `private struct <StartTestAsync>d__11 : IAsyncStateMachine`
   (linhas 155–177), campos `<>1__state` (`int`, 157),
   `<>t__builder` (`AsyncTaskMethodBuilder<List<RTAErrorData>>`, 158),
   `items` (`List<ValueTuple<Int32, Item>>`, 160),
   `<stopWatch>5__2` (161), `<directory>5__3` (162),
   `<logger>5__4` (`RTALogger`, 163),
   `<notWorkingPacks>5__5` (`List<RTAErrorData>`, 164),
   `<>u__1` (`TaskAwaiter`, 165),
   `<>u__2` (`TaskAwaiter<List<RTAErrorData>>`, 166),
   `<itemDataIndex>5__6` (167), `<item>5__7` (`Item`, 168),
   `<packIdentifier>5__8` (169),
   `<>u__3` (`TaskAwaiter<List<String>>`, 170); `MoveNext()` vazio
   (172), `SetStateMachine` com `[DebuggerHidden]` (175). Função de
   início `StartTestAsync(List<ValueTuple<Int32, Item>> items = null)`
   com `[AsyncStateMachine(typeof(<StartTestAsync>d__11))]` (linhas
   271–272), corpo vazio no Cpp2IL. **Zero menções a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo.** Nenhum chamador
   de `StartTestAsync` dentro do arquivo (só a declaração, linha 272).
   Tipos de jogo compartilhados como sujeitos do teste: `Item`,
   `StoreData`, `LevelItem`, `DeliverySystemDrone`, `LevelDropArea`,
   `StoreClaimItemCloudResponse` (ver U7 e § .cs no result.json).
9. **Chamador medido (checagem b)** — o censo de
   `RTAManager.<PerformTests_Internal>d__13` (`020013f5`, SHA
   `37c6ee769afca35c1f94bfb470b718c836ece1bc16332719a405856750194988`,
   re-verificado; bate com a spec do lote 23) contém a chamada
   site `0x2222d2c` → `0x2223af8`, resolvida para
   `PWC.QA.RTA.RTAStoreTester.StartTestAsync`. Ou seja: a máquina é
   acionada **só pelo harness de QA** (o gerenciador RTA), não por código
   de jogo. Os demais callees Assembly-CSharp resolvidos nesse censo
   também são todos `PWC.QA.RTA.*`. O `RTAManager.cs` (3.509 bytes, SHA
   `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc`)
   foi baixado como cruzamento: não menciona `StartTestAsync` nem
   `RTAStoreTester` nas declarações (corpos vazios no Cpp2IL) — a prova
   do chamador vem do censo, não dele.
10. **Fila (rev 2210, `tasks_main.json`)** — registro do filho lido:
    estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
    `lease=null`, `review=null`, `scope.reason`: "Existing explicit
    QA/automation/lobby exclusion; retain inventory and review
    dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, 1482 instr., 301 chamadas | `out/recon/t026-flow-census/02001402.json` | `dd50e82c…` |
| Bytes MoveNext, SHA da janela | `out/recon/t026-flow-census/02001402.bin` | `9f449633…` |
| Desassembly independente, contagens, corridas | capstone 5.0.7 sobre o `.bin` (base `0x22275d8`) | — |
| Tabela de bytes do BR, veneers PLT, GOT, imports `__cxa_*`, program headers | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAStoreTester.cs` | `618880f5…` |
| Cruzamento RTAManager (declarações) | `RTAManager.cs` | `5f2db9b8…` |
| Chamador `PerformTests_Internal` → `StartTestAsync` | `out/recon/t026-flow-census/020013f5.json` | `37c6ee76…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 23 | `specs_batch-23.json` | lido |

SHAs dos inputs externos fixados: `libil2cpp.so` `b63661fa…`
(**presente** no repo em `il2cpp_in/`, ver divergências);
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404) — ambos confirmados por HEAD nesta rodada.

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo?** Resolvidos: só
  `PazuCore.WindowManager.HideClickBlocker` (5 sites), chamada folha de
  UI a partir do fluxo de teste QA→jogo; o `WindowManager` segue em
  escopo exigido por si só — a exclusão desta máquina não esconde nada
  sobre ele. Todo o resto resolvido é `PWC.QA.RTA.*`, mscorlib, System
  ou UnityEngine. Não resolvidos: veneers PLT → runtime C++ de exceções,
  thunks de runtime IL2CPP, 2 helpers genéricos de await (U1) e 15 alvos
  de aparência framework (U2) — nenhum identificado como lógica de jogo
  (Assembly-CSharp gameplay). Os 2 helpers de await têm prólogos
  idênticos e forma de chamada `(awaiter, state-machine)` típica de
  `AwaitUnsafeOnCompleted` genérico, mas o nome não é provado.
- **(b) Quem aciona a máquina?** Só o harness de QA — medido: o
  `MoveNext` de `RTAManager.<PerformTests_Internal>d__13` chama
  `StartTestAsync` (site `0x2222d2c`). Nenhum chamador de código de jogo
  medido. A máquina é `IAsyncStateMachine` (Task), não coroutine Unity
  (`StartCoroutine`: 0 menções no arquivo do dono).
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Sim, como
  sujeitos do teste: `Item`, `StoreData`, `LevelItem`,
  `DeliverySystemDrone`, `LevelDropArea`, `StoreClaimItemCloudResponse`,
  `StorePackItemBase`. São os dados sobre os quais o teste opera (itens
  e pacotes da loja); nada no código exigido depende dos campos desta
  máquina — ela devolve `List<RTAErrorData>` só ao chamador QA.
- **(d) O motivo registrado bate com bytes + `.cs`?** Sim: dono
  `PWC.QA.RTA`, orquestração de teste de loja nos bytes (aguarda
  `CacheStoreDataItems` / `TestStorePackItemAsync_Internal` /
  `ResetWorld`, apaga diretório de teste, registra via `RTALogger` /
  `Debug`), chamador QA medido.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos helpers genéricos de await `0x23fef00` /
  `0x23f8074` (6 sites). Resolve com `metadata_methods.jsonl`.
- **U2** — identidade de 15 alvos gerenciados sem nome + thunks de
  runtime `0x1b88xxx` sem nome (caracterizados, não identificados).
  Resolve com `metadata_methods.jsonl`.
- **U3** — cobertura do fluxo: 174 slots decodificados fora do conjunto
  alcançável do censo, incluindo **todos os 6 alvos do BR** (estados 0–5:
  `0x222792c`, `0x2227b1c`, `0x222795c`, `0x2227974`, `0x2227944`,
  `0x2227bac` — blocos de restauração de awaiter) e duas corridas
  uniformes de `b #0x2228eb4` (40 e 83 slots), consistentes com landing
  pads de exceção não modelados (`exception_edges_recovered: False`).
- **U4** — semântica de lifecycle não certificada (por desenho: veredito
  de exclusão, não contrato).
- **U5** — offsets de campo do `.cs` citados como exibidos, não
  verificados contra metadados (ausentes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024 sem reconciliação, T025 parcial (blockers do aceite do pai).
- **U7** — `HideClickBlocker`: único alcance a namespace de jogo;
  caracterizado como chamada folha QA→jogo; o `WindowManager` segue em
  escopo exigido por si só.
- **U8** — cobertura global: 1 de 449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz 404 on main
   em `out/recon/il2cpp/libil2cpp.so` — o caminho está 404 mesmo, mas o
   arquivo **está no repo** em `il2cpp_in/libil2cpp.so` (commit d59ef7f3):
   HEAD 200, 74.680.624 bytes, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`
   (confere com o SHA fixado). Usado só-leitura. `global-metadata.dat`
   e `metadata_methods.jsonl` continuam 404 (confirmado).
2. **"bytes: 6624" da spec** é a janela de inspeção (`.bin`), não o JSON
   do censo (329.450 bytes). SHA do JSON bate exatamente — sem
   divergência de conteúdo.
3. **Censo × capstone**: 174 slots em 8 corridas decodificados pelo
   capstone mas fora do conjunto alcançável do censo. As 3 corridas de
   blocos de caso (34 slots) são os alvos do BR; as duas corridas
   uniformes de `b #0x2228eb4` (40 e 83 slots) são consistentes com
   landing pads de exceção não modelados; o resto são blocos de
   continuação/epílogo. O censo segue `bounded_flow_only` com
   `complete_body_proven: false` — a lacuna é documentada (U3), não
   disfarçada.
4. **BLs**: capstone 304 vs censo 301 — os 3 extras estão nas corridas
   não alcançáveis e não foram contados como chamadas.
5. **Tabela do BR corrigida (transparência)**: a primeira versão deste
   registro leu a tabela de dispatch do endereço errado (`0x2d7d692`,
   bytes `[68, 248, 192, 3, 95, 214]`) por dois erros encadeados —
   interpretar o imediato do adrp como offset de página (o capstone
   reporta a página efetiva do ADRP; a decodificação crua dá página
   `0xB56000`) e um offset decimal errado no fetch por faixa. A tabela
   verdadeira está em vaddr/offset `0xB56692` (`.rodata`, delta 0),
   bytes `[0, 124, 12, 18, 6, 160]`, e **todos os 6 alvos são
   inalcançáveis no censo** (antes escrito, errado, 5/6 alcançáveis).
   O veredito e a prova não mudam: repousam na evidência de
   chamador/callees, não na tabela de dispatch. (Também corrigido no
   caminho: o fim do segmento RX é `0x3f95d80`, não `0x3f92d80` — soma
   mental errada; os alvos `0x3f939e0` etc. estão dentro do RX.)

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro para
  certificação de lifecycle: ele revê a exclusão, não certifica
  lifecycle. Os unknowns U1/U2 (nomes de helpers) e U3 (cobertura de
  fluxo) ficam registrados para re-checagem futura; nenhum deles, na
  evidência medida, indica lógica de jogo escondida atrás da exclusão.
