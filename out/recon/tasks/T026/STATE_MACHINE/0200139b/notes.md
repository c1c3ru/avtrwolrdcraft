# Notas — T026/STATE_MACHINE/0200139b (filho 2/5 do lote 20)

Máquina: `<Click>d__52`, typedef 5017, token `0x0200139b`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: accept_exclusion_record.** A exclusão registrada foi revista
contra bytes medidos e nenhuma dependência exigida oculta aparece na
evidência medida: todos os callees com resolução de metadados são
Unity-engine ou namespace QA, a função de início é privada da classe
dona (QA) e os campos da máquina são só de tipos do engine. Nenhum
contrato semântico de lifecycle foi fabricado; o aceite é da revisão da
exclusão, não uma certificação da máquina.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` baixado da main
   (`out/recon/t026-flow-census/0200139b.json`, 12.553 bytes, SHA
   `1448f3f0fe5285c2c310fbfb72a564f13de5781adb2fdd17658441a455c7c33c`,
   re-verificado contra a spec — bate). Status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`. Método
   MoveNext: `method_definition_index` 28537, token `0x06006f7a`, rid
   28538, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f21bc`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f21bc`, parada exclusiva `0x21f2284`, 200 bytes, SHA
   `a2e8f7793ae8d38d2cdb23cac6c054f0b331c925f8357b3acfbad30449d1cab6`,
   `next_metadata_start: 0x21f2284`, `capped: false`,
   `complete_body_proven: false`. 50 instruções alcançáveis. Arestas:
   56 no total — 47 fallthrough, 8 taken, 1 RET (em `0x21f227c`,
   contado separadamente, nunca como taken). `unknown_control: []`,
   `exception_edges_recovered: false`.
   (O `bytes: 200` da spec é a contagem de bytes da janela de inspeção
   do MoveNext, não o tamanho do arquivo JSON do censo, que tem 12.553
   bytes.)
2. **.bin + desassembly independente** — `census.bin` baixado da main
   (`out/recon/t026-flow-census/0200139b.bin`, 200 bytes, SHA
   `a2e8f779…`, re-verificado contra `inspection.sha256` antes de
   desmontar). Desmontado com capstone 5.0.7 (ARM64, base `0x21f21bc`):
   **50/50 endereços** iguais aos `reachable_addresses` do censo e os
   **7 BL** são o mesmo conjunto de sites/alvos do censo. Leitura do
   fluxo (só o que os bytes mostram): despacho de estado em
   `[x19, #0x10]` (offset `0x10`, bate com o campo `<>1__state` do .cs),
   compara com 1: estado==1 → caminho em `0x21f2238` (estado=-1,
   retorna false); outro estado ≠0 → `0x21f2230` (retorna false).
   Estado==0: estado=-1, carrega o campo `monoBehaviour` de
   `[x19, #0x20]` (offset `0x20`, bate com o .cs), checagem de palavra
   de vtable (`[x0, #0xe0]`, com chamada condicional a helper em
   `0x21f2218`), chama `UnityEngine.Object.op_Equality(monoBehaviour,
   null)` em `0x21f2228` e testa com `tbz` em `0x21f222c`: nulo →
   retorna false; não-nulo → `0x21f2248`, re-carrega o campo, checa
   contra nulo (`cbz` em `0x21f224c` para o helper em `0x21f2280`),
   chama `Component.get_gameObject` em `0x21f2254` e
   `QAAutoPlayUtils.ClickOnGameObjectWhenPossible` em `0x21f2258`,
   guarda o retorno como `<>2__current` (`str x0, [x19, #0x18]!`),
   chama helper em `0x21f2268`, estado=1, retorna true. O BL em
   `0x21f2280` (alvo `0x1b88980`) é a última instrução alcançável; o
   censo modela um fallthrough dele para o fim da janela `0x21f2284`
   (`inside: false`). Taken condicionais: `0x21f21d0`, `0x21f21f0`,
   `0x21f21f4`, `0x21f2214`, `0x21f222c`, `0x21f224c` (6); taken
   incondicionais: `0x21f2234`, `0x21f2244` (2).
