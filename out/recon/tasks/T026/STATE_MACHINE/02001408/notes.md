# Notas — T026/STATE_MACHINE/02001408 (filho 4/5 do lote 23)

Máquina: `<LoadSceneAsync>d__7`, typedef 5126, token `0x02001408`,
dono `PWC.QA.RTA.RTAGameUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: `accept_exclusion_record`, `hidden_dependency_proof: PROVEN`.**
Este filho TEM bytes de MoveNext: janela de 744 B, 179 instruções
alcançáveis no censo, 39 chamadas inventariadas, dispatch por `cbz`
(entrada vs continuação) — **sem instrução BR e sem tabela de dispatch**.
A exclusão foi revista contra bytes medidos, o `.cs` do dono e a cadeia
de chamadores medida — e não esconde dependência exigida. Não é um
contrato de lifecycle: estados/transições/efeitos semânticos não são
certificados (U4).

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001408.json` (39.561 bytes,
   SHA `c20d07ef9af7dd7d6e7d9d741224fb8f7ad02c515ead5b293d2f63a7d5fe63a7`,
   re-verificado; **bate exatamente com a spec**). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29065, token `0x0600718a`, rid 29066,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22300e4`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x22300e4`, exclusive_stop `0x22303cc`, 744 bytes, capped
   false, `complete_body_proven: false`, `next_metadata_start`
   `0x22303cc`. Fluxo: 179 instruções alcançáveis, 192 arestas
   (fallthrough 175, taken 16, RET 1 — **sem BR**), 39 chamadas (todas
   BL), `unknown_control: []`, `exception_edges_recovered: false`.
   O "bytes: 744" da spec é o tamanho da janela (`.bin`), não do JSON
   (39.561 bytes) — sem divergência de conteúdo.
2. **Bin do censo** — `out/recon/t026-flow-census/02001408.bin`
   (744 bytes, SHA
   `fc6f9542c0f41631cdaf8af3edc16d2574fcfd3e21609dcd7a53fbbc8017e4da`,
   re-verificado; bate com `inspection.sha256`). Desmontado de forma
   independente com capstone 5.0.7, base `0x22300e4`.
3. **Desassembly independente (capstone)** — 186 instruções em varredura
   linear vs 179 alcançáveis no censo; todo endereço alcançável está na
   desmontagem, mas 7 slots em 1 corrida são decodificados e não
   alcançados pelo grafo do censo (ver § Divergências). Contagens:
   BL 39, BLR 0, B 10, B.cond 1, CBZ/CBNZ 9, TBZ/TBNZ 3, RET 1
   (em `0x22302ec`), **BR 0**. **BLs do capstone (39) == chamadas do
   censo (39)**: nenhum BL extra neste filho. RET é nomeado
   separadamente e nunca contado como taken.
4. **Dispatch de estados — sem tabela** — `ldr w8, [x19]` (campo
   `<>1__state`, `0x223017c`), `cbz w8, #0x2230284` (`0x2230184`): o
   caminho de entrada (estado 0) segue em frente; a continuação vai para
   `0x2230284`. Não há instrução BR nem tabela de dispatch — a máquina é
   um método async de dois estados (entrada + continuação após o await).
   Guarda de inicialização estática em `0x22300f0..0x2230170`
   (`tbnz` sobre um byte de flag, 9 chamadas ao mesmo thunk de runtime
   `0x1b886e8`) só roda na primeira entrada. Nenhuma semântica de estado
   além dessa divisão por `cbz` é alegada.
5. **Chamadas (39, todas BL)** — 2 com `metadata_targets` resolvidos,
   37 sem. Resolvida de jogo: `PWC.GameSceneManager.LoadScene`
   (site `0x22301b4`, vaddr `0x20728d4` — o carregamento de cena sob
   teste). Resolvida QA:
   `PWC.QA.RTA.RTAGameUtils.WaitUntilScenesLoadedAsync`
   (site `0x2230208`, vaddr `0x221e880`, máquina 0200140d).
