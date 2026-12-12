# Notas — T026/STATE_MACHINE/020000dc (filho 1/5 do lote 20)

Máquina: `<CleanupDemoLobbyAsync>d__5`, typedef 218, token `0x020000dc`,
dono `LobbyHelloWorld`. Base: fila revisão 2210, main HEAD `5b583264`,
filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: `accept_exclusion_record`.** Este registro revê a exclusão
registrada contra bytes medidos e o `.cs` do dono, e registra a prova
limitada (bounded) de que nenhuma dependência exigida se esconde atrás
da exclusão. **Não é um contrato de lifecycle**: nenhum estado,
transição, yield, término/erro/cancelamento ou fronteira temporal é
certificado. O aceite do pai para certificação de lifecycle NÃO está
atendido por este registro — e não é alegado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020000dc.json`
   (67.517 bytes, SHA `5e6274097ec41e6b93ec61102d858d65b7e63a209a1f04091db13264538eff6b`,
   confere exatamente com a spec; o campo `bytes: 1268` da spec é o
   `inspection.bytes`, não o tamanho do arquivo JSON — ver D2):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, 295 instruções alcançáveis, 62 calls,
   328 instruction edges, `unknown_control: 0`,
   `exception_edges_recovered: false`, `complete_body_proven: false`.
   Método MoveNext: `method_definition_index` 1969, token `0x060007b2`,
   rid 1970, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x20ecb08`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x20ecb08`, exclusive stop `0x20ecffc`, 1268 bytes, SHA
   `3e4dd2c7c4d128198aca849850c1923f7c09a120a9b1a854cbcd723dc2717e9f`,
   `next_metadata_start` `0x20ecffc`, `capped: false`.
2. **`.bin` do censo** — `out/recon/t026-flow-census/020000dc.bin`
   (1268 bytes, SHA `3e4dd2c7…`, confere com `inspection.sha256`).
   Re-desmontado de forma independente com capstone 5.0.7 (AArch64 LE):
   317 instruções na janela; as 295 do censo batem exatamente; as 22
   restantes são o bloco `0x20ecf00–0x20ecf54` (22× `b #0x20ecf58`),
   presente no `.bin` mas FORA do conjunto alcançável do censo
   (ver U5/D3). Contagem strict no conjunto alcançável: 39 branches
   (tbnz 1, cbz 15, b.eq 2, b.ne 3, b 6, tbz 3, cbnz 5, b.ls 4) e
   RET separado: exatamente 1, em `0x20ece74` — RET nunca contado
   como taken. Dispatch de estado observado: `tbnz` em `0x20ecb24`
   para `0x20ecba8` (primeiro branch da janela). Região de
   landing-pad/exceção: `0x20ece64–0x20ecffc`, com `SetException`
   (AsyncTaskMethodBuilder) chamado em `0x20ecfc0`.
