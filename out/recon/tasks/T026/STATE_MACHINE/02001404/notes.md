# Notas — T026/STATE_MACHINE/02001404 (filho 3/5 do lote 23)

Máquina: `<TryClaimItem_Internal>d__13`, typedef 5122, token `0x02001404`,
dono `PWC.QA.RTA.RTAStoreTester`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: `accept_exclusion_record`, `hidden_dependency_proof: PROVEN`.**
Este filho TEM bytes de MoveNext: janela de 4520 B, 1009 instruções
alcançáveis no censo, 202 chamadas inventariadas, dispatch de 6 estados
resolvido. A exclusão foi revista contra bytes medidos, o `.cs` do dono
e a cadeia de chamadores medida — e não esconde dependência exigida.
Não é um contrato de lifecycle: estados/transições/efeitos semânticos não
são certificados (U4).

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001404.json` (216.232 bytes,
   SHA `65f51a921b6387811d4d3ba4c72f1099f5269aee29d14caace44d4f3dc2b7631`,
   re-verificado; **bate exatamente com a spec**). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29039, token `0x06007170`, rid 29040,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x222cbac`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x222cbac`, exclusive_stop `0x222dd54`, 4520 bytes, capped
   false, `complete_body_proven: false`, `next_metadata_start`
   `0x222dd54`. Fluxo: 1009 instruções alcançáveis, 1077 arestas
   (fallthrough 990, taken 85, BR 1, RET 1), 202 chamadas (todas BL),
   `unknown_control: []`, `exception_edges_recovered: false`.
   O "bytes: 4520" da spec é o tamanho da janela (`.bin`), não do JSON
   (216.232 bytes) — sem divergência de conteúdo.
2. **Bin do censo** — `out/recon/t026-flow-census/02001404.bin`
   (4520 bytes, SHA
   `cdbf31c962239798a317abd78650528c4b948c00633fc822109d3f2548d343c0`,
   re-verificado; bate com `inspection.sha256`). Desmontado de forma
   independente com capstone 5.0.7, base `0x222cbac`.
3. **Desassembly independente (capstone)** — 1130 instruções em varredura
   linear vs 1009 alcançáveis no censo; todo endereço alcançável está na
   desmontagem, mas 121 slots em 5 corridas são decodificados e não
   alcançados pelo grafo do censo (ver § Divergências). Contagens:
   BL 202, BLR 0, B 108, B.cond 4, CBZ/CBNZ 50, TBZ/TBNZ 14, RET 1
   (em `0x222d8bc`), BR 1 (em `0x222ce1c`). **BLs do capstone (202) ==
   chamadas do censo (202)**: nenhum BL extra neste filho. RET é nomeado
   separadamente e nunca contado como taken.
4. **Dispatch de estados (BR) resolvido** — `ldr w8, [x19]`
   (`0x222cdf4`), `cmp w8, #5` (`0x222ce00`), `b.hi #0x222d0d4`
   (default), `adr x10, #0x222ce20`, `ldrb w11, [x9, x8]`,
   `add x10, x10, x11, lsl #2`, `br x10` (`0x222ce1c`). A tabela de
   bytes está em vaddr `0xB566D0` (página efetiva do adrp `0xB56000`, em
   `.rodata`, add `#0x6d0`), lida do `il2cpp_in/libil2cpp.so` no offset
   de arquivo `0xB566D0` (`.rodata`: vaddr == offset, delta 0) — com o
   método corrigido estabelecido no filho 1 (página efetiva do ADRP,
   decodificação crua). Bytes: `[0, 74, 57, 63, 51, 167]`. Alvos (alvo =
   `0x222ce20` + byte×4, cada um verificado como instrução real, todos
   blocos de restauração de awaiter — `ldr x8, [x19, #0x40/0x48]`):
   estado 0 → `0x222ce20`, 1 → `0x222cf48`, 2 → `0x222cf04`,
   3 → `0x222cf1c`, 4 → `0x222ceec`, 5 → `0x222d0bc`,
   default → `0x222d0d4`. **Nenhum dos 6 alvos está no conjunto
   alcançável do censo** — só o default é alcançável.
5. **Chamadas (202, todas BL)** — 27 com `metadata_targets` resolvidos,
   175 sem. Resolvidos de jogo: `Game.Store.StoreManager.ClaimItem`
   (site `0x222d68c`, vaddr `0x1d7329c` — a ação de claim sob teste),
   `Game.Store.StoreViewManager.FocusOnItem` (`0x222d4d0`,
   `0x1da19f4`), `PazuCore.WindowManager.ShowClickBlocker` (7×,
   `0x1cb12dc`). Resolvidos QA:
   `RTAInput.TryClickAsync`,
   `<TryClaimItem_Internal>g__TryClickClaimButton|13_2` (máquina aninhada,
   irmã 020013f9), `RTATasksUtils.SafeDelayAsync` / `WaitUntilAsync`
   (3×). O resto é mscorlib/System/UnityEngine (`Task.GetAwaiter`,
   `TaskAwaiter.get_IsCompleted/GetResult`, `String.Concat` 4×,
   `Object..ctor` 2×, `Object.op_Equality` 2×).
