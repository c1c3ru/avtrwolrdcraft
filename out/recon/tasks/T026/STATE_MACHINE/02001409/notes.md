# Notas — T026/STATE_MACHINE/02001409 (filho 5/5 do lote 23)

Máquina: `<ResetWorld>d__13`, typedef 5127, token `0x02001409`,
dono `PWC.QA.RTA.RTAGameUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: `accept_exclusion_record`, `hidden_dependency_proof: PROVEN`.**
Este filho TEM bytes de MoveNext: janela de 804 B, 193 instruções
alcançáveis no censo, 44 chamadas inventariadas, dispatch por `cbz`
(entrada vs continuação) — **sem instrução BR e sem tabela de dispatch**,
e **sem nenhum callee resolvido em namespace de jogo**. A exclusão foi
revista contra bytes medidos, o `.cs` do dono e a cadeia de chamadores
medida — e não esconde dependência exigida. Não é um contrato de
lifecycle: estados/transições/efeitos semânticos não são certificados
(U3).

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001409.json` (45.940 bytes,
   SHA `d504664d63dcc9c288dae3a65efa8f9879d6f0d74ef2ba4fffa26c2aed9fd897`,
   re-verificado; **bate exatamente com a spec**). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29067, token `0x0600718c`, rid 29068,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2230448`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x2230448`, exclusive_stop `0x223076c`, 804 bytes, capped
   false, `complete_body_proven: false`, `next_metadata_start`
   `0x223076c`. Fluxo: 193 instruções alcançáveis, 205 arestas
   (fallthrough 189, taken 15, RET 1 — **sem BR**), 44 chamadas (todas
   BL), `unknown_control: []`, `exception_edges_recovered: false`.
   O "bytes: 804" da spec é o tamanho da janela (`.bin`), não do JSON
   (45.940 bytes) — sem divergência de conteúdo.
2. **Bin do censo** — `out/recon/t026-flow-census/02001409.bin`
   (804 bytes, SHA
   `7a191668404c29eb1866ac49326c22661e26495c838082442103a37844e4750e`,
   re-verificado; bate com `inspection.sha256`). Desmontado de forma
   independente com capstone 5.0.7, base `0x2230448`.
3. **Desassembly independente (capstone)** — 201 instruções em varredura
   linear vs 193 alcançáveis no censo; todo endereço alcançável está na
   desmontagem, mas 8 slots em 1 corrida são decodificados e não
   alcançados pelo grafo do censo (ver § Divergências). Contagens:
   BL 44, BLR 0, B 11, B.cond 1, CBZ/CBNZ 8, TBZ/TBNZ 3, RET 1
   (em `0x223069c`), **BR 0**. **BLs do capstone (44) == chamadas do
   censo (44)**: nenhum BL extra neste filho. RET é nomeado
   separadamente e nunca contado como taken.
4. **Dispatch de estados — sem tabela** — `ldr w8, [x19]` (campo
   `<>1__state`, `0x22304f8`), `cbz w8, #0x22305f4` (`0x2230508`): o
   caminho de entrada (estado 0) segue em frente; a continuação vai para
   `0x22305f4`. Não há instrução BR nem tabela de dispatch — a máquina é
   um método async de dois estados (entrada + continuação após o await).
   Guarda de inicialização estática em `0x2230458..0x22304e8`
   (`tbnz` sobre um byte de flag, 9 chamadas ao mesmo thunk de runtime
   `0x1b886e8`) só roda na primeira entrada. Nenhuma semântica de estado
   além dessa divisão por `cbz` é alegada.
5. **Chamadas (44, todas BL)** — 11 com `metadata_targets` resolvidos,
   33 sem. **Nenhuma resolvida em namespace de jogo.** Resolvidas QA:
   as 4 funções locais do mesmo arquivo —
   `<ResetWorld>g__DeleteUserData|13_0` (site `0x2230548`,
   vaddr `0x222fbc8`), `g__DisableFTUE|13_1` (`0x223054c`,
   `0x222fc48`), `g__DisableRateUs|13_2` (`0x2230550`, `0x222fd3c`),
   `g__DisablePromotionPopUp|13_3` (`0x2230554`, `0x222fdd0`) —
   e `RTAGameUtils.LoadSceneAsync` (site `0x2230578`, vaddr `0x221ea78`,
   máquina 02001408, filho 4 deste lote), aguardado via `<>u__1`
   (`TaskAwaiter<String>`). Resolvidas framework: `UnityEngine.Debug.Log`
   (2×), `System.Enum.ToString`, `System.String.Format`,
   `AsyncTaskMethodBuilder.SetResult` / `SetException`.