3. **Calls — todos re-verificados** — os 62 call sites do censo foram
   confirmados pelo capstone (60 BL + 2 BLR, sites e alvos idênticos;
   todo BL/BLR desmontado na janela está na lista do censo). Alvos
   nomeados por metadados (10): `AuthenticationService.get_Instance`
   (Unity.Services.Authentication), `LobbyService.get_Instance`
   (Unity.Services.Lobbies), `String.Equals`, `String.Concat`,
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncTaskMethodBuilder.SetResult`, `AsyncTaskMethodBuilder.SetException`,
   `Debug.Log`. Nenhum namespace PWC, nenhum tipo de jogo
   Assembly-CSharp. Os 2 calls Unity.Services são a superfície SDK do
   próprio demo de lobby (login anônimo + serviço de lobby) — dentro
   da exclusão de lobby registrada, não código de jogo.
   Alvos sem nome caracterizados por sonda somente-leitura no `.so`
   do repo (ver item 5): helpers de runtime il2cpp no cluster
   `0x1b88xxx`/`0x1b7ba44` (trampolins; `0x1b886e8` lazy class init e
   `0x1b88694` write barrier batem com os helpers identificados no
   piloto), 4 stubs PLT no tail de exceção, 2 funções gerenciadas sem
   nome no tail de exceção (`0x24d0d70`, `0x1c4d150` — esta última
   corroborada como infra compartilhada de landing-pad nos contratos
   do lote 01, 0200095e/0200156a/0200092b) e 1 alvo BL que não
   desmonta como código no `.so` fixado (`0x1914dc0`, site `0x20ecff8`,
   ver U4).
4. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/LobbyHelloWorld.cs`
   (2.701 bytes, 88 linhas, SHA
   `b2d245fa794e69800cb3280035180a019779e388234456b7c1871ff1ef877f20`):
   - Classe `public class LobbyHelloWorld : MonoBehaviour` (linha 3),
     namespace global (nenhum namespace PWC).
   - Máquina `private struct <CleanupDemoLobbyAsync>d__5 :
     IAsyncStateMachine` (linhas 5–17). Campos com offsets
     RECUPERADOS: `<>1__state` int 0x0, `<>t__builder`
     AsyncTaskMethodBuilder 0x8, `<>4__this` LobbyHelloWorld 0x20,
     `<>u__1` TaskAwaiter 0x28. `MoveNext()` (linha 14) vazio;
     `SetStateMachine` (linha 17) com `[DebuggerHidden]`, vazio.
   - Campos do dono: `newLobbyName` string, `maxPlayers` int,
     `isPrivate` bool, `currentLobby` do tipo SDK
     `Unity.Services.Lobbies.Lobby` — nenhum tipo de sistema de jogo.
   - Funções de início (corpos vazios no Cpp2IL):
     `CleanupDemoLobbyAsync()` (76–77),
     `ExecuteLobbyDemoAsync()` (79–80),
     `GetPlayerFromAnonymousLoginAsync()` static Task<Player> (82–83),
     `Start()` (85–86, método de lifecycle Unity). Nenhum
     `StartCoroutine` no arquivo (métodos async, não coroutines);
     nenhum caller em código de jogo visível no arquivo.
   - O que ele **não** mostra: nenhum comportamento de MoveNext,
     nenhum valor de estado, nenhuma ordem de yield, nenhum
     comportamento de término/erro/cancelamento/Dispose/Current/Reset.
5. **`libil2cpp.so` no repo — usado somente-leitura** — a spec diz
   404 em `out/recon/il2cpp/libil2cpp.so` (DESATUALIZADO, ver D1): o
   arquivo ESTÁ no main em `il2cpp_in/libil2cpp.so` (commit d59ef7f3,
   74.680.624 bytes, SHA `b63661fa…`, HTTP 206, magic ELF `7f 45 4c 46`,
   program headers lidos). O caminho antigo continua 404 (confirmado).
   `global-metadata.dat` e `metadata_methods.jsonl` continuam 404
   (confirmado). Uso nesta rodada, tudo por range-fetch:
   - Bytes do `.so` em MoveNext (primeiros 128 B) idênticos ao
     `census.bin` (SHA `59aa328e…`) — o build do `.so` é o mesmo do censo.
   - Prólogos dos 16 alvos sondados (128 B cada, `probe_*.bin`):
     helpers runtime, stubs PLT, funções `0x24d0d70`/`0x1c4d150`.
   - Spot checks em `.text` (`0x1920000`, `0x1a00000`, `0x2000000`)
     desmontam normalmente — só o prefixo do segmento RX não
     desmonta (ver U4).
   - Delta de segmento: RX LOAD off `0x1910d6c`, vaddr `0x1914d6c`,
     delta `0x4000` — confirma o delta dos metadados.
   - GOT dos stubs PLT: página `0x422f000` não coberta por nenhum
     PT_LOAD do `.so` (segmentos RW terminam em `0x4220bd8` e recomeçam
     em `0x4234bd8`); bytes no offset ingênuo são zeros de gap
     entre segmentos — alvos finais dos imports não resolvíveis a
     partir do arquivo (ver U3).
6. **file_offset** — delta `0x4000` re-derivado dos
   `metadata_targets` DO PRÓPRIO filho: 10/10 alvos
   (vaddr − file_offset = `0x4000`). MoveNext vaddr `0x20ecb08` →
   file_offset `0x20e8b08`. Em `calls[]`, alvos com metadados usam o
   `file_offset` verbatim do censo; alvos sem metadados usam
   alvo − `0x4000` marcados `derived_delta_0x4000_not_metadata_pinned`;
   BLR (alvo nulo) tem file_offset nulo.
