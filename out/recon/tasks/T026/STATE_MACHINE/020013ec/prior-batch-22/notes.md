# Notas — T026/STATE_MACHINE/020013ec (filho 3/5 do lote 22)

Máquina: `<GetAllLevelsToTestAsync>d__10`, typedef 5098, token
`0x020013ec`, dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A revisão da exclusão **não** fecha: o MoveNext
chama código de jogo fora do escopo QA — `PWC.Game.Level.
LevelTypeToWorldTypeMap.GetDictionary` e `PWC.CoreExtensions.
GetSceneName` (×3) — e ainda aguarda o filho irmão 020013eb
(`GetAllCachedLevelTypesAsync`), ele próprio partial. O filho segue
pending, documentado. Nenhum contrato semântico de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020013ec.json`
   (SHA `e92b39594354a2cbe14d6366ca9173990b93619dd6dd2064722ea8c9633fa68e`,
   re-baixado da main e conferido contra a spec antes de usar):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28966, token `0x06007127`, rid 28967,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22039f4`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: início `0x22039f4`, parada exclusiva
   `0x2204500` (= `next_metadata_start`), 2828 bytes, SHA
   `c1b7714a19cbedce17d41c08c318d27f1c4a98ef3a3aae3256c479be5e0f1894`,
   `capped: false`, `complete_body_proven: false`.
   Fluxo: 642 instruções alcançáveis, 689 arestas (631 fallthrough,
   57 taken, 1 RET), 130 chamadas (todas BL imediatos; 0 BLR),
   `unknown_control: []`, `exception_edges_recovered: false`.
   Suposições do censo: as mesmas 3 dos filhos anteriores.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/
   020013ec.bin` (2828 bytes, SHA `c1b7714a…` conferido contra o
   `inspection.sha256` do censo antes de desmontar). Capstone 5.0.7
   (AArch64, base `0x22039f4`): 707 instruções lineares; as 642 do
   censo são todas instruções reais; 65 instruções lineares não estão
   no conjunto alcançável do censo. **130/130 chamadas do censo
   conferem (site + alvo)**; 0 BLR na janela. A varredura linear tem
   133 BL: os 3 extras (sites `0x2204404`, `0x220440c`,
   `0x22044f0`) estão todos nas faixas não alcançáveis — instruções
   reais fora do fluxo alcançável, registradas, não usadas como
   evidência. RET: 1, em `0x2203e18`, contado separadamente (nunca
   como taken). Taken: 57, todos os alvos dentro da janela. Última
   instrução da janela: `0x22044fc bl #0x1914dc0` — a janela termina
   no meio do corpo. Prólogo: `0x22039f4 sub sp, sp, #0xc0`,
   mesma forma dos irmãos.
3. **As chamadas de código de jogo (checagem central, item a)** —
   todas com alvo de metadados no censo e confirmadas na desassembly:
   - site `0x2203fc4`, `bl #0x223d73c` →
     `PWC.Game.Level.LevelTypeToWorldTypeMap.GetDictionary`
     (Assembly-CSharp.dll, token `0x0600728e`, def idx 29325,
     file_offset `0x223973c`);
   - sites `0x2204080`, `0x22040ec`, `0x220422c`, `bl #0x206a798` →
     `PWC.CoreExtensions.GetSceneName` (×3; token `0x0600561e`,
     def idx 22045, file_offset `0x2066798`).
   Outras chamadas com alvo de metadados (18 entradas no total):
   `RTALevelsTester.GetAllCachedLevelTypesAsync` (site `0x2203c54`
   → `0x2200bc0` — o wrapper de entrada do filho irmão 020013eb),
   `UnityEngine.Object.op_Equality`,
   `SceneManager.get_sceneCountInBuildSettings`,
   `SceneUtility.GetScenePathByBuildIndex`, `Debug.LogError`/
   `LogWarning`, `System.String.Format`/`LastIndexOf`/`Substring`/
   `Replace`/`Concat`.
4. **file_offset** — delta medido nos alvos de metadados do
   **próprio filho**: todos `0x4000`. `methods.move`: vaddr
   `0x22039f4` → file_offset `0x21ff9f4`. Em `calls[]`: file_offset
   verbatim do censo onde há alvo de metadados; nos demais,
   derivado com o delta medido do próprio filho.