6. **Não resolvidos caracterizados** — 4 veneers PLT (`0x3f939e0`,
   `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0` → `__cxa_*`, mesma resolução
   `.rela.plt` do filho 1); cluster `0x1b88xxx` (126 sites, thunks de
   runtime IL2CPP); 2 helpers genéricos de await `0x23df094` (5 sites)
   e `0x23df2a8` (1 site) — prólogos de 64 B byte-idênticos
   (`sub sp, sp, #0xa0; str x30; ...; ldr x8, [x3, #0x38]`), mesma
   família dos filhos 1 e 2 (U1); 19 alvos gerenciados de aparência
   framework (U2).
7. **file_offset (re-derivado do próprio filho)** — todos os 27
   `metadata_targets` resolvidos têm `vaddr − file_offset = 0x4000`
   (sem exceção). MoveNext: vaddr `0x222cbac` → file_offset `0x2228bac`.
   Todos os 202 alvos de chamada estão no segmento RX, logo
   `file_offset = target − 0x4000` em `methods.move` e em `calls[]`.
8. **`.cs` do dono — cópia do arquivo lido no filho 1**
   (`RTAStoreTester.cs`, 10.211 bytes, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`).
   Classe `private struct <TryClaimItem_Internal>d__13 :
   IAsyncStateMachine` (linhas 216–235), campos `<>1__state` (218),
   `<>t__builder`
   (`AsyncTaskMethodBuilder<ValueTuple<String, List<String>>>`, 220),
   `itemIndex` (221), `<>8__1` (`<>c__DisplayClass13_0`, 222),
   `item` (`Item`, 223), `<>8__2` (`<>c__DisplayClass13_1`, 224),
   `<>u__1` (`TaskAwaiter<Boolean>`, 225), `<>u__2` (226),
   `<warnings>5__2` (227), `<error>5__3` (228); `MoveNext()` vazio
   (230), `SetStateMachine` com `[DebuggerHidden]` (233). Função de
   início `TryClaimItem_Internal(int itemIndex, Item item)` com
   `[AsyncStateMachine(typeof(<TryClaimItem_Internal>d__13))]`
   (linhas 277–278), `private static`, corpo vazio no Cpp2IL.
   **Zero menções a `StartCoroutine`/`StopCoroutine`.** Nenhum chamador
   dentro do arquivo (só a declaração).
9. **Chamador medido (checagem b)** — o censo do filho 2 (`02001403`,
   SHA `859313dc…`, re-verificado) contém a chamada site `0x2229b90` →
   `0x22240e0`, resolvida para
   `PWC.QA.RTA.RTAStoreTester.TryClaimItem_Internal`. Ou seja: a máquina
   é acionada **só pelo harness de QA** (o `TestStorePackItemAsync_Internal`,
   que por sua vez só é chamado pelo `StartTestAsync`, que por sua vez só
   é chamado pelo gerenciador RTA — ver registros dos filhos 1 e 2).
   A função de início é `private static`; nenhum chamador de código de
   jogo medido.
10. **Fila (rev 2210, `tasks_main.json`)** — registro do filho lido:
    estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
    `lease=null`, `review=null`, `scope.reason`: "Existing explicit
    QA/automation/lobby exclusion; retain inventory and review
    dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, 1009 instr., 202 chamadas | `out/recon/t026-flow-census/02001404.json` | `65f51a92…` |
| Bytes MoveNext, SHA da janela | `out/recon/t026-flow-census/02001404.bin` | `cdbf31c9…` |
| Desassembly independente, contagens, corridas | capstone 5.0.7 sobre o `.bin` (base `0x222cbac`) | — |
| Tabela de bytes do BR, prólogos dos alvos sem nome | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAStoreTester.cs` | `618880f5…` |
| Chamador `TestStorePackItemAsync_Internal` → `TryClaimItem_Internal` | `out/recon/t026-flow-census/02001403.json` | `859313dc…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 23 | `specs_batch-23.json` | lido |

SHAs dos inputs externos fixados: `libil2cpp.so` `b63661fa…`
(**presente** no repo em `il2cpp_in/`, ver divergências);
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404).

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo?** Sim:
  `Game.Store.StoreManager.ClaimItem` (a ação de claim sob teste),
  `Game.Store.StoreViewManager.FocusOnItem`,
  `PazuCore.WindowManager.ShowClickBlocker` (7×). Mas todos são
  **chamadas PARA DENTRO de classes de jogo com escopo próprio e
  independente**: um teste de claim precisa focar o item, clicar no botão
  de claim (via a máquina aninhada 020013f9) e invocar o `ClaimItem` do
  jogo — dirigir os sistemas do jogo é a função do teste, não lógica de
  jogo escondida na máquina. Excluir a máquina não remove nenhuma dessas
  classes nem seus métodos do escopo exigido.
- **(b) Quem aciona a máquina?** Só o harness de QA — medido: o
  `MoveNext` de `RTAStoreTester.<TestStorePackItemAsync_Internal>d__12`
  chama `TryClaimItem_Internal` (site `0x2229b90`); a cadeia completa é
  QA (`PerformTests_Internal` → `StartTestAsync` →
  `TestStorePackItemAsync_Internal` → `TryClaimItem_Internal`).
  Nenhum chamador de código de jogo medido. A máquina é
  `IAsyncStateMachine` (Task), não coroutine Unity (`StartCoroutine`:
  0 menções no arquivo do dono).
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Sim, como
  sujeitos do teste: `Item`, `StorePackItemBase`,
  `StoreClaimItemCloudResponse`. São o item sob teste de claim e a
  resposta da nuvem; nada no código exigido depende dos campos desta
  máquina — ela devolve `(error, warnings)` só ao chamador QA.
- **(d) O motivo registrado bate com bytes + `.cs`?** Sim: dono
  `PWC.QA.RTA`, orquestração de teste de claim nos bytes (foca o item,
  clica no botão de claim, chama `StoreManager.ClaimItem`, aguarda,
  coleta warnings/erro), cadeia de chamadores QA medida.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 2 helpers genéricos de await `0x23df094` /
  `0x23df2a8` (6 sites). Resolve com `metadata_methods.jsonl`.
- **U2** — identidade de 19 alvos gerenciados sem nome + thunks de
  runtime `0x1b88xxx` sem nome + `0x1c4d150` (caracterizados, não
  identificados). Resolve com `metadata_methods.jsonl`.
- **U3** — cobertura do fluxo: 121 slots decodificados fora do conjunto
  alcançável do censo, incluindo **todos os 6 alvos do BR** e a corrida
  uniforme de `b #0x222dc94` (88 slots), consistente com landing pads de
  exceção não modelados (`exception_edges_recovered: False`).
- **U4** — semântica de lifecycle não certificada (por desenho: veredito
  de exclusão, não contrato).
- **U5** — offsets de campo do `.cs` citados como exibidos, não
  verificados contra metadados (ausentes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024 sem reconciliação, T025 parcial (blockers do aceite do pai).
- **U7** — fronteira das máquinas aninhadas: esta máquina aguarda as
  máquinas de função local `g__EnsureClaimMade|13_1` (020013f8) e
  `g__TryClickClaimButton|13_2` (020013f9) — a segunda é callee resolvido
  (1 site); os lifecycles delas são filhos separados (outros workers
  do lote); este veredito cobre só o 02001404.
- **U8** — cobertura global: 1 de 449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz 404 on main
   em `out/recon/il2cpp/libil2cpp.so` — o caminho está 404 mesmo, mas o
   arquivo **está no repo** em `il2cpp_in/libil2cpp.so` (commit d59ef7f3):
   74.680.624 bytes, SHA `b63661fa…` (confere com o SHA fixado).
   `global-metadata.dat` e `metadata_methods.jsonl` continuam 404.
2. **"bytes: 4520" da spec** é a janela de inspeção (`.bin`), não o JSON
   do censo (216.232 bytes). SHA do JSON bate exatamente — sem
   divergência de conteúdo.
3. **Censo × capstone**: 121 slots em 5 corridas decodificados pelo
   capstone mas fora do conjunto alcançável do censo. 4 corridas
   (33 slots) são os blocos de caso do BR; a 5ª (88 slots) é uma
   sequência uniforme de `b #0x222dc94` (landing pads). Todos os 6 alvos
   do BR são inalcançáveis no censo. O censo segue `bounded_flow_only`
   com `complete_body_proven: false` — a lacuna é documentada (U3), não
   disfarçada.
4. **BLs**: capstone 202 == censo 202 — nenhum BL extra neste filho.
5. **Tabela do BR**: lida com o método corrigido (página efetiva do ADRP
   `0xB56000`, `.rodata`, delta 0). Todos os 6 alvos verificados como
   instruções reais.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro para
  certificação de lifecycle: ele revê a exclusão, não certifica
  lifecycle. Os unknowns U1/U2 (nomes de helpers), U3 (cobertura de
  fluxo) e U7 (máquinas aninhadas) ficam registrados para re-checagem
  futura; nenhum deles, na evidência medida, indica lógica de jogo
  escondida atrás da exclusão.
