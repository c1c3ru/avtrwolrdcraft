# Notas — T026/STATE_MACHINE/020013eb (filho 2/5 do lote 22)

Máquina: `<GetAllCachedLevelTypesAsync>d__8`, typedef 5097, token
`0x020013eb`, dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A revisão da exclusão **não** fecha: o MoveNext
chama código de jogo fora do escopo QA — `PazuCore.WindowManager.
ShowClickBlocker` / `HideClickBlocker` e `PWC.CoreExtensions.
GetSceneName` — e ainda há 8 chamadas indiretas `BLR x8` com alvo
dependente de dados, não resolvido. O filho segue pending, documentado.
Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020013eb.json`
   (SHA `71afb438c7f0d3a7d4bd5d36b4d74d18e7cf82dca1dffa60c55027b8f3ac2565`,
   re-baixado da main e conferido contra a spec antes de usar):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28964, token `0x06007125`, rid 28965,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2202208`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: início `0x2202208`, parada exclusiva
   `0x2203978` (= `next_metadata_start`), 6000 bytes, SHA
   `c6c0f239f7463dbae1d91ab9d509c35609942eebff10455a488959c6f092f088`,
   `capped: false`, `complete_body_proven: false`.
   Fluxo: 1330 instruções alcançáveis, 1463 arestas (1296 fallthrough,
   166 taken, 1 RET), 227 chamadas (219 BL imediatos + 8 BLR x8 com
   alvo nulo), `unknown_control: []`, `exception_edges_recovered:
   false`. Suposições do censo: mesmas 3 do filho anterior (retornos
   assumidos; janela é limite de inspeção, não prova de corpo;
   despacho de estados/yields não recuperado).
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/
   020013eb.bin` (6000 bytes, SHA `c6c0f239…` conferido contra o
   `inspection.sha256` do censo antes de desmontar). Capstone 5.0.7
   (AArch64, base `0x2202208`): 1500 instruções lineares; as 1330 do
   censo são todas instruções reais; 170 instruções lineares não estão
   no conjunto alcançável do censo (8 faixas, ex.:
   `0x22037b8`–`0x2203974`). **227/227 chamadas do censo conferem**
   (219 BL imediatos site+alvo e 8 BLR x8 site, alvo nulo). A varredura
   linear tem 238 BL/BLR: os 10 BL imediatos e 1 BLR extras estão
   todos nas faixas não alcançáveis — são instruções reais fora do
   fluxo alcançável, registradas, não usadas como evidência. RET: 1,
   em `0x2202984`, contado separadamente (nunca como taken). Taken:
   166, todos os alvos dentro da janela. Última instrução da janela:
   `0x2203974 bl #0x1914dc0` (na cauda não alcançável). Prólogo:
   `0x2202208 sub sp, sp, #0xc0`, salvamento de registradores,
   `0x2202224 adrp x20` + `0x2202228 ldrb w8` (byte de guarda) +
   `0x2202230 tbnz w8, #0, #0x22024c4`.
3. **As chamadas de código de jogo (checagem central, item a)** —
   todas com alvo de metadados no censo e confirmadas na desassembly:
   - site `0x22025d8`, `bl #0x1cb12dc` →
     `PazuCore.WindowManager.ShowClickBlocker` (Assembly-CSharp.dll,
     token `0x060010f4`, def idx 4339, file_offset `0x1cad2dc`);
   - site `0x2203668`, `bl #0x1cb12f8` →
     `PazuCore.WindowManager.HideClickBlocker` (token `0x060010f5`,
     def idx 4340, file_offset `0x1cad2f8`);
   - site `0x22033fc`, `bl #0x206a798` →
     `PWC.CoreExtensions.GetSceneName` (token `0x0600561e`,
     def idx 22045, file_offset `0x2066798`).
   Outras chamadas com alvo de metadados (23 entradas no total):
   `RTAGameUtils.GetAllWorldTypesSceneNames`, `IsSceneLoaded`,
   `GetCurrentWorldSceneName`, `LoadSceneAsync` (×2),
   `RTALevelsTester.TryMoveToWorld_Internal` (QA, mesmo dono),
   `UnityEngine.Component.get_transform` (×3),
   `UnityEngine.Debug.LogWarning`/`LogError`, `System.Type.
   GetTypeFromHandle`, `System.Enum.GetValues`/`ToString`,
   `System.Array.GetEnumerator`, `System.String.Concat`/`IsNullOrEmpty`.
4. **Chamadas indiretas** — 8 BLR x8 alcançáveis (sites `0x2202768`,
   `0x2202f24`, `0x2202f90`, `0x2203328`, `0x2203388`, `0x220359c`,
   `0x22035c4`, `0x22036c4`), alvo nulo no censo. Forma repetida
   (ex. site `0x2202768`, precedido por `0x2202750`–`0x2202764`):
   `b` salto; `ldrsw x9, [x10]`; `add x8, x8, x9, lsl #4`;
   `add x0, x8, #0x138`; `ldp x8, x1, [x0]`; `mov x0, x20`;
   `blr x8`. Alvo dependente de dados (tabela + índice) — **não
   resolvido nesta rodada**. As tabelas vivem em `libil2cpp.so`
   (agora no repo em `il2cpp_in/`), mas não foram lidas aqui.
