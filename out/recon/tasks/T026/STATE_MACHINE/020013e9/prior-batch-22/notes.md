# Notas — T026/STATE_MACHINE/020013e9 (filho 1/5 do lote 22)

Máquina: `<<TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0>d`,
typedef 5094, token `0x020013e9`, dono `PWC.QA.RTA.RTALevelsTester`.
Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A revisão da exclusão **não** fecha: o MoveNext
chama código de jogo fora do escopo QA — `WorldBuildingsDataManager.
SaveBuildingData` — e portanto uma dependência exigida está escondida
atrás da exclusão registrada. O filho segue pending, documentado.
Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020013e9.json`
   (84.450 bytes no disco, SHA
   `5daf9ab19dd5f6e57855f506c2d5d56bd35e562f6aa4c2cde455253d8bc1e9f6`,
   re-baixado da main e conferido contra a spec antes de usar):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28960, token `0x06007121`, rid 28961,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2201a50`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: início `0x2201a50`, parada exclusiva
   `0x2202100` (= `next_metadata_start`), 1712 bytes, SHA
   `81004e215338b6544fafc0f32cabdec585991bbabcac2ce708b8115a626e7b46`,
   `capped: false`, `complete_body_proven: false`.
   Fluxo: 399 instruções alcançáveis, 435 arestas (390 fallthrough,
   44 taken, 1 RET), 71 chamadas, `unknown_control: 0`,
   `exception_edges_recovered: false`. Suposições do censo:
   "All calls may return for this local graph",
   "A next-metadata-start/capped range is an inspection bound, not
   body extent proof", "State dispatch/yield/field semantics have not
   been recovered by this graph extraction."
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/
   020013e9.bin` (1712 bytes, SHA `81004e21…` conferido contra o
   `inspection.sha256` do censo antes de desmontar). Capstone 5.0.7
   (AArch64, base `0x2201a50`): 428 instruções lineares; as 399 do
   censo são todas instruções reais; 29 instruções lineares não estão
   no conjunto alcançável do censo. **71/71 BL conferem com o censo
   (site + alvo)**; 30 alvos distintos; 0 BLR indireto. RET: 1, em
   `0x2201c68`, contado separadamente (nunca como taken). Taken: 44,
   todos os alvos dentro da janela. Última instrução da janela:
   `0x22020fc bl #0x1914dc0` — a janela termina no meio do corpo.
   Prólogo: `0x2201a50 sub sp, sp, #0x70`, salvamento de registradores,
   `0x2201a6c adrp x20` + `0x2201a70 ldrb w8` (byte de guarda) +
   `0x2201a78 tbnz w8, #0, #0x2201b68`.
3. **A chamada de código de jogo (checagem central, item a)** —
   site `0x2201f1c`, `bl #0x2109220`; o censo dá o alvo de metadados:
   `PWC.World.Buildings.WorldBuildingsDataManager.SaveBuildingData`
   (Assembly-CSharp.dll, token `0x060060cb`, def idx 24778,
   vaddr `0x2109220`, file_offset `0x2105220`). Confirmado na
   desassembly independente. Outras chamadas com alvo de metadados:
   `System.Type.op_Equality` (`0x2201c9c` → `0x336f264`),
   `PWC.QA.RTA.RTAGameUtils.LoadSceneAsync` (`0x2201cc8` →
   `0x221ea78`), `UnityEngine.Object.FindObjectsOfType`
   (`0x2201d68` → `0x3ccf170`), `System.String.Format`
   (`0x2201e64` → `0x31d7328`), `PWC.QA.RTA.RTAInput.TryClickAsync`
   (`0x2201e90` e `0x2201f40` → `0x221e770`). 24 alvos distintos
   (ex.: `0x1b886e8` ×19, `0x1b8885c` ×10, `0x1b88980` ×5,
   `0x2fc0e34`, `0x2fc0e64`, `0x3f939e0`/`0x3f939f0`/`0x3f93aa0`/
   `0x3f93ab0`) **não** têm alvo de metadados — identidade não
   afirmada (ver U7).
4. **file_offset** — delta medido nos 7 alvos de metadados do
   **próprio filho** (6 métodos únicos): todos `0x4000`.
   `methods.move`: vaddr `0x2201a50` → file_offset `0x21fda50`.
   Em `calls[]`: file_offset verbatim do censo onde há alvo de
   metadados; nos demais, derivado com o delta medido do próprio
   filho (fonte registrada por chamada).
