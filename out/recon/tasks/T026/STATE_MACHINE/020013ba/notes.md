# Notas — T026/STATE_MACHINE/020013ba (lote 21, veredito de exclusão)

Máquina: `<PutRandomItemInCharacterHand>d__34`, typedef 5048, token `0x020013ba`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial.** Partial: the exclusion is NOT verified — this machine directly calls QAAutoPlayLevel.PutItemInCharacterHand, the factory of sibling machine 020013b8 (pending, same batch), whose measured MoveNext calls PWC.Level game code (TryGetHandItem, GetAreaByType, Area.GetWorldPosition); the dependency is therefore hidden behind the recorded QA exclusion; T024/T025 are still pending and no driver is evidenced. The child stays pending, documented.

**Este registro é só a revisão da exclusão registrada, não um contrato de
lifecycle.** Nenhum estado, transição, efeito ou comportamento além do
medido foi inventado. A exclusão está documentada e contestada pela
evidência abaixo — não verificada.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013ba.json` (SHA `32342e082a96f600cfc5fba9b541622a2a31e666aa1a7f4d8476a3bd296693d1`,
   verificado contra a spec antes de usar; metadados copiados verbatim para o
   `result.json`): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28723, token `0x06007034`, rid 28724, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x21f8d84`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: início `0x21f8d84`, parada exclusiva `0x21f8e60`, 220 bytes, `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f8e60`. 55 instruções alcançáveis.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013ba.bin`: SHA `e808eeefcb335738c0a443c83a2ed5a50daca8d53933eae117bfa302ef08b476` (220 bytes), conferido contra `inspection.sha256` antes de desmontar. Desassembly independente (capstone 5.0.7): 55 instruções — **coincidência exata** com o censo. 7 BL, todos conferidos contra a lista `calls` do censo; 8 edges `taken`, 1 `RET` (em `0x21f8e58`, contado separadamente), 0 `BR`.
3. **Despacho de estados** — Despacho de estado por comparação: `ldr w8, [x19, #0x10]` (campo de estado), `cmp w8, #1`, `b.eq` para a entrada do estado 1 em `0x21f8e00` (que zera o retorno, põe estado −1 e retorna falso); qualquer outro estado diferente de zero desvia para o epílogo de retorno falso. Sem jump table (nenhum `br`).
4. **Chamadas** — Chamadas nomeadas pelo censo (`metadata_targets`): `UnityEngine.Object.op_Equality` (1×), `PWC.QA.Autoplay.QAAutoPlayLevel.GetRandomVisibleLevelItem` (1×, `0x21eff1c`), `PWC.QA.Autoplay.QAAutoPlayLevel.PutItemInCharacterHand` (1×, `0x21efe78`) — esta última é a **função de início da máquina irmã 020013b8** (mesmo lote). Não nomeados: `0x1b886e8`, `0x1b8885c`, `0x1b88694`, `0x1b88980`.
5. **.cs do dono** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas; baixado da main uma vez para os 5 filhos do lote):
   Classe `private sealed class <PutRandomItemInCharacterHand>d__34 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1505–1542). Campos: `<>1__state` (`int`, 0x10), `<>2__current` (`object`, 0x18), `character` (`LevelCharacter`, 0x20), `<>4__this` (`QAAutoPlayLevel`, 0x28), `condition` (`Predicate<LevelItem>`, 0x30). Loads `[x19, #offset]` no disassembly: 0x10×3, 0x18×1, 0x20×2, 0x30×1 — **offsets observados batem com o .cs** (nenhum load de 0x28 nesta janela). `MoveNext()` (linha 1528), `.ctor`, `Dispose`, `Reset`, ambos os `get_Current` — corpos vazios. Função de início `PutRandomItemInCharacterHand(LevelCharacter character, Predicate<LevelItem> condition = null)` (linhas 1798–1799) com `[IteratorStateMachine(...)]`, corpo vazio.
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

(a) **FALHA (transitiva)**: a única chamada nomeada fora de UnityEngine/QA-helper é `PutItemInCharacterHand`, factory da máquina irmã 020013b8 (pending, mesmo lote) — cujo MoveNext medido nesta rodada chama `PWC.Level.LevelCharacterInteractionHandler.TryGetHandItem`, `.GetAreaByType` e `Area.GetWorldPosition`. Reimplementar esta máquina exige a máquina irmã, que exige sistemas de jogo. (b) Não estabelecido: nenhum `StartCoroutine`/`StopCoroutine` no arquivo (grep: 0) e nenhum chamador visível. (c) **FALHA**: guarda objeto vivo do jogo (`character: LevelCharacter`) e `Predicate<LevelItem> condition`, e os entrega à máquina 020013b8. (d) **DIVERGENTE (transitivo)**: o motivo registrado não cobre a dependência na máquina irmã.

Conclusão: `hidden_dependency_proof = NOT PROVEN`. O veredito é **partial** e o
filho segue `pending`, documentado.

## file_offset

Delta `0x4000` re-derivado dos 3 `metadata_targets` **do próprio filho** (`op_Equality` `0x3ccb8d8` − `0x3cc78d8`; `GetRandomVisibleLevelItem` `0x21eff1c` − `0x21ebf1c`; `PutItemInCharacterHand` `0x21efe78` − `0x21ebe78`). MoveNext: vaddr `0x21f8d84` → file_offset `0x21f4d84`. Chamadas sem `metadata_targets` receberam file_offset pelo delta do lote, sinalizado como derivado.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1 dependências T022–T025; U2 helpers `0x1b88xxx` sem nome; U3 driver (sem StartCoroutine/caller); U4 lifecycle além da janela MoveNext; U5 valores/efeitos de campos; U6 dependência transitiva de jogo via 020013b8 + corpo de `GetRandomVisibleLevelItem` não desmontado; U7 cobertura global.**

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
