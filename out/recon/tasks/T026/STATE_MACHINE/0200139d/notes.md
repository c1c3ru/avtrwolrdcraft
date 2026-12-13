# Notas — T026/STATE_MACHINE/0200139d (filho 4/5 do lote 20)

Máquina: `<ClickOnAllVisibleNonUIObjects>d__49`, typedef 5019, token
`0x0200139d`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: accept_exclusion_record.** A exclusão registrada foi revista
contra bytes medidos e nenhuma dependência exigida oculta aparece na
evidência medida: todos os callees com resolução de metadados são QA ou
Unity-engine, os 5 alvos genéricos sem resolução foram caracterizados
por desassembly somente-leitura do `libil2cpp.so` que agora está no repo
(trampolins de resolução genérica; nenhum BL direto para faixas de
código de jogo em janelas de 1024 bytes), a função de início é privada
da classe dona (QA) e os campos da máquina são só engine/QA/`GameObject[]`.
Nenhum contrato semântico de lifecycle foi fabricado; o aceite é da
revisão da exclusão, não uma certificação da máquina.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` baixado da main
   (`out/recon/t026-flow-census/0200139d.json`, 40.777 bytes, SHA
   `7197a6fe0f3db7582daaa8c608d5b0e96d26302f458077cc27bc7957ecb9e69b`,
   re-verificado contra a spec — bate). Status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`. Método
   MoveNext: `method_definition_index` 28549, token `0x06006f86`, rid
   28550, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f2490`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f2490`, parada exclusiva `0x21f2784`, 756 bytes, SHA
   `b8a02168ac9606c214b817dca3d3249d416a0d820f0aaf1312e17662539e5480`,
   `next_metadata_start: 0x21f2784`, `capped: false`,
   `complete_body_proven: false`. 189 instruções alcançáveis. Arestas:
   206 no total — 185 fallthrough, 20 taken, 1 RET (em `0x21f2778`,
   contado separadamente, nunca como taken). `unknown_control: []`,
   `exception_edges_recovered: false`.
   (O `bytes: 756` da spec é a contagem de bytes da janela de inspeção
   do MoveNext, não o tamanho do arquivo JSON do censo, que tem 40.777
   bytes.)
2. **.bin + desassembly independente** — `census.bin` baixado da main
   (`out/recon/t026-flow-census/0200139d.bin`, 756 bytes, SHA
   `b8a02168…`, re-verificado contra `inspection.sha256` antes de
   desmontar). Desmontado com capstone 5.0.7 (ARM64, base `0x21f2490`):
   **189/189 endereços** iguais aos `reachable_addresses` do censo e os
   **32 BL** são o mesmo conjunto de sites/alvos do censo. Leitura do
   fluxo (só o que os bytes mostram): despacho de estado em
   `[x19, #0x10]` (offset `0x10`, bate com o campo `<>1__state` do .cs);
   estado==1 → `0x21f26b0` (estado=-1, volta ao incremento do laço);
   outro estado ≠0 → retorna false. Estado==0: estado=-1, dois blocos
   de resolução de método genérico (slot de vtable `[x8, #0x80]` /
   `[x8, #0x88]`, resolve via helper `0x1b88970`, chama os trampolins
   `0x2eae6ec` e `0x2b31888`, guarda o resolvido no slot), chama
   `GetVisibleObjects` em `0x21f25d0`; o resultado passa por três
   chamadas encadeadas (`0x2515c10`, `0x250b074`, `0x251dfb8`) e vira o
   campo `GameObject[] <>7__wrap1` em `[x19, #0x28]` (offset `0x28`,
   bate com o .cs), com o índice em `[x19, #0x30]` zerado. Cabeça do
   laço em `0x21f2710`: lê o comprimento do array em `[x9, #0x18]`,
   compara o índice (`b.lt` em `0x21f2724` vai para o corpo em
   `0x21f26bc`; `b.hs` em `0x21f26bc` guarda para o helper de
   índice-fora-do-intervalo em `0x21f277c`); o elemento é lido em
   `[x8, #0x20]` (elementos do array em +`0x20`), testado contra nulo
   via `op_Equality` em `0x21f26ec` e via `ShouldConsiderObject` em
   `0x21f26fc` (`tbnz` em `0x21f2700` vai para o caminho de clique em
   `0x21f273c` quando verdadeiro); senão incrementa o índice em
   `0x21f2704` e repete. Índice == comprimento → limpa o campo do
   array e retorna false. Caminho de clique em `0x21f273c`: chama
   `QAAutoPlayLevel.Click` em `0x21f274c` com o elemento `GameObject`
   em x1 (portanto a sobrecarga `Click(GameObject)` — a máquina irmã
   `<Click>d__53`, filho 0200139c), guarda o enumerador retornado como
   `<>2__current`, estado=1, retorna true. Taken condicionais (17):
   `0x21f24ac`, `0x21f2530`, `0x21f2534`, `0x21f2550`, `0x21f2564`,
   `0x21f256c`, `0x21f25c0`, `0x21f25e0`, `0x21f25f8`, `0x21f2600`,
   `0x21f26bc`, `0x21f26d8`, `0x21f26f0`, `0x21f2700`, `0x21f2718`,
   `0x21f2724`, `0x21f273c`; taken incondicionais (3): `0x21f26ac`,
   `0x21f26b8`, `0x21f2738`.