5. **.cs do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs`
   (281 linhas, SHA
   `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`,
   re-baixado da main):
   - Classe `public static class RTALevelsTester`, namespace
     `PWC.QA.RTA` (linha 3).
   - Máquina: `private struct <<TestBuildingByLevelTypeAsync_
     Internal>g__TryEnterLevelFromBuilding|0>d : IAsyncStateMachine`
     (linhas 45–58), aninhada em `<>c__DisplayClass14_0`
     (linhas 43–69). É **struct**, não classe.
   - Campos (linhas 46–50): `<>1__state` (`int`, 0x0),
     `<>t__builder` (`AsyncTaskMethodBuilder<String>`, 0x8),
     `<>4__this` (`<>c__DisplayClass14_0`, 0x20), `<>u__1`
     (`TaskAwaiter<String>`, 0x28), `<>u__2`
     (`TaskAwaiter<Boolean>`, 0x30).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 52),
     `SetStateMachine` (linha 55, `[DebuggerHidden]`).
   - Classe de captura `<>c__DisplayClass14_0` (linhas 61–63):
     `buildingType` (`Type`, 0x10), `sceneName` (`string`, 0x18),
     `levelType` (`LevelType`, 0x20).
   - Função de início (linhas 66–67):
     `[AsyncStateMachine(typeof(...))]` `internal Task<String>
     <TestBuildingByLevelTypeAsync_Internal>g__TryEnterLevelFromBuilding|0()
     { }` — função local dentro de
     `TestBuildingByLevelTypeAsync_Internal` (linha 269,
     `private static`). Corpo vazio no Cpp2IL; **nenhum chamador
     da função local é visível neste arquivo**. A função de início
     sozinha NÃO certifica a execução async.
   - **Nenhuma menção a `StartCoroutine`** (grep: 0) e **nenhuma
     menção a `SaveBuildingData`** (grep: 0) em todo o arquivo —
     a chamada de jogo só é visível nos bytes nativos.
6. **Fila (rev 2210)** — registro do filho em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`, igual ao da
   base): estado `pending`, dependências `T022/T023/T024/T025`,
   0 attempts, `lease=null`, `review=null`, `scope.reason`:
   "Existing explicit QA/automation/lobby exclusion; retain
   inventory and review dependencies." Lido apenas; não modificado.
7. **Entradas externas** — HEAD requests em 2026-12-12:
   `il2cpp_in/libil2cpp.so` → **200** (está no repo, commit
   d59ef7f3); `out/recon/il2cpp/libil2cpp.so` → 404;
   `out/recon/il2cpp/global-metadata.dat` → 404;
   `out/recon/il2cpp/metadata_methods.jsonl` → 404.
   Não foi necessário baixar `libil2cpp.so` (`unknown_control: 0`,
   sem jump table na janela).

## A exclusão de escopo registrada — por que NÃO PROVEN

A fila registra a disposição `excluded_reimplementation_scope_only`
com o motivo "Existing explicit QA/automation/lobby exclusion; retain
inventory and review dependencies", e o censo concorda
(`scope_disposition`). A máquina de fato vive no namespace QA
(`PWC.QA.RTA`) e é acionada só a partir de código de teste QA, até
onde este arquivo mostra. **Mas** o MoveNext medido chama
`SaveBuildingData` de `PWC.World.Buildings` — código de jogo que
persiste dados de construções do mundo. A reimplementação desta
máquina precisaria do contrato de `WorldBuildingsDataManager.
SaveBuildingData`. A checagem central (a) não fecha: há um callee de
código de jogo. A exclusão está documentada, não verificada, e o
veredito é **partial** — o filho segue pending.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — dependência exigida oculta: `SaveBuildingData` (jogo).
  Resolve com: decisão de escopo sobre máquinas QA que chamam
  mutadores de jogo + contrato de `SaveBuildingData`.
- **U2** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial; T022/T023 não examinados aqui).
- **U3** — corpo completo de MoveNext: janela termina no meio do
  corpo (`0x2202100`); 29 instruções lineares fora do conjunto
  alcançável do censo.
- **U4** — despacho de estados / ordem dos awaits / término / erro /
  cancelamento (não recuperados pelo censo).
- **U5** — arestas de exceção (`exception_edges_recovered: false`;
  retornos só "assumed for local fallthrough").
- **U6** — entrada/factory: nenhum chamador da função local visível
  neste arquivo; função de início sozinha não certifica.
- **U7** — identidade dos 24 alvos BL sem alvo de metadados.
  Resolve com `metadata_methods.jsonl` (404 on main).
- **U8** — fronteira QA/jogo: máquina QA que lê objetos de cena
  (`FindObjectsOfType`) e escreve dados de jogo
  (`SaveBuildingData`) — fronteira não limpa.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: diz "404 on main
   (not versioned; user PC/Drive only)" em
   `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é mesmo 404,
   mas o `.so` **está** no repo em `il2cpp_in/libil2cpp.so`
   (commit d59ef7f3, HEAD 200). SHA `b63661fa…` bate. Não foi
   necessário para este filho.
2. **Spec `flow_census.bytes` 1712**: é a contagem de bytes da
   janela de inspeção (`inspection.bytes`), não o tamanho do
   arquivo JSON do censo (84.450 bytes). Sem contradição.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o filho
  segue pending.
- O aceite do pai **não** está atendido: este registro documenta a
  falha medida da revisão de exclusão, não certifica lifecycle.
- A chamada `SaveBuildingData` é o fato decisivo: qualquer leitura
  futura que trate a exclusão como verificada contradiz os bytes
  medidos aqui (`0x2201f1c bl #0x2109220`, alvo de metadados do
  censo + desassembly independente).
