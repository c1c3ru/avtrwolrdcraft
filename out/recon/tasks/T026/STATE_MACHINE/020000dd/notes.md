# Notas — T026/STATE_MACHINE/020000dd (filho 2/5 do lote 20)

Máquina: `<ExecuteLobbyDemoAsync>d__6`, typedef 219, token `0x020000dd`,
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

1. **Censo do slot** — `out/recon/t026-flow-census/020000dd.json`
   (666.228 bytes, SHA `5f7502a9716f7993e57dc2de0064dd8ec99627ea4bd9ef4358a65103e35a9614`,
   confere exatamente com a spec; o campo `bytes: 13776` da spec é o
   `inspection.bytes`, não o tamanho do arquivo JSON — ver D2):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, 3006 instruções alcançáveis, 627 calls,
   3282 instruction edges, `unknown_control: 0`,
   `exception_edges_recovered: false`, `complete_body_proven: false`.
   Método MoveNext: `method_definition_index` 1971, token `0x060007b4`,
   rid 1972, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x20ed064`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x20ed064`, exclusive stop `0x20f0634`, 13776 bytes, SHA
   `8483b2bd39b7373a15e5c494ae8c09d133bdda8911db0a09c8c7bbdb0ac7fb88`,
   `next_metadata_start` `0x20f0634`, `capped: false`.
2. **`.bin` do censo** — `out/recon/t026-flow-census/020000dd.bin`
   (13.776 bytes, SHA `8483b2bd…`, confere com `inspection.sha256`).
   Re-desmontado de forma independente com capstone 5.0.7 (AArch64 LE):
   3444 instruções na janela; 3006 batem com o censo; 438 fora do
   conjunto alcançável, em 3 blocos: `0x20ed498–0x20ed5d4` (80 instr,
   o código dos casos da jump table — ver item 3),
   `0x20effc8–0x20f03e0` (263 instr, quase só stubs `b`) e
   `0x20f03f0–0x20f0568` (95 instr, landing-pad com 16 BLs).
   Contagem strict no conjunto alcançável: 317 branches
   (tbnz 1, b.hi 1, cbnz 50, cbz 138, tbz 17, b.hs 9, b 41, b.eq 11,
   b.ne 13, b.ls 36) e RET separado: exatamente 1, em `0x20efd38` —
   RET nunca contado como taken. Há ainda 1 branch indireto `br x9`
   em `0x20ed494` (o dispatch da jump table, alcançável).
3. **Dispatch de estados (jump table)** — `tbnz` em `0x20ed088`
   para `0x20ed460` (primeiro branch da janela), seguido do switch:
   `adrp x8, #0xb55000` / `add x8, x8, #0xad8` /
   `adr x9, #0x20ed498` / `ldrh w10, [x8, x26, lsl #1]` /
   `add x9, x9, x10, lsl #2` / `br x9` (`0x20ed480–0x20ed494`):
   offsets de 16 bits em `.rodata`, indexados pelo estado em x26,
   alvo = base da tabela + offset×4. A tabela de casos em
   `0x20ed498–0x20ed5d4` tem 13 entradas (sequências ldr/str/mov
   terminando em `b` para o corpo principal). **O censo NÃO inclui
   essa tabela no conjunto alcançável** apesar de `unknown_control: 0`
   — a análise de alcançabilidade não seguiu o `br x9` (ver D3/U4).
   Nenhum valor de estado é mapeado ou certificado aqui.