3. **Chamadas (32)** — 4 com `metadata_targets` resolvidos, 28 sem
   resolução (copiadas verbatim do censo no `result.json`, sem
   re-digitação):
   - `0x21f25d0` BL `0x21efb58` → `PWC.QA.Autoplay.QAAutoPlayLevel.GetVisibleObjects`
     (token `0x06006f29`, def idx 28456, 1 parâmetro, file_offset
     `0x21ebb58`).
   - `0x21f26ec` BL `0x3ccb8d8` → `UnityEngine.Object.op_Equality`
     (file_offset `0x3cc78d8`).
   - `0x21f26fc` BL `0x21f0bf8` → `PWC.QA.Autoplay.QAAutoPlayLevel.ShouldConsiderObject`
     (token `0x06006f3a`, def idx 28473, 1 parâmetro, file_offset
     `0x21ecbf8`).
   - `0x21f274c` BL `0x21f0a54` → `PWC.QA.Autoplay.QAAutoPlayLevel.Click`
     (token `0x06006f33`, def idx 28466, 1 parâmetro, file_offset
     `0x21eca54`).
   - Sem resolução: `0x1b886e8` (9 sites), `0x1b8885c` (5), `0x1b88970`
     (2), `0x1b88694` (5), `0x1b88980` (`0x21f2780`), `0x1b88988`
     (`0x21f277c`), e os 5 alvos genéricos `0x2eae6ec`, `0x2b31888`,
     `0x2515c10`, `0x250b074`, `0x251dfb8` (ver item 4).
   Delta file_offset re-derivado dos 4 alvos resolvidos **deste filho**:
   4/4 dão vaddr − file_offset = `0x4000`, confirmado de forma
   independente pelos program headers do ELF do `libil2cpp.so`
   (segmento RX: Offset `0x1910d6c`, Vaddr `0x1914d6c`). MoveNext:
   vaddr `0x21f2490` → file_offset `0x21ee490`. Os file_offsets dos 28
   alvos sem resolução foram derivados por esse delta e marcados como
   não-pinned por metadados no `result.json`.
