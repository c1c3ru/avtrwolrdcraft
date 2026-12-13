# Notas — T026/STATE_MACHINE/0200139e (filho 5/5 do lote 20)

Máquina: `<ClickOnLevelChanger>d__20`, typedef 5020, token `0x0200139e`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: accept_exclusion_record.** A exclusão registrada foi revista
contra bytes medidos e nenhuma dependência exigida oculta aparece na
evidência medida: todos os callees com resolução de metadados são
Unity-engine ou namespace QA, o único alvo sem resolução fora do runtime
(`0x25cb0d0`, chamado duas vezes) foi caracterizado por desassembly
somente-leitura do `libil2cpp.so` que agora está no repo — incluindo um
nível abaixo (`0x2081dbc`, `0x3ca4a80`) — sem nenhum BL direto para
faixas de código de jogo em janelas de 1024 bytes, a função de início é
privada da classe dona (QA) e os campos da máquina são só engine/QA.
Nenhum contrato semântico de lifecycle foi fabricado; o aceite é da
revisão da exclusão, não uma certificação da máquina.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` baixado da main
   (`out/recon/t026-flow-census/0200139e.json`, 24.248 bytes, SHA
   `5ea0b8153bb8ae159ca2e06fb3491236be140fae5c7cfed47550070951bb996b`,
   re-verificado contra a spec — bate). Status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`. Método
   MoveNext: `method_definition_index` 28555, token `0x06006f8c`, rid
   28556, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f27f8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f27f8`, parada exclusiva `0x21f2994`, 412 bytes, SHA
   `94ec0d1db1e0c42009b61f10705f153a8572f9a9eba557bfac3e575de88f3fb1`,
   `next_metadata_start: 0x21f2994`, `capped: false`,
   `complete_body_proven: false`. 103 instruções alcançáveis. Arestas:
   114 no total — 99 fallthrough, 14 taken, 1 RET (em `0x21f298c`,
   contado separadamente, nunca como taken). `unknown_control: []`,
   `exception_edges_recovered: false`.
   (O `bytes: 412` da spec é a contagem de bytes da janela de inspeção
   do MoveNext, não o tamanho do arquivo JSON do censo, que tem 24.248
   bytes.)
2. **.bin + desassembly independente** — `census.bin` baixado da main
   (`out/recon/t026-flow-census/0200139e.bin`, 412 bytes, SHA
   `94ec0d1d…`, re-verificado contra `inspection.sha256` antes de
   desmontar). Desmontado com capstone 5.0.7 (ARM64, base `0x21f27f8`):
   **103/103 endereços** iguais aos `reachable_addresses` do censo e os
   **16 BL** são o mesmo conjunto de sites/alvos do censo. Leitura do
   fluxo (só o que os bytes mostram): despacho de estado em
   `[x19, #0x10]` (offset `0x10`, bate com o campo `<>1__state` do .cs);
   estados 1 e 2 → `0x21f28ec` (estado=-1, retorna false); outro estado
   ≠0 → retorna false. Estado==0: estado=-1, checa `<>4__this`
   (`[x19, #0x20]`) contra nulo, chama o alvo `0x25cb0d0` em `0x21f2878`
   com (this, slot estático `#0x200`) e testa o resultado com
   `op_Inequality(..., null)` em `0x21f28a8`: nulo → segundo bloco em
   `0x21f28fc`; não-nulo → `get_gameObject` em `0x21f28bc` e
   `FocusOnClickOn` em `0x21f28cc`, guarda o enumerador como
   `<>2__current`, estado=1, retorna true. O segundo bloco em
   `0x21f28fc` repete o padrão com o slot estático `#0x1f8` (chamada em
   `0x21f290c`, `op_Inequality` em `0x21f2934`, nulo → retorna false;
   senão `get_gameObject` em `0x21f2948` e `FocusOnClickOn` em
   `0x21f2958`), estado=2, retorna true. Ou seja: a máquina tenta dois
   lookups em sequência e yielda o `FocusOnClickOn` do primeiro
   não-nulo; se ambos forem nulos, retorna false. Taken condicionais
   (11): `0x21f2810`, `0x21f2848`, `0x21f2850`, `0x21f2854`,
   `0x21f2864`, `0x21f2890`, `0x21f28ac`, `0x21f28b0`, `0x21f291c`,
   `0x21f2938`, `0x21f293c`; taken incondicionais (3): `0x21f28e8`,
   `0x21f28f8`, `0x21f2978`.
3. **Chamadas (16)** — 6 ocorrências com `metadata_targets` resolvidos
   (3 alvos distintos), 10 sem resolução (copiadas verbatim do censo no
   `result.json`, sem re-digitação):
   - `0x21f28a8` / `0x21f2934` BL `0x3ccab90` →
     `UnityEngine.Object.op_Inequality` (token `0x060007c7`, def idx
     87071, 2 parâmetros, file_offset `0x3cc6b90`).
   - `0x21f28bc` / `0x21f2948` BL `0x3cc84e4` →
     `UnityEngine.Component.get_gameObject` (token `0x060006e7`, def idx
     86847, file_offset `0x3cc44e4`).
   - `0x21f28cc` / `0x21f2958` BL `0x21ef76c` →
     `PWC.QA.Autoplay.QAAutoPlayLevel.FocusOnClickOn` (token `0x06006f13`,
     def idx 28434, 1 parâmetro, file_offset `0x21eb76c`).
   - Sem resolução: `0x25cb0d0` (`0x21f2878`, `0x21f290c`),
     `0x1b886e8` (3 sites), `0x1b8885c` (2), `0x1b88694` (2), `0x1b88980`
     (`0x21f2990`).
   Delta file_offset re-derivado dos 3 alvos distintos resolvidos
   **deste filho**: 3/3 dão vaddr − file_offset = `0x4000`. MoveNext:
   vaddr `0x21f27f8` → file_offset `0x21ee7f8`. Os file_offsets dos
   alvos sem resolução foram derivados por esse delta e marcados como
   não-pinned por metadados no `result.json`.
4. **Caracterização de `0x25cb0d0` via `libil2cpp.so`** —
   `il2cpp_in/libil2cpp.so` (o mesmo arquivo baixado e verificado no
   filho 4: 74.680.624 bytes, SHA `b63661fa…`, guardado em
   `batch-20-24/inputs/libil2cpp.so`). Uso somente-leitura; nenhum
   código executado. Janela de 1024 bytes no alvo (file_offset =
   vaddr − `0x4000`): BLs diretos só para runtime il2cpp
   (`0x1b7xxxx`/`0x1b8xxxx`) e faixas de instanciação genérica
   (`0x2081dbc`, `0x25128e0`, `0x251dfb8` — o mesmo `0x251dfb8` da
   cadeia do filho 4 — `0x2521fdc`, `0x25cb0f8`, `0x25cb370`,
   `0x2712668`, `0x271475c`, `0x2b311e0`, `0x2b31bdc`), mais **um** BL
   para a faixa UnityEngine (`0x3ca4a80`). Um nível abaixo:
   - `0x2081dbc` (1024 bytes): BLs só para runtime, faixas genéricas
     (`0x2cefee8`, `0x2cf071c`, `0x2cf20e8`) e faixa UnityEngine
     (`0x3ca4864`, `0x3ca5b88`, `0x3ccab90` = `op_Inequality`,
     `0x3ccb8d8` = `op_Equality`, `0x3cce6d0`, `0x3cd4474`,
     `0x3d0bef8`, `0x3d0c9cc`). Abre com saves de registradores de
     ponto flutuante (`stp d9, d8`) — observação consistente com
     matemática do engine, não uma identificação.
   - `0x3ca4a80` (1024 bytes): BLs só para runtime e faixas genéricas
     (`0x32cd86c`, `0x33593d8`).
   - **Em nenhuma das três janelas de 1024 bytes há BL direto para a
     faixa Assembly-CSharp (`0x2100000`–`0x2400000`).** Isso caracteriza
     `0x25cb0d0` como plumbing de lookup engine/framework (consistente
     com as duas chamadas receberem slots estáticos diferentes,
     provavelmente dois tipos a procurar), mas **não o nomeia** — o
     MethodDef exato e os valores dos dois argumentos estáticos
     continuam sem prova sem `metadata_methods.jsonl` (U2).
5. **.cs do dono — EXISTE e foi lido** — `owner.cs` baixado da main
   (mesmo arquivo dos filhos 2–4, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   56.562 bytes, 1.819 linhas). Namespace `PWC.QA.Autoplay` (linha 1);
   classe `QAAutoPlayLevel` (linha 3). Classe `private sealed class
   <ClickOnLevelChanger>d__20 : IEnumerator<Object>, IEnumerator,
   IDisposable` (linhas 382–419). Campos: `<>1__state` (`int`,
   `0x10`), `<>2__current` (`object`, `0x18`), `<>4__this`
   (`QAAutoPlayLevel`, `0x20`) — offsets batem com os acessos medidos
   no .bin. Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha
   403), `.ctor` (401), `Dispose` (415), `Reset` (412), ambos os
   `get_Current` (406, 409). `ClickOnLevelChanger()` (linhas 1684–1685)
   com `[IteratorStateMachine(typeof(<ClickOnLevelChanger>d__20))]`,
   assinatura `private IEnumerator ClickOnLevelChanger()`.
   `FocusOnClickOn(GameObject)` (linhas 1759–1760) com
   `[IteratorStateMachine(typeof(<FocusOnClickOn>d__21))]`; a máquina
   `<FocusOnClickOn>d__21` está na linha 1310. **Nenhuma menção a
   `StartCoroutine` em todo o arquivo** (grep: 0 ocorrências). Campos da
   classe dona incluem tipos de jogo (`Dictionary<LevelItem, Vector2>`,
   `Dictionary<ILevelConsumer, MonoBehaviour>`), mas **esta máquina**
   não os toca.