6. **Não resolvidos caracterizados** — 4 veneers PLT (`0x3f939e0`,
   `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0` → `__cxa_*`, mesma resolução
   `.rela.plt` do filho 1); cluster `0x1b88xxx` (25 sites, thunks de
   runtime IL2CPP); 1 helper genérico de await `0x23f6db0` (site
   `0x223027c`) — cabeça de 32 B
   (`sub sp, sp, #0x70; str x30; stp x24, x23; stp x22, x21; stp x20,
   x19; ldr x8, [x3, #0x38]`) da mesma família dos filhos 1–3 (U1);
   7 alvos gerenciados de aparência framework (U2); 2 stubs baixos
   `0x1914dc0` e `0x1c4d150` (U2).
7. **file_offset (re-derivado do próprio filho)** — os 2
   `metadata_targets` resolvidos têm `vaddr − file_offset = 0x4000`.
   MoveNext: vaddr `0x22300e4` → file_offset `0x222c0e4`. Todos os 39
   alvos de chamada estão no segmento RX, logo
   `file_offset = target − 0x4000` em `methods.move` e em `calls[]`.
8. **`.cs` do dono — baixado da main nesta rodada**
   (`RTAGameUtils.cs`, 5.988 bytes, SHA
   `d013cdbdeea1882da7d7328f8b5f06e7a9205f75924e2dcfb601f0ffc04063fa`).
   Classe `public static class RTAGameUtils` (linha 3), namespace
   `PWC.QA.RTA` (linha 1). Classe `private struct <LoadSceneAsync>d__7 :
   IAsyncStateMachine` (linhas 41–53), campos `<>1__state` (43),
   `<>t__builder` (`AsyncTaskMethodBuilder<String>`, 44),
   `sceneName` (45), `<>u__1` (`TaskAwaiter<String>`, 46);
   `MoveNext()` vazio (48), `SetStateMachine` com `[DebuggerHidden]`
   (51). Função de início `LoadSceneAsync(string sceneName)` com
   `[AsyncStateMachine(typeof(<LoadSceneAsync>d__7))]`
   (linhas 163–164), `public static`, retorna `Task<String>`, corpo
   vazio no Cpp2IL. **Zero menções a `StartCoroutine`/`StopCoroutine`.**
   Nenhum chamador dentro do arquivo (só a declaração). O mesmo arquivo
   declara `<ResetWorld>d__13` (linhas 56–68) — o filho 5, revisto
   separadamente.
9. **Chamador medido (checagem b)** — o censo do filho 2 (`02001403`,
   SHA `859313dc…`, re-verificado) contém 4 chamadas para
   `LoadSceneAsync` (vaddr `0x221ea78`): sites `0x222a9b8`, `0x222b1c4`,
   `0x222ae00`, `0x222a708`, todas dentro do `MoveNext` de
   `RTAStoreTester.<TestStorePackItemAsync_Internal>d__12`. Ou seja: a
   máquina é acionada **só pelo harness de QA** (o
   `TestStorePackItemAsync_Internal`, que por sua vez só é chamado pelo
   `StartTestAsync`, que por sua vez só é chamado pelo gerenciador RTA
   — ver registros dos filhos 1 e 2). Nenhum chamador de código de jogo
   medido.
10. **Fila (rev 2210, `tasks_main.json`)** — registro do filho lido:
    estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
    `lease=null`, `review=null`, `scope.reason`: "Existing explicit
    QA/automation/lobby exclusion; retain inventory and review
    dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, 179 instr., 39 chamadas | `out/recon/t026-flow-census/02001408.json` | `c20d07ef…` |
| Bytes MoveNext, SHA da janela | `out/recon/t026-flow-census/02001408.bin` | `fc6f9542…` |
| Desassembly independente, contagens, corrida | capstone 5.0.7 sobre o `.bin` (base `0x22300e4`) | — |
| Prólogo do alvo sem nome | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAGameUtils.cs` | `d013cdde…` |
| Chamadores `TestStorePackItemAsync_Internal` → `LoadSceneAsync` | `out/recon/t026-flow-census/02001403.json` | `859313dc…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 23 | `specs_batch-23.json` | lido |

SHAs dos inputs externos fixados: `libil2cpp.so` `b63661fa…`
(**presente** no repo em `il2cpp_in/`, ver divergências);
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404).

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo?** Sim:
  `PWC.GameSceneManager.LoadScene` (o carregamento de cena sob teste).
  Mas é uma **chamada PARA DENTRO de uma classe de jogo com escopo
  próprio e independente**: um teste de carregamento de cena precisa
  invocar o `LoadScene` do jogo e depois aguardar
  `WaitUntilScenesLoadedAsync` — dirigir o carregamento de cena do jogo
  é a função do teste, não lógica de jogo escondida na máquina. Excluir
  a máquina não remove a classe `GameSceneManager` nem seu método
  `LoadScene` do escopo exigido.