4. **Caracterização dos 5 alvos genéricos via `libil2cpp.so`** —
   `il2cpp_in/libil2cpp.so` baixado da main (74.680.624 bytes, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`
   re-verificado, ELF ARM64, guardado em
   `batch-20-24/inputs/libil2cpp.so` para o lote). Uso somente-leitura;
   nenhum código foi executado. Desmontadas janelas de 1024 bytes em
   cada alvo (file_offset = vaddr − `0x4000`):
   - `0x2eae6ec` e `0x2b31888`: trampolins de resolução genérica quase
     idênticos (prólogo `str x30, [sp, #-0x30]!`, BLs diretos só para
     helpers de runtime `0x1b88xxx`, salto indireto `br x3` para a
     instanciação resolvida).
   - `0x2515c10`, `0x250b074`, `0x251dfb8`: corpos de instanciação
     genérica cujos BLs diretos vão só para runtime il2cpp
     (`0x1b7xxxx`/`0x1b8xxxx`) e outras faixas de instanciação
     genérica (`0x191acb8`, `0x271f278`, `0x2766d68`, `0x27a2628`,
     `0x27a2bfc`, `0x27a3364`, `0x27a392c`, `0x27a39ec`, `0x27a3fc4`,
     `0x27a4084`, `0x2b6c1f8`, `0x31807e8`, `0x3180c28`, `0x318d628`,
     `0x3543b68`).
   - **Em nenhuma das cinco janelas de 1024 bytes há BL direto para a
     faixa Assembly-CSharp (`0x2100000`–`0x2400000`) nem para a faixa
     UnityEngine (`0x3c00000`–`0x3e00000`).** Isso caracteriza os alvos
     como plumbing genérico/LINQ (consistente com a forma no .cs: campo
     `GameObject[]` + lambdas Where/Select), mas **não os nomeia** — os
     MethodDefs exatos continuam sem prova sem `metadata_methods.jsonl`
     (U2). Os saltos `br x3` têm alvos data-driven e não são afirmados.
5. **.cs do dono — EXISTE e foi lido** — `owner.cs` baixado da main
   (mesmo arquivo dos filhos 2–3, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   56.562 bytes, 1.819 linhas). Namespace `PWC.QA.Autoplay` (linha 1);
   classe `QAAutoPlayLevel` (linha 3). Classe `private sealed class
   <ClickOnAllVisibleNonUIObjects>d__49 : IEnumerator<Object>,
   IEnumerator, IDisposable` (linhas 342–379). Campos: `<>1__state`
   (`int`, `0x10`), `<>2__current` (`object`, `0x18`), `<>4__this`
   (`QAAutoPlayLevel`, `0x20`), `<>7__wrap1` (`GameObject[]`, `0x28`),
   `<>7__wrap2` (`int`, `0x30`) — offsets batem com os acessos medidos
   no .bin (array + índice do laço). Métodos com corpo vazio no Cpp2IL:
   `MoveNext()` (linha 365), `.ctor` (363), `Dispose` (377), `Reset`
   (374), ambos os `get_Current` (368, 371).
   `ClickOnAllVisibleNonUIObjects()` (linhas 1679–1680) com
   `[IteratorStateMachine(typeof(<ClickOnAllVisibleNonUIObjects>d__49))]`,
   assinatura `private IEnumerator ClickOnAllVisibleNonUIObjects()`.
   Lambdas LINQ em `<>c`: `b__49_0` (linha 32,
   `Predicate<MonoBehaviour>`, campo estático `<>9__49_0` linha 24) e
   `b__49_1` (linha 34, `Func<MonoBehaviour, GameObject>`, campo
   `<>9__49_1` linha 25) — a forma Where/Select que produz o
   `GameObject[]`. **Nenhuma menção a `StartCoroutine` em todo o
   arquivo** (grep: 0 ocorrências). Campos da classe dona incluem tipos
   de jogo (`Dictionary<LevelItem, Vector2>`,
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
  resolução de metadados, e os 5 alvos genéricos foram caracterizados
  (não assumidos).** Os 4 resolvidos são QA (`GetVisibleObjects`,
  `ShouldConsiderObject`, `Click`) e Unity (`op_Equality`). Os 5
  genéricos formam a cadeia LINQ que constrói o `GameObject[]`
  (resolução com cache em slots de vtable; forma confirmada pelo .cs) e
  o desassembly do `.so` mostra que nenhum deles chama diretamente
  código de jogo em 1024 bytes. Os nomes exatos ficam como U2.
- **(b) Acionada por código de jogo ou só pelo harness de QA?
  QA-CONFINADO.** `ClickOnAllVisibleNonUIObjects()` é `private` de
  `QAAutoPlayLevel` (linha 1680). O call site interno exato não é
  visível (U3).
- **(c) Tipos/campos compartilhados com sistemas de jogo? NÃO — nesta
  máquina.** Campos próprios: `int`, `object`, `QAAutoPlayLevel`,
  `GameObject[]`, `int`. Os elementos do array são `GameObject`s
  filtrados pelo predicado QA e clicados via `Click(GameObject)` (a
  máquina irmã 0200139c).
- **(d) O motivo registrado bate com bytes + .cs? SIM.** O rótulo
  QA/automation bate com o namespace do dono, com os callees resolvidos
  e com o confinamento do gatilho.

Conclusão: `hidden_dependency_proof = PROVEN` (no escopo declarado),
veredito **accept_exclusion_record**. A prova não certifica o lifecycle
da máquina — só que a exclusão não esconde dependência exigida visível
na evidência medida.

## Divergências encontradas

**Uma, registrada no `result.json` (a mesma dos filhos 1–3), com um
acréscimo neste filho.** A spec diz que `libil2cpp.so` está "404 on main
(not versioned; user PC/Drive only)" em `out/recon/il2cpp/libil2cpp.so`.
Esse caminho continua 404 (verificado por HEAD nesta rodada), mas o
arquivo **está** versionado no repo em `il2cpp_in/libil2cpp.so`
(commit d59ef7f3, SHA `b63661fa…`, HEAD 200) — e **neste filho ele foi
efetivamente usado**, somente-leitura, para caracterizar os 5 alvos
genéricos. `global-metadata.dat` e `metadata_methods.jsonl` continuam
404 em `out/recon/il2cpp/` (verificado nesta rodada).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — lifecycle completo (corpo completo não provado, arestas de
  exceção não recuperadas, Dispose/Current/Reset ausentes).
- **U2** — nomes exatos dos 5 alvos genéricos (`0x2eae6ec`,
  `0x2b31888`, `0x2515c10`, `0x250b074`, `0x251dfb8`) e dos helpers
  `0x1b88xxx` — caracterizados pelo `.so`, não nomeados.
- **U3** — call site interno exato de `ClickOnAllVisibleNonUIObjects()`
  dentro de `QAAutoPlayLevel`.
- **U4** — internos de `GetVisibleObjects` / `ShouldConsiderObject` /
  `Click` (o `Click` chamado é a sobrecarga `GameObject`, por inferência
  do tipo do argumento — não por token resolvido).
- **U5** — consumo do yield (quem aciona o enumerador após o yield).
- **U6 — dependências T022/T023/T024/T025** (bloqueiam a certificação
  completa de lifecycle, não a revisão da exclusão).
- **U7** — tipos de jogo em campos da classe dona — não tocados por
  esta máquina.
- **U8** — cobertura global (este registro cobre exatamente 1 máquina).

## O que falta para os unknowns restantes

1. Resolução dos nomes dos 5 alvos genéricos via
   `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404; `.so`
   já está no repo em `il2cpp_in/`).
2. Resolução do call site de `ClickOnAllVisibleNonUIObjects()` dentro
   de `QAAutoPlayLevel`.
3. Reconciliação/aceite de T024 e T025, e re-checagem deste registro.
4. Revisão independente deste registro antes do filho ir para done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai para certificação de lifecycle **não** está atendido:
  este registro revê a exclusão, não certifica lifecycle.
- Correção de contagem feita durante o gate: os taken são 17
  condicionais + 3 incondicionais (o `b.hs` em `0x21f26bc` é
  condicional, não incondicional); o total 20 taken + 1 RET não mudou.