3. **Chamadas (7)** — 3 com `metadata_targets` resolvidos, 4 sem
   resolução:
   - `0x21f2228` BL `0x3ccb8d8` → `UnityEngine.Object.op_Equality`
     (UnityEngine.CoreModule, token `0x060007c6`, def idx 87070,
     file_offset `0x3cc78d8`).
   - `0x21f2254` BL `0x3cc84e4` → `UnityEngine.Component.get_gameObject`
     (token `0x060006e7`, def idx 86847, file_offset `0x3cc44e4`).
   - `0x21f2258` BL `0x21f2284` →
     `PWC.QA.Autoplay.QAAutoPlayUtils.ClickOnGameObjectWhenPossible`
     (Assembly-CSharp, token `0x0600705b`, def idx 28762, file_offset
     `0x21ee284`) — o alvo é exatamente o `next_metadata_start`
     (`0x21f2284`), i.e. o método seguinte na imagem.
   - Sem resolução: `0x1b886e8` (`0x21f21dc`), `0x1b8885c`
     (`0x21f2218`), `0x1b88694` (`0x21f2268`), `0x1b88980`
     (`0x21f2280`).
   Delta file_offset re-derivado dos 3 alvos resolvidos **deste filho**:
   3/3 dão vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x21f21bc`
   → file_offset `0x21ee1bc`. Os file_offsets dos 4 alvos sem resolução
   foram derivados por esse delta e marcados como não-pinned por
   metadados no `result.json`.
4. **.cs do dono — EXISTE e foi lido** — `owner.cs` baixado da main
   (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`,
   56.562 bytes, 1.819 linhas, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`).
   Namespace `PWC.QA.Autoplay` (linha 1); classe `QAAutoPlayLevel`
   (linha 3). Classe `private sealed class <Click>d__52 :
   IEnumerator<Object>, IEnumerator, IDisposable` (linhas 266–301).
   Campos: `<>1__state` (`int`, offset `0x10`), `<>2__current`
   (`object`, `0x18`), `monoBehaviour` (`MonoBehaviour`, `0x20`) —
   offsets batem com os acessos medidos no .bin. Métodos com corpo
   vazio no Cpp2IL: `MoveNext()` (linha 287), `.ctor` (285), `Dispose`
   (299), `Reset` (296), ambos os `get_Current` (290, 293).
   `Click(MonoBehaviour)` (linhas 1676–1677) com
   `[IteratorStateMachine(typeof(<Click>d__52))]`, assinatura `private
   IEnumerator Click(MonoBehaviour monoBehaviour)`; a sobrecarga
   `Click(GameObject)` (linhas 1673–1674) usa `<Click>d__53`.
   **Nenhuma menção a `StartCoroutine` em todo o arquivo** (grep: 0
   ocorrências) e as únicas ocorrências de `Click(` são as duas
   declarações — nenhum call site visível neste arquivo (todos os
   corpos são vazios no Cpp2IL). Campos da classe dona incluem tipos
   de jogo (`Dictionary<LevelItem, Vector2> _savedLevelItemsPositions`,
   `Dictionary<ILevelConsumer, MonoBehaviour> _consumersControllers`),
   mas **esta máquina** não os toca: seus campos e suas chamadas
   medidas não envolvem nenhum valor `LevelItem`/`ILevelConsumer`/
   `LevelCharacter`.
5. **Fila (rev 2210)** — `tasks_main.json` re-verificado (SHA
   `c1c36dfa…`, revisão 2210, done=667, ready=11, pending=209,
   blocked=20, rejected=1, total 908): filho `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo? NÃO — em nenhuma chamada com
  resolução de metadados.** Os 3 alvos resolvidos são Unity-engine
  (`op_Equality`, `get_gameObject`) e QA
  (`QAAutoPlayUtils.ClickOnGameObjectWhenPossible`). Nenhum callee
  `PWC` fora de QA foi resolvido. Os 4 sites sem resolução miram a
  faixa `0x1b88xxx` de runtime, nas posições padrão de prólogo/epílogo
  de MoveNext (init único, helper de checagem de vtable, helper
  pós-store, caminho nulo); os nomes exatos não estão provados sem
  `metadata_methods.jsonl` e ficam como unknown U2 — a prova afirma
  que não existe dependência de jogo **nomeada** no fluxo medido, e o
  padrão faixa+posição sustenta (sem provar sozinho) o papel de
  plumbing de runtime desses helpers.
- **(b) Acionada por código de jogo ou só pelo harness de QA?
  QA-CONFINADO.** `Click(MonoBehaviour)` é `private` de
  `QAAutoPlayLevel` (linha 1677): só código dentro dessa classe QA
  pode criar este enumerador; nenhum chamador de código de jogo é
  possível por acessibilidade C#. O call site interno exato não é
  visível (U3).
- **(c) Tipos/campos compartilhados com sistemas de jogo? NÃO — nesta
  máquina.** Campos próprios: `int`, `object`, `MonoBehaviour`
  (engine). Os tipos de jogo aparecem só em campos da classe dona, não
  tocados por esta máquina.
- **(d) O motivo registrado bate com bytes + .cs? SIM.** O rótulo
  QA/automation bate com o namespace do dono (`PWC.QA.Autoplay`), com
  os callees resolvidos e com o confinamento do gatilho.

Conclusão: `hidden_dependency_proof = PROVEN` (no escopo declarado),
veredito **accept_exclusion_record**. A prova não certifica o lifecycle
da máquina — só que a exclusão não esconde dependência exigida visível
na evidência medida.

## Divergências encontradas

**Uma, registrada no `result.json` (a mesma do filho 1).** A spec diz
que `libil2cpp.so` está "404 on main (not versioned; user PC/Drive
only)" em `out/recon/il2cpp/libil2cpp.so`. Esse caminho continua 404
(verificado por HEAD nesta rodada), mas o arquivo **está** versionado
no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, SHA `b63661fa…`,
HEAD 200). `global-metadata.dat` e `metadata_methods.jsonl` continuam
404 em `out/recon/il2cpp/` (verificado nesta rodada). O `.so` não foi
baixado nem usado aqui (não havia jump table a resolver).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — lifecycle completo (corpo completo não provado, arestas de
  exceção não recuperadas, Dispose/Current/Reset ausentes).