6. **Fila (rev 2210)** — `tasks_main.json` re-verificado (SHA
   `c1c36dfa…`, revisão 2210, done=667, ready=11, pending=209,
   blocked=20, rejected=1, total 908): filho `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo? NÃO — em nenhuma chamada com
  resolução de metadados, e o alvo sem resolução foi caracterizado um
  nível abaixo.** Os resolvidos são Unity (`op_Inequality`,
  `get_gameObject`) e QA (`FocusOnClickOn`). O `0x25cb0d0` foi
  caracterizado (não assumido): corpo + um nível abaixo só chamam
  runtime, faixas genéricas e engine; nenhum BL direto para
  Assembly-CSharp em 1024 bytes por janela. O nome exato fica como U2.
- **(b) Acionada por código de jogo ou só pelo harness de QA?
  QA-CONFINADO.** `ClickOnLevelChanger()` é `private` de
  `QAAutoPlayLevel` (linha 1685). O call site interno exato não é
  visível (U3).
- **(c) Tipos/campos compartilhados com sistemas de jogo? NÃO — nesta
  máquina.** Campos próprios: `int`, `object`, `QAAutoPlayLevel`. Os
  valores yieldados vêm do enumerador QA `FocusOnClickOn` sobre um
  `GameObject` do engine.
- **(d) O motivo registrado bate com bytes + .cs? SIM.** O rótulo
  QA/automation bate com o namespace do dono, com os callees resolvidos
  e com o confinamento do gatilho.

Conclusão: `hidden_dependency_proof = PROVEN` (no escopo declarado),
veredito **accept_exclusion_record**.

## Divergências encontradas

**Uma, registrada no `result.json` (a mesma dos filhos 1–4).** A spec diz
que `libil2cpp.so` está "404 on main (not versioned; user PC/Drive
only)" em `out/recon/il2cpp/libil2cpp.so`. Esse caminho continua 404
(verificado por HEAD nesta rodada), mas o arquivo **está** versionado
no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, SHA `b63661fa…`,
HEAD 200) — e foi usado somente-leitura neste filho para caracterizar
`0x25cb0d0`. `global-metadata.dat` e `metadata_methods.jsonl`
continuam 404 em `out/recon/il2cpp/` (verificado nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — lifecycle completo (corpo completo não provado, arestas de
  exceção não recuperadas, Dispose/Current/Reset ausentes).
- **U2** — nome exato de `0x25cb0d0` e dos helpers `0x1b88xxx`, e os
  valores dos dois argumentos estáticos (`#0x200`, `#0x1f8`).
- **U3** — call site interno exato de `ClickOnLevelChanger()` dentro de
  `QAAutoPlayLevel`.
- **U4** — internos de `FocusOnClickOn` (o valor yieldado; corpo fora
  desta janela).
- **U5** — consumo do yield (quem aciona o enumerador após o yield).
- **U6 — dependências T022/T023/T024/T025** (bloqueiam a certificação
  completa de lifecycle, não a revisão da exclusão).
- **U7** — tipos de jogo em campos da classe dona — não tocados por
  esta máquina.
- **U8** — cobertura global (este registro cobre exatamente 1 máquina).

## O que falta para os unknowns restantes

1. Resolução do nome de `0x25cb0d0` via `metadata_methods.jsonl` +
   `global-metadata.dat` (ambos 404; `.so` já está no repo em
   `il2cpp_in/`), mais leitura dos dois slots estáticos.
2. Resolução do call site de `ClickOnLevelChanger()` dentro de
   `QAAutoPlayLevel`.
3. Reconciliação/aceite de T024 e T025, e re-checagem deste registro.
4. Revisão independente deste registro antes do filho ir para done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai para certificação de lifecycle **não** está atendido:
  este registro revê a exclusão, não certifica lifecycle.