5. **file_offset** — delta medido nos alvos de metadados do
   **próprio filho**: todos `0x4000`. `methods.move`: vaddr
   `0x2202208` → file_offset `0x21fe208`. Em `calls[]`: file_offset
   verbatim do censo onde há alvo de metadados; nos demais BL,
   derivado com o delta medido do próprio filho; nos 8 BLR,
   sem alvo estático (registrado como tal).
6. **.cs do dono** — mesmo arquivo do filho 1
   (`RTALevelsTester.cs`, 281 linhas, SHA `0fc85464…`
   re-verificado): máquina `private struct
   <GetAllCachedLevelTypesAsync>d__8 : IAsyncStateMachine`
   (linhas 83–96). Campos (linhas 85–89): `<>1__state` (`int`,
   0x0), `<>t__builder`
   (`AsyncTaskMethodBuilder<List`1<LevelType>>`, 0x8), `<>u__1`
   (`TaskAwaiter<String>`, 0x20), `<>7__wrap1`
   (`IEnumerator<LevelWorldType>`, 0x28), `<worldType>5__3`
   (`LevelWorldType`, 0x30). Métodos com corpo vazio no Cpp2IL:
   `MoveNext()` (linha 91), `SetStateMachine` (linha 94,
   `[DebuggerHidden]`). Função de início (linhas 259–260):
   `[AsyncStateMachine(typeof(<GetAllCachedLevelTypesAsync>d__8))]`
   `public static Task<List`1<LevelType>> GetAllCachedLevelTypesAsync()
   { }` — entrada pública; **nenhum chamador visível neste
   arquivo**. A função de início sozinha NÃO certifica a execução
   async. **Nenhuma menção a `StartCoroutine`** (grep: 0) e
   **nenhuma menção a `ShowClickBlocker`, `HideClickBlocker` ou
   `GetSceneName`** (grep: 0) — as chamadas de jogo só são visíveis
   nos bytes nativos.
7. **Fila (rev 2210)** — registro do filho em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason` idêntico ao do filho 1. Lido
   apenas; não modificado.
8. **Entradas externas** — mesmas verificações HEAD de 2026-12-12
   do filho 1: `il2cpp_in/libil2cpp.so` → 200;
   `out/recon/il2cpp/libil2cpp.so`, `global-metadata.dat`,
   `metadata_methods.jsonl` → 404. `libil2cpp.so` não foi baixado
   nem usado (tabelas dos BLR não resolvidas).

## A exclusão de escopo registrada — por que NÃO PROVEN

A fila registra a disposição `excluded_reimplementation_scope_only`
com o motivo "Existing explicit QA/automation/lobby exclusion; retain
inventory and review dependencies", e o censo concorda. A máquina de
fato vive no namespace QA (`PWC.QA.RTA`) e é uma entrada pública de
teste. **Mas** o MoveNext medido liga/desliga o bloqueador de clique
do jogo (`PazuCore.WindowManager`) e lê nomes de cenas do jogo
(`PWC.CoreExtensions.GetSceneName`): a reimplementação precisaria
desses contratos de jogo. A checagem central (a) não fecha, e os 8
BLR x8 não resolvidos impedem até mesmo enumerar todos os callees.
A exclusão está documentada, não verificada, e o veredito é
**partial** — o filho segue pending.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — dependências exigidas ocultas: `WindowManager.
  ShowClickBlocker`/`HideClickBlocker` e `CoreExtensions.
  GetSceneName` (jogo).
- **U2** — dependências T022/T023/T024/T025.
- **U3** — corpo completo de MoveNext: janela termina no meio do
  corpo (`0x2203978`); 170 instruções lineares fora do conjunto
  alcançável do censo.
- **U4** — despacho de estados / ordem dos awaits / término / erro /
  cancelamento (não recuperados pelo censo).
- **U5** — arestas de exceção (`exception_edges_recovered: false`).
- **U6** — entrada/factory: nenhum chamador da entrada pública
  visível neste arquivo; função de início sozinha não certifica.
- **U7** — identidade dos 8 alvos BLR x8 e dos BL sem alvo de
  metadados. Resolve com `metadata_methods.jsonl` (404) + leitura
  somente-leitura das tabelas em `il2cpp_in/libil2cpp.so`.
- **U8** — fronteira QA/jogo: máquina QA que carrega cenas, enumera
  tipos de mundo e aciona UI de jogo — fronteira não limpa.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: mesma do filho 1
   (caminho antigo 404, mas o `.so` está em `il2cpp_in/`).
2. **Spec `flow_census.bytes` 6000**: contagem da janela de
   inspeção, não do arquivo JSON do censo.
3. **Varredura linear 238 BL/BLR vs 227 do censo**: não é
   contradição — os 11 extras estão nas faixas lineares que o
   grafo do censo não alcança. Todas as 227 chamadas do censo
   conferem.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o filho
  segue pending.
- O aceite do pai **não** está atendido: este registro documenta a
  falha medida da revisão de exclusão, não certifica lifecycle.
- Os 3 fatos decisivos: `ShowClickBlocker` (`0x22025d8`),
  `HideClickBlocker` (`0x2203668`) e `GetSceneName` (`0x22033fc`),
  todos com alvo de metadados no censo + desassembly independente —
  qualquer leitura futura que trate a exclusão como verificada
  contradiz os bytes medidos aqui.
