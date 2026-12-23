# Notas — T026/STATE_MACHINE/020013b9 (lote 21, veredito de exclusão)

Máquina: `<PutItemsInCharactersHandsAndPlayCAAnimations>d__33`, typedef 5047, token `0x020013b9`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial.** Partial: the exclusion is NOT verified — the census reachable graph covers only the static-init prologue, and the jump-table state bodies (resolved in this run) call 17 distinct targets, 8 of them unidentified outside the QA neighbourhood, with no metadata available to name them; one of them (0x21efe78) is the factory of sibling machine 020013b8, which demonstrably reaches PWC.Level game code; T024/T025 are still pending and no driver is evidenced. The child stays pending, documented.

**Este registro é só a revisão da exclusão registrada, não um contrato de
lifecycle.** Nenhum estado, transição, efeito ou comportamento além do
medido foi inventado. A exclusão está documentada e contestada pela
evidência abaixo — não verificada.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013b9.json` (SHA `837ec212a22bb0379dd63d4689cfed575749265f2b073368b4b59aca15275a57`,
   verificado contra a spec antes de usar; metadados copiados verbatim para o
   `result.json`): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28717, token `0x0600702e`, rid 28718, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x21f87f8`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: início `0x21f87f8`, parada exclusiva `0x21f8d10`, 1304 bytes, `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f8d10`. 83 instruções alcançáveis **no grafo do censo**.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013b9.bin`: SHA `2419bf5ad33ef6f31679a981cc6ef2de66e8f770010d8dfbd0545fb609f79901` (1304 bytes), conferido contra `inspection.sha256` antes de desmontar. Desassembly independente (capstone 5.0.7): decodificação linear da janela inteira = 326 instruções; o grafo do censo cobre só 83 — **o censo é um subconjunto estrito**. 19 BL no grafo do censo, todos para `0x1b886e8` (static-init, sem nome); 2 edges `taken`, 1 `RET` (em `0x21f8d08`, contado separadamente), 1 `BR` (em `0x21f8928`, alvo nulo no censo).
3. **Despacho de estados** — Despacho por jump table: `ldr w8, [x19, #0x10]` (estado), `cmp w8, #3`, `b.hi` para o epílogo de retorno falso em `0x21f8cf4`; tabela de bytes em .rodata no vaddr `0xb56606` (`adrp x9, #0xb56000; add x9, x9, #0x606`), `ldrb w11, [x9, x8]`, `adr x10, #0x21f892c`, `add x10, x10, x11, lsl #2`, `br x10` em `0x21f8928`. Tabela resolvida nesta rodada a partir do `il2cpp_in/libil2cpp.so` no repo (apenas leituras por faixa): bytes `[0, 168, 180, 190]` → estados 0–3 entram em `0x21f892c`, `0x21f8bcc`, `0x21f8bfc`, `0x21f8c24` — todos endereços de instrução reais. O file offset da tabela é `0xb56606` (delta `0x0` do primeiro segmento LOAD, conferido nos program headers do ELF — o delta `0x4000` do segmento de texto **não** se aplica a .rodata; uma primeira leitura com o decimal errado devolveu ASCII `"icod"` e foi descartada e refeita com o offset correto).
4. **Chamadas** — No grafo do censo: 19 BL, todos para `0x1b886e8`. No span da jump table (`0x21f892c`–`0x21f8cf3`, decodificação linear): 38 sítios BL com 17 alvos distintos — não nomeados fora do bairro QA: `0x2eae6ec`, `0x2b311e0`, `0x2b31888`, `0x251279c`, `0x2515c10`, `0x2520358`, `0x2cf044c`, `0x2cf1f90`; no bairro QA, não nomeados: `0x21ef3fc`, `0x21efb58`, `0x21efe78`, `0x21effb8`. O alvo `0x21efe78` é nomeado `QAAutoPlayLevel.PutItemInCharacterHand` pelos censos irmãos `020013ba.json` e `020013bb.json` (mesmo lote, mesma base). Estado 1 chama `0x21ef3fc`, guarda o resultado em `current`, põe estado 2 e retorna verdadeiro; estado 2 limpa `current` e retorna verdadeiro com estado 3; estado 3 chama `0x2cf044c` / `0x2cf1f90` / `0x21efe78` e retorna falso.
5. **.cs do dono** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas; baixado da main uma vez para os 5 filhos do lote):
   Classe `private sealed class <PutItemsInCharactersHandsAndPlayCAAnimations>d__33 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1465–1502). Campos: `<>1__state` (`int`, 0x10), `<>2__current` (`object`, 0x18), `<>4__this` (`QAAutoPlayLevel`, 0x20), `<characters>5__2` (`List<LevelCharacter>`, 0x28), `<items>5__3` (`List<LevelItem>`, 0x30). Loads `[x19, #offset]` no disassembly: 0x10×4, 0x18×3, 0x20×1, 0x28×2, 0x30×2 — **offsets batem**. `MoveNext()` (linha 1488), `.ctor`, `Dispose`, `Reset`, ambos os `get_Current` — corpos vazios. Função de início `PutItemsInCharactersHandsAndPlayCAAnimations()` (linhas 1795–1796) com `[IteratorStateMachine(...)]`, corpo vazio. Lambdas `b__33_0`–`b__33_3` (linhas 58–64), corpos vazios.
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

(a) Não estabelecido: 8 alvos dos corpos de estado não têm nome em nenhum metadado disponível (`metadata_methods.jsonl` 404); não podem ser provados QA-only — e um deles (`0x21efe78`) é a factory da máquina irmã 020013b8, cujo MoveNext chama código de jogo `PWC.Level`. (b) Não estabelecido: nenhum `StartCoroutine`/`StopCoroutine` no arquivo (grep: 0) e nenhum chamador visível. (c) Não estabelecido: a máquina guarda `List<LevelCharacter>` e `List<LevelItem>` e chama endereços sem nome — não dá para decidir se são sistemas de jogo. (d) Não estabelecido: o grafo do censo cobre só o prólogo de static-init; os corpos reais de estado (resolvidos aqui via jump table) chamam alvos sem nome.

Conclusão: `hidden_dependency_proof = NOT PROVEN`. O veredito é **partial** e o
filho segue `pending`, documentado.

## file_offset

Este filho tem **0 `metadata_targets`** nas chamadas do censo — o delta **não** pode ser re-derivado dele. Julgado pelo delta do lote `0x4000` (provado pelos 10 alvos do filho 020013b8, pelos 3 de cada um de 020013ba/020013bb, pelos program headers do ELF e por uma conferência de 16 bytes do `.so` do repo contra o `.bin` deste lote, que bateu exatamente). MoveNext: vaddr `0x21f87f8` → file_offset `0x21f47f8` (derivado, sinalizado). Chamadas do grafo (`0x1b886e8` → `0x1b846e8`) e dos corpos de estado receberam file_offset pelo delta do lote, sinalizado como derivado em `calls[].file_offset_basis` / `jump_table_state_body_calls`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1 dependências T022–T025; U2 helpers `0x1b88xxx` sem nome; U3 driver (sem StartCoroutine/caller); U4 lifecycle além da janela MoveNext; U5 valores/efeitos de campos; U6 identidades dos chamados dos corpos de estado (17 alvos, 8 fora do bairro QA sem nome); U7 proveniência da jump table no censo (o censo registra o BR sem alvo); U8 cobertura global.**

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
