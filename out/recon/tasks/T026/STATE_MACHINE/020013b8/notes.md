# Notas — T026/STATE_MACHINE/020013b8 (lote 21, veredito de exclusão)

Máquina: `<PutItemInCharacterHand>d__35`, typedef 5046, token `0x020013b8`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial.** Partial: the recorded QA/automation/lobby exclusion is NOT verified — the measured MoveNext directly calls game code (PWC.Level.LevelCharacterInteractionHandler.TryGetHandItem, .GetAreaByType, Area.GetWorldPosition), so a required dependency may be hidden behind the exclusion; T024/T025 are still pending and no driver (StartCoroutine/caller) is evidenced. The child stays pending, documented.

**Este registro é só a revisão da exclusão registrada, não um contrato de
lifecycle.** Nenhum estado, transição, efeito ou comportamento além do
medido foi inventado. A exclusão está documentada e contestada pela
evidência abaixo — não verificada.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013b8.json` (SHA `21afe04a0103282ef8083ea8ef39cbf9d2820ac74c2e10e5e83ca3277d58394c`,
   verificado contra a spec antes de usar; metadados copiados verbatim para o
   `result.json`): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28711, token `0x06007028`, rid 28712, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x21f8590`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: início `0x21f8590`, parada exclusiva `0x21f8784`, 500 bytes, `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f8784`. 125 instruções alcançáveis.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013b8.bin`: SHA `729fbc6625ae8df4c754c38541e958c62e365274efd4f6372d7495e974116535` (500 bytes), conferido contra `inspection.sha256` antes de desmontar. Desassembly independente (capstone 5.0.7): 125 instruções — **coincidência exata** com o censo (nenhum endereço a mais ou a menos). 15 BL, todos conferidos contra a lista `calls` do censo; 24 edges `taken`, 1 `RET` (em `0x21f877c`, contado separadamente, nunca como taken), 0 `BR`.
3. **Despacho de estados** — Despacho de estado por comparação: `ldr w8, [x19, #0x10]` (campo de estado), `cmp w8, #1`, `b.eq` para a entrada do estado 1 em `0x21f86a8` (que zera o retorno, põe estado −1 e retorna falso); qualquer outro estado diferente de zero desvia para o epílogo de retorno falso em `0x21f8760`. Sem jump table (nenhum `br`).
4. **Chamadas** — Chamadas nomeadas pelo censo (`metadata_targets`): `UnityEngine.Object.op_Equality` (2×), `PWC.Level.LevelCharacterInteractionHandler.TryGetHandItem` (2×), `PWC.Level.LevelCharacterInteractionHandler.GetAreaByType` (1×), `Area.GetWorldPosition` (1×), `UnityEngine.Component.get_transform`, `UnityEngine.Transform.get_position`, `UnityEngine.Renderer.get_bounds`, `PWC.QA.Autoplay.QAAutoPlayLevel.DragTo` (1×). Não nomeados: `0x1b886e8`, `0x1b8885c`, `0x1b88694`, `0x1b88980` (helpers de runtime, sem nome em nenhum censo do lote).
5. **.cs do dono** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas; baixado da main uma vez para os 5 filhos do lote):
   Classe `private sealed class <PutItemInCharacterHand>d__35 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1425–1462). Campos: `<>1__state` (`int`, 0x10), `<>2__current` (`object`, 0x18), `character` (`LevelCharacter`, 0x20), `levelItem` (`LevelItem`, 0x28), `<>4__this` (`QAAutoPlayLevel`, 0x30). Todos os offsets aparecem como loads `[x19, #offset]` no disassembly (0x10×3, 0x18×1, 0x20×4, 0x28×4, 0x30×1) — **offsets do .cs e do binário batem**. `MoveNext()` (linha 1448), `.ctor`, `Dispose`, `Reset`, ambos os `get_Current` — todos com corpo vazio no Cpp2IL. Função de início `PutItemInCharacterHand(LevelCharacter character, LevelItem levelItem)` (linhas 1792–1793) com `[IteratorStateMachine(typeof(<PutItemInCharacterHand>d__35))]`, corpo vazio.
   **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
   (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
   O que o `.cs` **não** mostra: nenhum comportamento de MoveNext, nenhum valor de
   estado, nenhuma ordem de yield, nenhum comportamento de término/erro/
   cancelamento/Dispose/Current/Reset, nenhum byte de factory/ctor, nenhuma
   evidência de que algo no jogo execute esta máquina.
6. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json` (SHA
   `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas; não modificado.
   Título, typedef, token, dono, máquina e aceite batem com a spec
   (`specs_batch-21.json`, entrada do filho).
7. **Inputs externos** — tentativa de leitura (HTTP) em
   `il2cpp_in/libil2cpp.so`: **200** (presente no repo);
   `out/recon/il2cpp/libil2cpp.so`: **404**; `out/recon/il2cpp/global-metadata.dat`:
   **404**; `out/recon/il2cpp/metadata_methods.jsonl`: **404**. Ver divergências.

## Checagem central — dependência requerida oculta

(a) **FALHA — alcance de código de jogo PROVADO**: o MoveNext chama diretamente `TryGetHandItem`, `GetAreaByType` (ambos `PWC.Level`) e `Area.GetWorldPosition` — sistemas de gameplay (personagens, áreas, itens na mão), não QA. Reimplementar esta máquina exigiria esses sistemas. (b) Não estabelecido: nenhum `StartCoroutine`/`StopCoroutine` no arquivo (grep: 0 ocorrências) e nenhum chamador visível da função de início. (c) **FALHA**: a máquina guarda objetos vivos do jogo (`character: LevelCharacter`, `levelItem: LevelItem`). (d) **DIVERGENTE**: o motivo registrado ("exclusão QA/automation/lobby") não bate com bytes + .cs, que mostram chamadas a código de jogo.

Conclusão: `hidden_dependency_proof = NOT PROVEN`. O veredito é **partial** e o
filho segue `pending`, documentado.

## file_offset

Delta `0x4000` re-derivado dos 10 `metadata_targets` **do próprio filho** (ex.: `op_Equality` vaddr `0x3ccb8d8` − file_offset `0x3cc78d8` = `0x4000`; `TryGetHandItem` `0x22a435c` − `0x22a035c` = `0x4000`; `DragTo` `0x21f0ac8` − `0x21ecac8` = `0x4000`). MoveNext: vaddr `0x21f8590` → file_offset `0x21f4590`. Chamadas sem `metadata_targets` no censo (`0x1b886e8` etc.) receberam file_offset pelo delta do lote, sinalizado como derivado em `calls[].file_offset_basis`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1 dependências T022–T025; U2 helpers `0x1b88xxx` sem nome; U3 driver (sem StartCoroutine/caller); U4 lifecycle além da janela MoveNext; U5 valores/efeitos de campos; U6 efeitos das chamadas de jogo (`TryGetHandItem`, `GetAreaByType`, `GetWorldPosition`); U7 cobertura global.**

## Divergências encontradas

**Uma, em todos os 5 filhos do lote (registrada em cada veredito):** a spec diz
`out/recon/il2cpp/libil2cpp.so` "404 on main (not versioned; user PC/Drive
only)" — **caminho desatualizado**. O `.so` **está** versionado na main em
`il2cpp_in/libil2cpp.so` (commit d59ef7f3, 74.680.624 bytes, SHA `b63661fa…`,
HTTP 200 confirmado nesta rodada); só o caminho antigo `out/recon/il2cpp/` dá
404. `global-metadata.dat` e `metadata_methods.jsonl` continuam fora do repo
(404 confirmados). Efeito: as jump tables em .rodata puderam ser resolvidas
nesta rodada por leituras por faixa do `.so` no repo (020013b9, 020013bc); o
delta de texto `0x4000` foi verificado de forma independente contra o `.so`
(conferência de 16 bytes na janela de 020013b9 bateu exatamente com o `.bin`);
o segmento .rodata tem delta `0x0` (program headers do ELF) — o delta `0x4000`
**não** deve ser aplicado a .rodata. Nenhuma outra divergência: censo == spec
(SHA, bytes, instruções, status), fila == spec (id, dono, máquina, token,
dependências, aceite), `.cs` == dono/máquina do censo e da fila.

## O que falta para resolver o filho

1. Índice de metadados/codegen (`metadata_methods.jsonl` + `global-metadata.dat`,
   hoje 404 no main, só no PC/Drive do usuário) para nomear os alvos sem nome
   e os helpers `0x1b88xxx`.
2. Reconciliação/aceite de T024 e T025 (e exame de T022/T023) pelo plano do pai.
3. Resolução do driver: call-sites da função de início e eventual `StartCoroutine`.
4. Revisão independente deste veredito antes de qualquer mudança de estado do filho.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho depende
  dela, e o aceite do pai (T026) continua bloqueado por T024/T025 e pelos
  demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a exclusão
  registrada, não certifica lifecycle. Nenhum contrato semântico foi fabricado.
- Gate mecânico aplicado antes de terminar: todo endereço citado é instrução
  real no disassembly (checagem programática); toda linha `.cs` citada é
  declaração (não `[DebuggerHidden]`/branco); contagem strict taken vs RET
  (RET nomeado separadamente, nunca contado como taken); metadados do censo
  copiados verbatim do JSON baixado; nenhum hex escrito à mão na prosa — os
  valores vieram do censo, do disassembly ou do `.so` lido por faixa.