- **(b) Quem aciona a máquina?** Só o harness de QA — medido: 4 sites no
  `MoveNext` de `RTAStoreTester.<TestStorePackItemAsync_Internal>d__12`
  chamam `LoadSceneAsync` (vaddr `0x221ea78`); a cadeia completa é QA
  (`PerformTests_Internal` → `StartTestAsync` →
  `TestStorePackItemAsync_Internal` → `LoadSceneAsync`). Nenhum
  chamador de código de jogo medido. A máquina é `IAsyncStateMachine`
  (Task), não coroutine Unity (`StartCoroutine`: 0 menções no arquivo
  do dono).
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Não: a
  máquina carrega só o nome da cena (`string`) e aguarda
  `Task<String>`. Devolve `Task<String>` (o nome da cena) só ao
  chamador QA. Nada no código exigido depende dos campos desta máquina.
- **(d) O motivo registrado bate com bytes + `.cs`?** Sim: dono
  `PWC.QA.RTA`, orquestração de teste de carregamento de cena nos bytes
  (guarda de inicialização estática, `LoadScene` com o `sceneName`
  armazenado, await de `WaitUntilScenesLoadedAsync`), cadeia de
  chamadores QA medida.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade do helper genérico de await `0x23f6db0` (1 site).
  Resolve com `metadata_methods.jsonl`.
- **U2** — identidade de 19 alvos sem nome (7 de aparência framework,
  2 stubs baixos, thunks de runtime `0x1b88xxx`, veneers `__cxa_*`).
  Resolve com `metadata_methods.jsonl`.
- **U3** — cobertura do fluxo: 7 slots decodificados fora do conjunto
  alcançável do censo (corrida uniforme de `b #0x223031c`), consistente
  com landing pads de exceção não modelados
  (`exception_edges_recovered: False`).
- **U4** — semântica de lifecycle não certificada (por desenho: veredito
  de exclusão, não contrato).
- **U5** — offsets de campo do `.cs` citados como exibidos, não
  verificados contra metadados (ausentes).
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024 sem reconciliação, T025 parcial (blockers do aceite do pai).
- **U7** — fronteira da máquina aguardada: esta máquina aguarda
  `WaitUntilScenesLoadedAsync` (máquina 0200140d, callee resolvido) —
  lifecycle separado (outro worker do lote); este veredito cobre só o
  02001408.
- **U8** — cobertura global: 1 de 449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz 404 on main
   em `out/recon/il2cpp/libil2cpp.so` — o caminho está 404 mesmo, mas o
   arquivo **está no repo** em `il2cpp_in/libil2cpp.so` (commit d59ef7f3):
   74.680.624 bytes, SHA `b63661fa…` (confere com o SHA fixado).
   `global-metadata.dat` e `metadata_methods.jsonl` continuam 404.
2. **"bytes: 744" da spec** é a janela de inspeção (`.bin`), não o JSON
   do censo (39.561 bytes). SHA do JSON bate exatamente — sem
   divergência de conteúdo.
3. **Censo × capstone**: 7 slots em 1 corrida (`0x2230300..0x2230318`)
   decodificados pelo capstone mas fora do conjunto alcançável do censo
   — sequência uniforme de `b #0x223031c` (landing pads). O censo segue
   `bounded_flow_only` com `complete_body_proven: false` — a lacuna é
   documentada (U3), não disfarçada.
4. **BLs**: capstone 39 == censo 39 — nenhum BL extra neste filho.
5. **Sem BR nem tabela de dispatch**: o dispatch de estados é um único
   `cbz` sobre `<>1__state` em `0x2230184` (entrada vs continuação). O
   enquadramento genérico "state dispatch" da spec não implica tabela
   de jump para esta máquina.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro para
  certificação de lifecycle: ele revê a exclusão, não certifica
  lifecycle. Os unknowns U1/U2 (nomes de helpers), U3 (cobertura de
  fluxo) e U7 (máquina aguardada) ficam registrados para re-checagem
  futura; nenhum deles, na evidência medida, indica lógica de jogo
  escondida atrás da exclusão.