7. **Fila (rev 2210)** — registro do filho em `tasks_main.json`
   (SHA `c1c36dfa…`, confere com a base): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas;
   não modificado. T022/T023/T024/T025 todos `pending` na fila
   (verificado nesta rodada).
8. **Censo global** — `inputs/t026_flow_census.json`: a entrada de
   `0x020000dc` bate exatamente com o arquivo do slot (mesmo SHA,
   1268 bytes, 295 instruções, `bounded_flow_only`).

## A checagem central (dependência requerida oculta)

- (a) Callees alcançam código de jogo? **Não identificado.** 10 alvos
  nomeados: SDKs Unity Services + mscorlib + UnityEngine.Debug.
  Restante caracterizado (helpers runtime, stubs PLT, infra de
  landing-pad compartilhada). Nenhum alvo PWC.
- (b) Acionada por código de jogo ou só pelo harness/QA? **Pelo
  lifecycle Unity (`Start()`), não por código de jogo.** Cadeia do
  demo (`Start` → `ExecuteLobbyDemoAsync` → login/lobby → cleanup)
  visível só como atributos/nomes; nenhum caller em jogo no arquivo.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Não.**
  Só `<>4__this`, builder, awaiter; dono só com campos de demo +
  tipo SDK `Lobby`.
- (d) O motivo registrado bate com bytes + `.cs`? **Sim** — máquina
  de demo de lobby, exclusão de lobby registrada.

A prova é limitada (bounded) ao que foi medido: nenhum alvo nomeado
alcança código PWC e o restante sem nome foi caracterizado e
corroborado como infra de runtime/landing-pad. A lacuna residual de
nomes está em U1–U4, explícita para a revisão independente.

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (404 no caminho
  antigo; o arquivo está em `il2cpp_in/libil2cpp.so`, mesmo SHA, e foi
  usado somente-leitura).
- **D2** — `bytes: 1268` da spec é `inspection.bytes`, não o tamanho
  do JSON do censo (67.517 bytes). Sem contradição.
- **D3** — bloco de 22× `b #0x20ecf58` (`0x20ecf00–0x20ecf54`) presente
  no `.bin` mas fora do conjunto alcançável do censo, com
  `unknown_control: 0` — não explicado pelo censo (ver U5).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U10)

- **U1** — identidade de `0x24d0d70` (função gerenciada sem nome, tail
  de exceção). Resolve com `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — identidade de `0x1c4d150` (idem; corroborada como infra
  compartilhada de landing-pad no lote 01).
- **U3** — alvos finais dos 4 stubs PLT (`0x3f939e0`, `0x3f939f0`,
  `0x3f93aa0`, `0x3f93ab0`); GOT não resolúvel a partir do arquivo.
- **U4** — BL em `0x20ecff8` para `0x1914dc0`, que não desmonta como
  código no `.so` fixado (0 instruções em 128 B, re-fetch idêntico).
- **U5** — propósito do bloco de 22 branches idênticos e por que o
  censo o exclui do conjunto alcançável.
- **U6 — dependências T022/T023/T024/T025**: todas `pending`; a
  certificação final depende delas; o trabalho delimitado **não**
  esperou a conclusão delas.
- **U7** — todo o comportamento de lifecycle (não certificado por um
  veredito de exclusão).
- **U8** — entrada/factory/ctor: `Start()` tem o atributo, mas corpo
  vazio, sem bytes de factory/ctor; a função de início sozinha não
  certificaria a coroutine.
- **U9** — fronteira lobby/demo: nada além do lifecycle Unity e da
  cadeia do demo aciona a máquina, até onde o arquivo mostra.
- **U10** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  depende dela.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão, não certifica lifecycle. Qualquer leitura futura que trate
  este registro como contrato de lifecycle contradiz a evidência
  registrada aqui.
- O ponto que mais merece o olhar do revisor é a redação da prova
  limitada em `scope_exclusion_reviewed` e os unknowns U1–U4: os
  alvos sem nome no tail de exceção estão caracterizados, não
  nomeados. Se o revisor entender que só a nomeação fecha a checagem
  (a), o veredito cai para partial e o filho segue pending.