4. **Calls — todos re-verificados** — os 627 call sites do censo
   foram confirmados pelo capstone (616 BL + 11 BLR, sites e alvos
   idênticos; todo BL/BLR desmontado no conjunto alcançável está na
   lista do censo). 108 sites com alvos nomeados por metadados,
   26 métodos distintos: `LobbyHelloWorld.GetPlayerFromAnonymousLoginAsync`
   (Assembly-CSharp, método-irmão do mesmo dono — a cadeia do demo),
   `UnityServices.InitializeAsync` (Unity.Services.Core),
   `LobbyService.get_Instance` + ctors de `CreateLobbyOptions`,
   `JoinLobbyByIdOptions`, `QueryLobbiesOptions`,
   `QuickJoinLobbyOptions`, `UpdateLobbyOptions`,
   `UpdatePlayerOptions`, `DataObject`, `PlayerDataObject`,
   `QueryFilter`, `QueryOrder` (Unity.Services.Lobbies),
   `JsonConvert.SerializeObject` (Newtonsoft.Json),
   `String.Concat`/`Equals`, `Int32.ToString`, `Task.GetAwaiter`,
   `Task.Delay`, `TaskAwaiter.get_IsCompleted`/`GetResult`,
   `AsyncTaskMethodBuilder.SetResult`/`SetException` (mscorlib),
   `Debug.Log`, `Random.Range` (UnityEngine). Nenhum namespace PWC,
   nenhum tipo de jogo Assembly-CSharp. Os 519 sites sem metadados
   são dominados por helpers il2cpp (`0x1b88980` ×117, `0x1b88694` ×88,
   `0x1b886e8` ×81, `0x1b8885c` ×50, `0x1b88988` ×45, `0x1b88970` ×31,
   `0x1b7ba44` ×11, `0x1b887cc` ×9, `0x1b886fc` ×2, `0x1b88dac` ×1)
   mais 13 alvos gerenciados sem nome (ver item 5) e os stubs
   PLT/helpers de landing-pad já caracterizados no filho 020000dc
   (`0x3f939e0`, `0x3f939f0`, `0x3f93aa0`, `0x3f93ab0`, `0x1c4d150`,
   `0x1914dc0`).
5. **Alvos sem nome sondados** — os 13 alvos gerenciados sem nome
   foram sondados somente-leitura no `.so` do repo (128 B cada,
   `probe_*.bin`, todos desmontam como código real, 32/32 instruções):
   `0x2cf071c`, `0x2fdf860`, `0x2fc1134`, `0x2fc1164`, `0x24cffe0`,
   `0x28f9d64`, `0x24d0dec`, `0x28f9d50`, `0x2cefee8`, `0x2500f28`,
   `0x2cf044c`, `0x28f8fa8`, `0x2e58b9c`. Formas de prólogo: loads de
   contexto genérico (`[x3,#0x38]`/`[x3,#0x20]`), stubs de
   generic-sharing distinguidos por índice de tipo (`mov w3, #1` vs
   `#2`, ambos para a mesma implementação compartilhada `0x28fa7e8`),
   wrappers adjacentes aos endereços nomeados de awaiter
   (`0x2fc1164` chama `0x3283bd8`, ao lado de `GetResult` `0x3283bd0`;
   `0x2fc1134` desvia para `0x33cbc60`, ao lado de `Task.GetAwaiter`
   `0x33cbf2c`). **Hipótese estrutural apenas, não um nome:** são
   wrappers de instanciação genérica / maquinaria de awaiter, o que
   casa com os campos awaiter da máquina (`TaskAwaiter<Player>`,
   `TaskAwaiter<QueryResponse>`, `TaskAwaiter<Lobby>`). O lote 01
   (contrato 020008ca) lista `0x2cf071c` como "sem identidade" — os
   mesmos endereços são unknowns conhecidos no projeto, nunca
   nomeados. Nenhum nome é alegado para nenhum deles (ver U1).
6. **`.cs` do dono — MESMO arquivo do filho 020000dc** —
   `LobbyHelloWorld.cs` (2.701 bytes, 88 linhas, SHA `b2d245fa…`,
   re-verificado): máquina `<ExecuteLobbyDemoAsync>d__6` (linhas
   19–36). Campos com offsets recuperados: `<>1__state` int 0x0,
   `<>t__builder` AsyncTaskMethodBuilder 0x8, `<>4__this`
   LobbyHelloWorld 0x20, `<loggedInPlayer>5__2` Player (SDK) 0x28,
   `<>u__1` TaskAwaiter 0x30, `<>u__2` TaskAwaiter<Player> 0x38,
   `<>u__3` TaskAwaiter<QueryResponse> 0x40, `<>u__4`
   TaskAwaiter<Lobby> 0x48. `MoveNext()` (linha 33) vazio;
   `SetStateMachine` (linha 36) com `[DebuggerHidden]`, vazio.
   Campos do dono e funções de início idênticos ao filho 1
   (`Start()` 85–86 etc.). Nenhum `StartCoroutine` no arquivo;
   nenhum caller em código de jogo visível no arquivo.
