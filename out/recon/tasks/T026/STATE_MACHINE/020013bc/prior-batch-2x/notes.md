# Notas — T026/STATE_MACHINE/020013bc (lote 21, veredito de exclusão)

Máquina: `<RunGeneralCoroutine>d__5`, typedef 5050, token `0x020013bc`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial.** Partial: the exclusion is NOT verified — the census reachable graph covers only the static-init prologue, and the 19-state jump-table bodies (resolved in this run) call 23 distinct targets, 7 of them unidentified outside the QA neighbourhood (plus 13 unnamed QA-neighbourhood targets), with no metadata available to name them; T024/T025 are still pending and no driver is evidenced (RunGeneral() is a name only). The child stays pending, documented.

**Este registro é só a revisão da exclusão registrada, não um contrato de
lifecycle.** Nenhum estado, transição, efeito ou comportamento além do
medido foi inventado. A exclusão está documentada e contestada pela
evidência abaixo — não verificada.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013bc.json` (SHA `56f7b761081ba52d35f2a7419a09a51fc88af6b7f907417bd996582256e83ea3`,
   verificado contra a spec antes de usar; metadados copiados verbatim para o
   `result.json`): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28735, token `0x06007040`, rid 28736, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x21f90d0`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: início `0x21f90d0`, parada exclusiva `0x21f97b0`, 1760 bytes, `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f97b0`. 55 instruções alcançáveis **no grafo do censo**.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013bc.bin`: SHA `3e154a8c6478be003b6ff27a20801856dc63dcda3f61c813ca84b1ac0873cd85` (1760 bytes), conferido contra `inspection.sha256` antes de desmontar. Desassembly independente (capstone 5.0.7): decodificação linear da janela inteira = 440 instruções; o grafo do censo cobre só 55 — **o censo é um subconjunto estrito**. 10 BL no grafo do censo, todos para `0x1b886e8` (static-init, sem nome); 3 edges `taken`, 1 `RET` (em `0x21f9774`, contado separadamente), 1 `BR` (em `0x21f9190`, alvo nulo no censo).
3. **Despacho de estados** — Despacho por jump table: `ldr w8, [x19, #0x10]` (estado), `cmp w8, #0x12` (18), `b.hi` para o epílogo de retorno falso em `0x21f91a0`; tabela de halfwords em .rodata no vaddr `0xb5660a` (`adrp x9, #0xb56000; add x9, x9, #0x60a`), `ldrh w11, [x9, x8, lsl #1]`, `adr x10, #0x21f9194`, `add x10, x10, x11, lsl #2`, `br x10` em `0x21f9190`. Tabela resolvida nesta rodada a partir do `il2cpp_in/libil2cpp.so` no repo (apenas leituras por faixa): entradas `[5, 31, 45, 75, 87, 0, 91, 0, 103, 115, 131, 148, 166, 181, 244, 270, 287, 320, 337]` → estados 0–18 entram em `0x21f91a8`, `0x21f9210`, `0x21f9248`, `0x21f92c0`, `0x21f92f0`, `0x21f9194`, `0x21f9300`, `0x21f9194`, `0x21f9330`, `0x21f9360`, `0x21f93a0`, `0x21f93e4`, `0x21f942c`, `0x21f9468`, `0x21f9564`, `0x21f95cc`, `0x21f9610`, `0x21f9694`, `0x21f96d8` (estados 5 e 7 compartilham a entrada `0x21f9194`) — todos endereços de instrução reais. File offset da tabela `0xb5660a` (delta `0x0` do primeiro segmento LOAD, conferido nos program headers do ELF).
4. **Chamadas** — No grafo do censo: 10 BL, todos para `0x1b886e8`. No span da jump table (`0x21f9194`–`0x21f9768`, decodificação linear): 60 sítios BL com 23 alvos distintos — não nomeados fora do bairro QA: `0x28802a0`, `0x2cf044c`, `0x31df5c8`, `0x32cd13c`, `0x339a46c`; não nomeados na faixa UnityEngine: `0x3ccab90`, `0x3cd11cc`; no bairro QA, não nomeados: `0x21ef17c`, `0x21ef36c`, `0x21ef3fc`, `0x21ef470`, `0x21ef500`, `0x21ef584`, `0x21ef6f8`, `0x21ef7fc`, `0x21efb64`, `0x21efbf4`, `0x21efc4c`, `0x21efd60`, `0x21f0898`.
5. **.cs do dono** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas; baixado da main uma vez para os 5 filhos do lote):
   Classe `private sealed class <RunGeneralCoroutine>d__5 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1584–1621). Campos: `<>1__state` (`int`, 0x10), `<>2__current` (`object`, 0x18), `<>4__this` (`QAAutoPlayLevel`, 0x20), `<>8__1` (`<>c__DisplayClass5_0`, 0x28), `<i>5__2` (`int`, 0x30). Loads `[x19, #offset]` no disassembly: 0x10×20, 0x18×16, 0x20×1, 0x28×7, 0x30×3 — **offsets batem**. `MoveNext()` (linha 1607), `.ctor`, `Dispose`, `Reset`, ambos os `get_Current` — corpos vazios. Classe de closure `<>c__DisplayClass5_0` (linhas 238–248) com `character` (`LevelCharacter`, 0x10), `<>4__this` (0x18) e lambdas `<RunGeneralCoroutine>b__0` (linha 245) e `b__1` (linha 247), corpos vazios. Função de início `RunGeneralCoroutine()` (linhas 1806–1807) com `[IteratorStateMachine(...)]`, corpo vazio. `public void RunGeneral()` (linha 1804) existe logo acima, mas o corpo é vazio no Cpp2IL — é só um nome, não evidência de que acione a máquina.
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

(a) Não estabelecido: 7 alvos dos corpos de estado não têm nome fora do bairro QA (5) ou na faixa UnityEngine (2), e outros 13 no bairro QA também não têm nome — nenhum metadado disponível os nomeia (`metadata_methods.jsonl` 404); não podem ser provados QA-only. (b) Não estabelecido: nenhum `StartCoroutine`/`StopCoroutine` no arquivo (grep: 0); `RunGeneral()` é só um nome (corpo vazio). (c) Não estabelecido: a máquina guarda uma closure com `LevelCharacter` vivo e um contador de laço `<i>5__2`, e chama endereços sem nome — não dá para decidir se são sistemas de jogo. (d) Não estabelecido: o grafo do censo cobre só o prólogo de static-init; os 19 corpos de estado (resolvidos aqui via jump table) chamam alvos sem nome.

Conclusão: `hidden_dependency_proof = NOT PROVEN`. O veredito é **partial** e o
filho segue `pending`, documentado.

## file_offset

Este filho tem **0 `metadata_targets`** nas chamadas do censo — o delta **não** pode ser re-derivado dele. Julgado pelo delta do lote `0x4000` (mesma prova que em 020013b9). MoveNext: vaddr `0x21f90d0` → file_offset `0x21f50d0` (derivado, sinalizado). Chamadas do grafo (`0x1b886e8` → `0x1b846e8`) e dos corpos de estado receberam file_offset pelo delta do lote, sinalizado como derivado.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1 dependências T022–T025; U2 helpers `0x1b88xxx` sem nome; U3 driver (sem StartCoroutine/caller; `RunGeneral()` é só um nome); U4 lifecycle além da janela MoveNext; U5 valores/efeitos de campos; U6 identidades dos chamados dos corpos de estado (23 alvos, 7 sem nome fora do bairro QA); U7 proveniência da jump table no censo (o censo registra o BR sem alvo); U8 semântica do laço/closure (contador `<i>5__2`, lambdas `b__0`/`b__1`); U9 cobertura global.**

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
