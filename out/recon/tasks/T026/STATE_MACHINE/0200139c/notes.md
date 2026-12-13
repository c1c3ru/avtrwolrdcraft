# Notas — T026/STATE_MACHINE/0200139c (filho 3/5 do lote 20)

Máquina: `<Click>d__53`, typedef 5018, token `0x0200139c`,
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
   (`out/recon/t026-flow-census/0200139c.json`, 11.014 bytes, SHA
   `44e21b773d62f306397c3eff20e452a2d7c5c16ace1f2a57173abde16163c7f3`,
   re-verificado contra a spec — bate). Status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`. Método
   MoveNext: `method_definition_index` 28543, token `0x06006f80`, rid
   28544, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f2364`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f2364`, parada exclusiva `0x21f241c`, 184 bytes, SHA
   `01a90d98f64fca8be6199dc4c0b4589a56d1027934428afbb1562e3e38e4e9a2`,
   `next_metadata_start: 0x21f241c`, `capped: false`,
   `complete_body_proven: false`. 46 instruções alcançáveis. Arestas:
   51 no total — 43 fallthrough, 7 taken, 1 RET (em `0x21f2418`,
   contado separadamente, nunca como taken). `unknown_control: []`,
   `exception_edges_recovered: false`.
   (O `bytes: 184` da spec é a contagem de bytes da janela de inspeção
   do MoveNext, não o tamanho do arquivo JSON do censo, que tem 11.014
   bytes.)
2. **.bin + desassembly independente** — `census.bin` baixado da main
   (`out/recon/t026-flow-census/0200139c.bin`, 184 bytes, SHA
   `01a90d98…`, re-verificado contra `inspection.sha256` antes de
   desmontar). Desmontado com capstone 5.0.7 (ARM64, base `0x21f2364`):
   **46/46 endereços** iguais aos `reachable_addresses` do censo e os
   **5 BL** são o mesmo conjunto de sites/alvos do censo. Leitura do
   fluxo (só o que os bytes mostram): despacho de estado em
   `[x19, #0x10]` (offset `0x10`, bate com o campo `<>1__state` do .cs),
   compara com 1: estado==1 → caminho em `0x21f23e0` (estado=-1,
   retorna false); outro estado ≠0 → `0x21f23d8` (retorna false).
   Estado==0: estado=-1, carrega o campo `gameObject` de
   `[x19, #0x20]` (offset `0x20`, bate com o .cs), checagem de palavra
   de vtable (`[x0, #0xe0]`, com chamada condicional a helper em
   `0x21f23c0`), chama `UnityEngine.Object.op_Equality(gameObject,
   null)` em `0x21f23d0` e testa com `tbz` em `0x21f23d4`: nulo →
   retorna false; não-nulo → `0x21f23f0`, re-carrega o campo, chama
   `QAAutoPlayUtils.ClickOnGameObjectWhenPossible` em `0x21f23f4`,
   guarda o retorno como `<>2__current` (`str x0, [x19, #0x18]!`),
   chama helper em `0x21f2404`, estado=1, retorna true. Diferente da
   irmã `<Click>d__52` (0200139b), esta janela não tem chamada a
   `get_gameObject` (o campo já é `GameObject`) nem chamada a helper de
   caminho nulo. Taken condicionais: `0x21f2378`, `0x21f2398`,
   `0x21f239c`, `0x21f23bc`, `0x21f23d4` (5); taken incondicionais:
   `0x21f23dc`, `0x21f23ec` (2).
3. **Chamadas (5)** — 2 com `metadata_targets` resolvidos, 3 sem
   resolução:
   - `0x21f23d0` BL `0x3ccb8d8` → `UnityEngine.Object.op_Equality`
     (UnityEngine.CoreModule, token `0x060007c6`, def idx 87070,
     file_offset `0x3cc78d8`).
   - `0x21f23f4` BL `0x21f2284` →
     `PWC.QA.Autoplay.QAAutoPlayUtils.ClickOnGameObjectWhenPossible`
     (Assembly-CSharp, token `0x0600705b`, def idx 28762, file_offset
     `0x21ee284`) — o mesmo callee QA chamado pela irmã 0200139b.
   - Sem resolução: `0x1b886e8` (`0x21f2384`), `0x1b8885c`
     (`0x21f23c0`), `0x1b88694` (`0x21f2404`).
   Delta file_offset re-derivado dos 2 alvos resolvidos **deste filho**:
   2/2 dão vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x21f2364`
   → file_offset `0x21ee364`. Os file_offsets dos 3 alvos sem resolução
   foram derivados por esse delta e marcados como não-pinned por
   metadados no `result.json`.
4. **.cs do dono — EXISTE e foi lido** — `owner.cs` baixado da main
   (mesmo arquivo do filho 2, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   56.562 bytes, 1.819 linhas). Namespace `PWC.QA.Autoplay` (linha 1);
   classe `QAAutoPlayLevel` (linha 3). Classe `private sealed class
   <Click>d__53 : IEnumerator<Object>, IEnumerator, IDisposable`
   (linhas 304–339). Campos: `<>1__state` (`int`, offset `0x10`),
   `<>2__current` (`object`, `0x18`), `gameObject` (`GameObject`,
   `0x20`) — offsets batem com os acessos medidos no .bin. Métodos com
   corpo vazio no Cpp2IL: `MoveNext()` (linha 325), `.ctor` (323),
   `Dispose` (337), `Reset` (334), ambos os `get_Current` (328, 331).
   `Click(GameObject)` (linhas 1673–1674) com
   `[IteratorStateMachine(typeof(<Click>d__53))]`, assinatura `private
   IEnumerator Click(GameObject gameObject)`; a sobrecarga
   `Click(MonoBehaviour)` (linhas 1676–1677) usa `<Click>d__52`.
   **Nenhuma menção a `StartCoroutine` em todo o arquivo** (grep: 0
   ocorrências) e as únicas ocorrências de `Click(` são as duas
   declarações — nenhum call site visível neste arquivo. Campos da
   classe dona incluem tipos de jogo (`Dictionary<LevelItem, Vector2>`,
   `Dictionary<ILevelConsumer, MonoBehaviour>`), mas **esta máquina**
   não os toca.
5. **Fila (rev 2210)** — `tasks_main.json` re-verificado (SHA
   `c1c36dfa…`, revisão 2210, done=667, ready=11, pending=209,
   blocked=20, rejected=1, total 908): filho `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo? NÃO — em nenhuma chamada com
  resolução de metadados.** Os 2 alvos resolvidos são Unity-engine
  (`op_Equality`) e QA (`QAAutoPlayUtils.ClickOnGameObjectWhenPossible`).
  Nenhum callee `PWC` fora de QA foi resolvido. Os 3 sites sem resolução
  miram a faixa `0x1b88xxx` de runtime, nas posições padrão de
  prólogo/epílogo de MoveNext; os nomes exatos não estão provados sem
  `metadata_methods.jsonl` e ficam como unknown U2.
- **(b) Acionada por código de jogo ou só pelo harness de QA?
  QA-CONFINADO.** `Click(GameObject)` é `private` de `QAAutoPlayLevel`
  (linha 1674): só código dentro dessa classe QA pode criar este
  enumerador. O call site interno exato não é visível (U3).
- **(c) Tipos/campos compartilhados com sistemas de jogo? NÃO — nesta
  máquina.** Campos próprios: `int`, `object`, `GameObject` (engine).
- **(d) O motivo registrado bate com bytes + .cs? SIM.** O rótulo
  QA/automation bate com o namespace do dono, com os callees resolvidos
  e com o confinamento do gatilho. Observação de irmandade: o mesmo
  helper QA (`ClickOnGameObjectWhenPossible`, `0x21f2284`) é chamado
  também pela irmã 0200139b — as duas máquinas compartilham o helper
  QA, não código de jogo.

Conclusão: `hidden_dependency_proof = PROVEN` (no escopo declarado),
veredito **accept_exclusion_record**.

## Divergências encontradas

**Uma, registrada no `result.json` (a mesma dos filhos 1–2).** A spec diz
que `libil2cpp.so` está "404 on main (not versioned; user PC/Drive
only)" em `out/recon/il2cpp/libil2cpp.so`. Esse caminho continua 404
(verificado por HEAD nesta rodada), mas o arquivo **está** versionado
no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, SHA `b63661fa…`,
HEAD 200). `global-metadata.dat` e `metadata_methods.jsonl` continuam
404 em `out/recon/il2cpp/` (verificado nesta rodada). O `.so` não foi
baixado nem usado aqui.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — lifecycle completo (corpo completo não provado, arestas de
  exceção não recuperadas, Dispose/Current/Reset ausentes).