5. **.cs do dono** — mesmo arquivo dos filhos 1–2
   (`RTALevelsTester.cs`, 281 linhas, SHA `0fc85464…`
   re-verificado): máquina `private struct
   <GetAllLevelsToTestAsync>d__10 : IAsyncStateMachine`
   (linhas 99–112). Campos (linhas 101–105): `<>1__state` (`int`,
   0x0), `<>t__builder`
   (`AsyncTaskMethodBuilder<Dictionary`2<LevelWorldType,
   List`1<LevelType>>>`, 0x8), `count` (`int`, 0x20),
   `startIndex` (`int`, 0x24), `<>u__1`
   (`TaskAwaiter<List`1<LevelType>>`, 0x28). Métodos com corpo
   vazio no Cpp2IL: `MoveNext()` (linha 107), `SetStateMachine`
   (linha 110, `[DebuggerHidden]`). Função de início (linhas
   262–263): `[AsyncStateMachine(typeof(<GetAllLevelsToTestAsync>
   d__10))]` `public static Task<Dictionary`2<LevelWorldType,
   List`1<LevelType>>> GetAllLevelsToTestAsync(int startIndex = 0,
   int count = -1) { }` — entrada pública com defaults; **nenhum
   chamador visível neste arquivo**. A função de início sozinha NÃO
   certifica a execução async. **Nenhuma menção a
   `StartCoroutine`** (grep: 0) e **nenhuma menção a
   `GetDictionary` ou `GetSceneName`** (grep: 0) — as chamadas de
   jogo só são visíveis nos bytes nativos. O nome de tipo
   `LevelTypeToWorldTypeMap` aparece só como tipo de campo estático
   e constante de caminho (linhas 240–241), não como chamada.
6. **Fila (rev 2210)** — registro do filho em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason` idêntico ao dos filhos 1–2. Lido
   apenas; não modificado.
7. **Entradas externas** — mesmas verificações HEAD de 2026-12-12:
   `il2cpp_in/libil2cpp.so` → 200; `out/recon/il2cpp/libil2cpp.so`,
   `global-metadata.dat`, `metadata_methods.jsonl` → 404. Não foi
   necessário baixar `libil2cpp.so` (sem jump table na janela).

## A exclusão de escopo registrada — por que NÃO PROVEN

A fila registra a disposição `excluded_reimplementation_scope_only`
com o motivo "Existing explicit QA/automation/lobby exclusion; retain
inventory and review dependencies", e o censo concorda. A máquina de
fato vive no namespace QA (`PWC.QA.RTA`). **Mas** o MoveNext medido
lê o mapa nível→mundo do jogo (`PWC.Game.Level.
LevelTypeToWorldTypeMap.GetDictionary`) e nomes de cenas do jogo
(`PWC.CoreExtensions.GetSceneName` ×3): a reimplementação precisaria
desses contratos de jogo. Além disso ela aguarda o filho irmão
020013eb, cuja própria revisão de exclusão falhou (partial). A
checagem central (a) não fecha. A exclusão está documentada, não
verificada, e o veredito é **partial** — o filho segue pending.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — dependências exigidas ocultas: `LevelTypeToWorldTypeMap.
  GetDictionary` e `CoreExtensions.GetSceneName` (×3) (jogo).
- **U2** — dependências T022/T023/T024/T025.
- **U3** — corpo completo de MoveNext: janela termina no meio do
  corpo (`0x2204500`); 65 instruções lineares fora do conjunto
  alcançável do censo.
- **U4** — despacho de estados / ordem dos awaits / término / erro /
  cancelamento (não recuperados pelo censo).
- **U5** — arestas de exceção (`exception_edges_recovered: false`).
- **U6** — entrada/factory: nenhum chamador da entrada pública
  visível neste arquivo (provável chamador: máquina `StartTestAsync`,
  filho 020013ed); função de início sozinha não certifica.
- **U7** — identidade dos BL sem alvo de metadados. Resolve com
  `metadata_methods.jsonl` (404 on main).
- **U8** — fronteira QA/jogo: máquina QA que lê dados de nível/mundo
  do jogo e depende de um irmão QA partial — fronteira não limpa.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: mesma dos filhos 1–2
   (caminho antigo 404, mas o `.so` está em `il2cpp_in/`).
2. **Spec `flow_census.bytes` 2828**: contagem da janela de
   inspeção, não do arquivo JSON do censo.
3. **Varredura linear 133 BL vs 130 do censo**: não é contradição
   — os 3 extras estão nas faixas lineares que o grafo do censo não
   alcança. Todas as 130 chamadas do censo conferem.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o filho
  segue pending.
- O aceite do pai **não** está atendido: este registro documenta a
  falha medida da revisão de exclusão, não certifica lifecycle.
- Os fatos decisivos: `GetDictionary` (`0x2203fc4`) e `GetSceneName`
  (`0x2204080`, `0x22040ec`, `0x220422c`), todos com alvo de
  metadados no censo + desassembly independente — qualquer leitura
  futura que trate a exclusão como verificada contradiz os bytes
  medidos aqui. A dependência do irmão 020013eb (partial) é um
  segundo motivo independente para partial.