7. **file_offset** — delta `0x4000` re-derivado dos
   `metadata_targets` DO PRÓPRIO filho: 26/26 alvos distintos
   (vaddr − file_offset = `0x4000`). MoveNext vaddr `0x20ed064` →
   file_offset `0x20e9064`. Em `calls[]`, alvos com metadados usam o
   `file_offset` verbatim do censo; alvos sem metadados usam
   alvo − `0x4000` marcados `derived_delta_0x4000_not_metadata_pinned`;
   BLR (alvo nulo) tem file_offset nulo.
8. **Fila (rev 2210)** — registro do filho em `tasks_main.json`
   (SHA `c1c36dfa…`): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason` idêntico ao do filho 1. Lido apenas; não modificado
   (verificado no filho 020000dc).
9. **Censo global** — `inputs/t026_flow_census.json`: a entrada de
   `0x020000dd` bate exatamente com o arquivo do slot (mesmo SHA,
   13776 bytes, 3006 instruções, `bounded_flow_only`, `capped: false`).

## A checagem central (dependência requerida oculta)

- (a) Callees alcançam código de jogo? **Não identificado.** 26
  alvos nomeados: método-irmão do demo, SDKs Unity Services,
  Newtonsoft.Json, mscorlib, UnityEngine. Restante caracterizado
  (helpers runtime, wrappers genéricos de awaiter, stubs PLT, infra
  de landing-pad compartilhada). Nenhum alvo PWC.
- (b) Acionada por código de jogo ou só pelo harness/QA? **Pelo
  lifecycle Unity (`Start()`), não por código de jogo.** A cadeia do
  demo é visível como atributos/nomes e como o BL nomeado para
  `GetPlayerFromAnonymousLoginAsync` (site `0x20ed624`).
- (c) Tipos/campos compartilhados com sistemas de jogo? **Não.**
  Só `<>4__this`, builder, `<loggedInPlayer>` (SDK `Player`) e
  awaiters (incl. genéricos de tipos SDK). Dono só com campos de demo
  + tipo SDK `Lobby`.
- (d) O motivo registrado bate com bytes + `.cs`? **Sim** — máquina
  principal do demo de lobby, exclusão de lobby registrada.

A prova é limitada (bounded) ao que foi medido; a lacuna residual de
nomes está em U1–U3, explícita para a revisão independente.

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (mesma do filho 1:
  404 no caminho antigo; o arquivo está em `il2cpp_in/libil2cpp.so`).
- **D2** — `bytes: 13776` da spec é `inspection.bytes`, não o tamanho
  do JSON do censo (666.228 bytes). Sem contradição.
- **D3** — o conjunto alcançável do censo omite a tabela de casos do
  switch (`0x20ed498–0x20ed5d4`, 80 instruções) apesar de o dispatch
  (`br x9` em `0x20ed494`) ser alcançável e de `unknown_control: 0`;
  omite também os 2 blocos de landing-pad (358 instruções). Total:
  3444 desmontadas vs 3006 alcançáveis.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — identidade dos 13 alvos gerenciados sem nome (wrappers
  genéricos de awaiter, hipótese estrutural; o lote 01 também não os
  nomeou). Resolve com `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — alvos finais dos 4 stubs PLT (mesmos do filho 1).
- **U3** — `0x1c4d150` (sem nome) e `0x1914dc0` (não desmonta).
- **U4** — por que o censo omite a tabela de casos do switch e os
  blocos de landing-pad; o que o bloco de 263 stubs despacha.
- **U5 — dependências T022/T023/T024/T025**: todas `pending`.
- **U6** — todo o comportamento de lifecycle (não certificado).
- **U7** — entrada/factory/ctor (função de início sozinha não certifica).
- **U8** — fronteira lobby/demo.
- **U9** — cobertura global (1 de 449 máquinas).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  depende dela.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão, não certifica lifecycle.
- Pontos que mais merecem o olhar do revisor: a hipótese estrutural
  de U1 (wrappers genéricos — hipótese, não nome), a prova limitada
  em `scope_exclusion_reviewed`, e a divergência D3 (tabela de casos
  fora do conjunto alcançável do censo). Se o revisor entender que só
  a nomeação fecha a checagem (a), o veredito cai para partial e o
  filho segue pending.