6. **Não resolvidos caracterizados** — 4 veneers PLT (`0x3f939e0`,
   `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0` → `__cxa_*`, mesma resolução
   `.rela.plt` do filho 1); cluster `0x1b88xxx` (23 sites, thunks de
   runtime IL2CPP); 7 alvos gerenciados de aparência framework (U1);
   2 stubs baixos `0x1914dc0` e `0x1c4d150` (U1). **Este filho não tem
   nenhum alvo não resolvido na zona gerenciada** (0 no bucket
   `0x2000000–0x2400000) e nenhum helper genérico de await a nomear —
   seu único await é o `LoadSceneAsync` resolvido.
7. **file_offset (re-derivado do próprio filho)** — os 11
   `metadata_targets` resolvidos têm `vaddr − file_offset = 0x4000`.
   MoveNext: vaddr `0x2230448` → file_offset `0x2230048`. Todos os 44
   alvos de chamada estão no segmento RX, logo
   `file_offset = target − 0x4000` em `methods.move` e em `calls[]`.
8. **`.cs` do dono — cópia do arquivo lido no filho 4**
   (`RTAGameUtils.cs`, 5.988 bytes, SHA
   `d013cdbdeea1882da7d7328f8b5f06e7a9205f75924e2dcfb601f0ffc04063fa`).
   Classe `public static class RTAGameUtils` (linha 3), namespace
   `PWC.QA.RTA` (linha 1). Classe `private struct <ResetWorld>d__13 :
   IAsyncStateMachine` (linhas 56–68), campos `<>1__state` (58),
   `<>t__builder` (`AsyncTaskMethodBuilder`, 59),
   `<>u__1` (`TaskAwaiter<String>`, 60); `MoveNext()` vazio (62),
   `SetStateMachine` com `[DebuggerHidden]` (65). Funções locais
   `internal static void` com corpo vazio: `g__DeleteUserData|13_0`
   (143), `g__DisableFTUE|13_1` (146), `g__DisablePromotionPopUp|13_3`
   (149), `g__DisableRateUs|13_2` (152). Função de início `ResetWorld()`
   com `[AsyncStateMachine(typeof(<ResetWorld>d__13))]`
   (linhas 168–169), `public static`, retorna `Task`, corpo vazio no
   Cpp2IL. **Zero menções a `StartCoroutine`/`StopCoroutine`.** Nenhum
   chamador dentro do arquivo (só a declaração). O mesmo arquivo declara
   `<LoadSceneAsync>d__7` (linhas 41–53) — o filho 4, revisto
   separadamente.
9. **Chamador medido (checagem b)** — o censo do filho 1 (`02001402`,
   SHA `dd50e82c…`, re-verificado) contém a chamada site `0x2227f00` →
   `0x2228fb8`, resolvida para `PWC.QA.RTA.RTAGameUtils.ResetWorld`
   (token `0x0600717a`, `method_definition_index` 29049), dentro do
   `MoveNext` de `RTAStoreTester.<StartTestAsync>d__11` — e o site foi
   **verificado como alcançável** no censo do chamador nesta rodada.
   Ou seja: a máquina é acionada **só pelo harness de QA** (o
   `StartTestAsync`, que por sua vez só é chamado pelo gerenciador RTA
   — ver registro do filho 1). Nenhum chamador de código de jogo medido.
10. **Fila (rev 2210, `tasks_main.json`)** — registro do filho lido:
    estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
    `lease=null`, `review=null`, `scope.reason`: "Existing explicit
    QA/automation/lobby exclusion; retain inventory and review
    dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, 193 instr., 44 chamadas | `out/recon/t026-flow-census/02001409.json` | `d504664d…` |
| Bytes MoveNext, SHA da janela | `out/recon/t026-flow-census/02001409.bin` | `7a191668…` |
| Desassembly independente, contagens, corrida | capstone 5.0.7 sobre o `.bin` (base `0x2230448`) | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAGameUtils.cs` | `d013cdde…` |
| Chamador `StartTestAsync` → `ResetWorld` (site alcançável) | `out/recon/t026-flow-census/02001402.json` | `dd50e82c…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 23 | `specs_batch-23.json` | lido |

SHAs dos inputs externos fixados: `libil2cpp.so` `b63661fa…`
(**presente** no repo em `il2cpp_in/`, ver divergências);
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404).

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo?** Não — nenhum callee resolvido
  está em namespace de jogo. As resolvidas são: as 4 funções locais QA
  do mesmo arquivo (`DeleteUserData`, `DisableFTUE`, `DisableRateUs`,
  `DisablePromotionPopUp` — métodos `internal static void`, não
  máquinas de estado), o starter QA `LoadSceneAsync` (máquina 02001408)
  e chamadas de framework/UnityEngine (`Debug.Log`, `String.Format`,
  `Enum.ToString`). Os não resolvidos são thunks de runtime, veneers
  `__cxa_*`, alvos de aparência framework e 2 stubs baixos — nenhum
  identificado como lógica de jogo (Assembly-CSharp).
- **(b) Quem aciona a máquina?** Só o harness de QA — medido: o
  `MoveNext` de `RTAStoreTester.<StartTestAsync>d__11` chama
  `ResetWorld` (site `0x2227f00`, alcançável); a cadeia completa é QA
  (`PerformTests_Internal` → `StartTestAsync` → `ResetWorld`).
  Nenhum chamador de código de jogo medido. A máquina é
  `IAsyncStateMachine` (Task), não coroutine Unity (`StartCoroutine`:
  0 menções no arquivo do dono).
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Não: a
  máquina carrega só um `TaskAwaiter<String>` e devolve `Task` (void) ao
  chamador QA. As funções locais que ela chama são helpers de reset QA
  no mesmo arquivo. Nada no código exigido depende dos campos desta
  máquina.
- **(d) O motivo registrado bate com bytes + `.cs`?** Sim: dono
  `PWC.QA.RTA`, orquestração de reset de mundo nos bytes (guarda de
  inicialização estática, as 4 funções locais de reset em sequência,
  `LoadSceneAsync` aguardado, mensagens de progresso via `Debug.Log` +
  `String.Format`), cadeia de chamadores QA medida.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de 17 alvos sem nome (7 de aparência framework,
  2 stubs baixos, thunks de runtime `0x1b88xxx`, veneers `__cxa_*`).
  Resolve com `metadata_methods.jsonl`. (Sem helper de await: o único
  await é o `LoadSceneAsync` resolvido.)
- **U2** — cobertura do fluxo: 8 slots decodificados fora do conjunto
  alcançável do censo (corrida uniforme de `b #0x22306c8`), consistente
  com landing pads de exceção não modelados
  (`exception_edges_recovered: False`).
- **U3** — semântica de lifecycle não certificada (por desenho: veredito
  de exclusão, não contrato).
- **U4** — offsets de campo do `.cs` citados como exibidos, não
  verificados contra metadados (ausentes).
- **U5 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024 sem reconciliação, T025 parcial (blockers do aceite do pai).
- **U6** — fronteira da máquina aguardada: esta máquina aguarda
  `LoadSceneAsync` (máquina 02001408, filho 4 deste lote,
  `accept_exclusion_record`, PROVEN). Este veredito cobre só o 02001409.
- **U7** — fronteira das funções locais: as 4 funções `g__*` são métodos
  `internal static void` no mesmo arquivo, não máquinas de estado nem
  filhos do T026; corpos vazios no Cpp2IL e bytes não revistos aqui.
- **U8** — cobertura global: 1 de 449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz 404 on main
   em `out/recon/il2cpp/libil2cpp.so` — o caminho está 404 mesmo, mas o
   arquivo **está no repo** em `il2cpp_in/libil2cpp.so` (commit d59ef7f3):
   74.680.624 bytes, SHA `b63661fa…` (confere com o SHA fixado).
   `global-metadata.dat` e `metadata_methods.jsonl` continuam 404.
2. **"bytes: 804" da spec** é a janela de inspeção (`.bin`), não o JSON
   do censo (45.940 bytes). SHA do JSON bate exatamente — sem
   divergência de conteúdo.
3. **Censo × capstone**: 8 slots em 1 corrida (`0x22306a8..0x22306c4`)
   decodificados pelo capstone mas fora do conjunto alcançável do censo
   — sequência uniforme de `b #0x22306c8` (landing pads). O censo segue
   `bounded_flow_only` com `complete_body_proven: false` — a lacuna é
   documentada (U2), não disfarçada.
4. **BLs**: capstone 44 == censo 44 — nenhum BL extra neste filho.
5. **Sem BR nem tabela de dispatch**: o dispatch de estados é um único
   `cbz` sobre `<>1__state` em `0x2230508` (entrada vs continuação). O
   enquadramento genérico "state dispatch" da spec não implica tabela
   de jump para esta máquina.
6. **Sem alvo gerenciado sem nome**: ao contrário dos irmãos, este filho
   não tem nenhum alvo não resolvido na zona gerenciada nem helper
   genérico de await — seu único await é o `LoadSceneAsync` resolvido.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro para
  certificação de lifecycle: ele revê a exclusão, não certifica
  lifecycle. Os unknowns U1 (nomes de alvos), U2 (cobertura de fluxo),
  U6 (máquina aguardada, já revista no filho 4) e U7 (funções locais)
  ficam registrados para re-checagem futura; nenhum deles, na evidência
  medida, indica lógica de jogo escondida atrás da exclusão.