- **U2** — nomes exatos dos 4 helpers sem resolução (`0x1b886e8`,
  `0x1b8885c`, `0x1b88694`, `0x1b88980`).
- **U3** — call site interno exato de `Click(MonoBehaviour)` dentro de
  `QAAutoPlayLevel` (o chamador é necessariamente interno à classe QA,
  mas o local exato não é visível).
- **U4** — internos de `ClickOnGameObjectWhenPossible` (o valor
  yieldado; corpo fora desta janela, começa em `0x21f2284`).
- **U5** — consumo do yield (quem aciona o enumerador após o yield e o
  que o valor significa para o driver).
- **U6 — dependências T022/T023/T024/T025** (bloqueiam a certificação
  completa de lifecycle, não a revisão da exclusão: nenhuma delas
  aparece como callee de jogo nomeado no fluxo medido).
- **U7** — tipos de jogo em campos da classe dona (`LevelItem`,
  `ILevelConsumer`) — não tocados por esta máquina.
- **U8** — cobertura global (este registro cobre exatamente 1 máquina).

## O que falta para os unknowns restantes

1. Resolução dos 4 helpers via `metadata_methods.jsonl` +
   `global-metadata.dat` (ambos 404; `.so` já está no repo em
   `il2cpp_in/`).
2. Resolução do call site de `Click(MonoBehaviour)` dentro de
   `QAAutoPlayLevel`.
3. Reconciliação/aceite de T024 e T025, e re-checagem deste registro.
4. Revisão independente deste registro antes do filho ir para done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai para certificação de lifecycle **não** está atendido:
  este registro revê a exclusão, não certifica lifecycle.