- **U2** — nomes exatos dos 3 helpers sem resolução (`0x1b886e8`,
  `0x1b8885c`, `0x1b88694`).
- **U3** — call site interno exato de `Click(GameObject)` dentro de
  `QAAutoPlayLevel`.
- **U4** — internos de `ClickOnGameObjectWhenPossible` (o valor
  yieldado; corpo fora desta janela).
- **U5** — consumo do yield (quem aciona o enumerador após o yield).
- **U6 — dependências T022/T023/T024/T025** (bloqueiam a certificação
  completa de lifecycle, não a revisão da exclusão).
- **U7** — tipos de jogo em campos da classe dona — não tocados por
  esta máquina.
- **U8** — cobertura global (este registro cobre exatamente 1 máquina).

## O que falta para os unknowns restantes

1. Resolução dos 3 helpers via `metadata_methods.jsonl` +
   `global-metadata.dat` (ambos 404; `.so` já está no repo em
   `il2cpp_in/`).
2. Resolução do call site de `Click(GameObject)` dentro de
   `QAAutoPlayLevel`.
3. Reconciliação/aceite de T024 e T025, e re-checagem deste registro.
4. Revisão independente deste registro antes do filho ir para done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai para certificação de lifecycle **não** está atendido:
  este registro revê a exclusão, não certifica lifecycle.
