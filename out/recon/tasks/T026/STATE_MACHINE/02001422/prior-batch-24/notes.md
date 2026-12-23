# Notas — T026/STATE_MACHINE/02001422 (lote 24)

Máquina: `<Wrapper_Internal>d__5`, typedef 5152, token `0x02001422`,
dono `PWC.QA.RTA.RTATaskCoroutineBridge`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`, PR #204 (lote 3) ainda aberta, não mergeada.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO (partial), não um
contrato de lifecycle.** Há uma janela limitada de MoveNext medida
(152 bytes, 38 instruções, `complete_body_proven: false`), mas a prova de
que a exclusão não esconde dependência exigida **não fecha**: os 4
callees têm `metadata_targets` vazios no censo, `metadata_methods.jsonl`
está 404 no main, e a rotina embrulhada é fornecida pelo chamador
(`public static Task Run(IEnumerator routine)`), sem nenhum chamador
visível no arquivo do dono. Nenhum estado, transição, efeito ou endereço
além da janela medida foi inventado. Recomendação: **partial — segue
pending, documentado**.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/02001422.json`
   (8.752 bytes, SHA
   `9ec71bf17e2ec99951e6ced76b0bafb409499e635560080982f33b0f8efd4853`,
   verificado contra a spec: **bate exatamente**). Método MoveNext:
   `method_definition_index` 29139, token `0x060071d4`, rid 29140, slot 6,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2236b80`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Janela de inspeção:
   início `0x2236b80`, parada exclusiva `0x2236c18`, 152 bytes,
   SHA `e0e139d45209c707f80497a95330c8bb08c83b565c397e8945b21909f0c6674c`,
   `raw_path: out/recon/t026-flow-census/02001422.bin`,
   `next_metadata_start: 0x2236c18`, `capped: false`,
   `complete_body_proven: false`. Fluxo: 38 instruções alcançáveis,
   42 arestas (5 taken, 36 fallthrough, 1 RET), 4 chamadas BL, todas
   com `metadata_targets: []`, `unknown_control: []`,
   `exception_edges_recovered: false`.
2. **`.bin` do censo** — `out/recon/t026-flow-census/02001422.bin`
   (152 bytes, SHA `e0e139d4…`, **bate com `inspection.sha256`**).
   Desmontado de forma independente com capstone 5.0.7 (ARM64): **38
   instruções, endereços idênticos à lista `reachable_addresses` do
   censo (0 diferenças)**. Recontagem das arestas a partir do arquivo
   baixado: 5 taken, 36 fallthrough, 1 RET, total 42 — igual ao censo.
   Alvos taken conferidos como instruções reais; o RET está em
   `0x2236c10` (instrução `ret` real, contada separadamente, nunca como
   taken).
3. **Forma do fluxo medida (só bytes, sem semântica inventada)** —
   Prólogo salva x30/x20/x19; um byte de flag estática é lido e um
   caminho de inicialização (carrega ponteiro de tabela, BL para
   `0x1b886e8`, marca a flag) é pulado quando a flag já está setada.
   Despacho de estado lê `[x19, #0x10]` (campo `<>1__state` segundo o
   `.cs`, linha 110): estado 1 vai para o caminho de `0x2236be0`;
   estado diferente de 0 e de 1 vai para o caminho de retorno falso;
   estado 0 carrega `[x19, #0x20]` (campo `routine`, linha 112), faz BL
   para `0x1b88694`, grava 1 no campo de estado e retorna verdadeiro.
   O caminho de estado 1 carrega `[x19, #0x28]` (campo `tcs`, linha
   113), grava -1 no estado; se `tcs` é nulo faz BL para `0x1b88980` na
   última instrução alcançável; senão carrega uma cadeia de ponteiros e
   faz BL para `0x2fc1730` com w1 = 1, e então retorna falso. **A janela
   termina no BL de `0x2236c14`**: seu fallthrough (`0x2236c18`) está
   fora da janela (aresta do censo `inside: false`). O que o corpo faz
   depois que esse BL retorna **não foi medido**.
4. **Callees — nenhum identificado.** Os 4 alvos BL têm
   `metadata_targets: []` no censo. Janelas de 64 bytes lidas
   (somente-leitura, Range) de `il2cpp_in/libil2cpp.so`:
   `0x1b886e8` é um thunk mínimo (BL interno para `0x1bc8270`,
   `dmb ish`, `ret`) seguido de entradas de jump table;
   `0x1b88694` começa com um branch incondicional para `0x1b7edbc`
   (slot de jump table); `0x1b88980` é um wrapper pequeno (dois BLs
   internos, `adrp`/`add`, branch para `0x1b4a124`); `0x2fc1730` é um
   início de função real que dereferencia uma cadeia de ponteiros a
   partir de x2, chama `0x2fc16e4`, retorna cedo sob condição, senão
   grava `0x2e` em w0 e faz tail-call para `0x33783f0`. **Nenhum nome
   foi atribuído a nenhum callee** — sem `metadata_methods.jsonl` não
   há mapeamento, e a forma da cadeia de ponteiros é relatada, não
   interpretada como um método .NET específico.
5. **file_offset re-derivado dos bytes DO PRÓPRIO filho (delta
   `0x4000`)** — Range fetch de 152 bytes no offset de arquivo
   `0x2232b80` em `il2cpp_in/libil2cpp.so` é **byte-idêntico ao `.bin`
   do censo** (mesmo SHA `e0e139d4…`). O delta não foi copiado de um
   delta global: foi provado aqui. MoveNext: file_offset `0x2232b80`.
   Chamadas (vaddr − `0x4000`): `0x1b886e8` → `0x1b846e8`;
   `0x1b88694` → `0x1b84694`; `0x2fc1730` → `0x2fbd730`;
   `0x1b88980` → `0x1b84980`. As janelas dos callees lidas nesses
   offsets desmontam em código coerente (thunks/jumps/função real), o
   que corrobora o delta também para elas.
6. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs`
   (4.792 bytes, 170 linhas, SHA
   `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3`):
   - Namespace `PWC.QA.RTA` (linha 1); classe
     `public static class RTATaskCoroutineBridge` (linha 3).
   - Classe `private sealed class <Wrapper_Internal>d__5 :
     IEnumerator<Object>, IEnumerator, IDisposable` (linhas 108–144).
   - Campos: `<>1__state` (`int`, linha 110, offset `0x10`),
     `<>2__current` (`object`, linha 111, `0x18`), `routine`
     (`IEnumerator`, linha 112, `0x20`), `tcs`
     (`TaskCompletionSource<Boolean>`, linha 113, `0x28`) — **os
     offsets batem com os três loads de campo medidos no disassembly**
     (`[x19, #0x10]`, `[x19, #0x20]`, `[x19, #0x28]`).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 130),
     `.ctor` (128), `Dispose` (142), `Reset` (139), ambos os
     `get_Current` (133, 136).
   - Função de início `Wrapper_Internal(IEnumerator routine,
     TaskCompletionSource<Boolean> tcs)` (linhas 166–167) com
     `[IteratorStateMachine(typeof(<Wrapper_Internal>d__5))]` —
     **privada, corpo vazio; a função de início sozinha NÃO certifica
     a coroutine**.
   - Entrada pública `public static Task Run(IEnumerator routine)`
     (linha 158): recebe a rotina embrulhada como argumento do
     chamador. **Nenhum chamador de `Run()` é visível neste arquivo.**
   - Campo `private static RTACoroutineRunner _runner;` (linha 146) e
     `EnsureRunner_Internal()` (linha 156), ambos só declarados.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) — nada mostra como, ou se, a
     máquina é acionada.
   - O que ele **não** mostra: nenhum comportamento de MoveNext além
     da janela medida, nenhum valor de estado, nenhuma ordem de yield,
     nenhum comportamento de término/erro/cancelamento/Dispose/
     Current/Reset, nenhum chamador de `Run()` ou de
     `Wrapper_Internal`, nenhuma evidência de que algo no jogo execute
     esta máquina, e nenhuma evidência sobre qual `IEnumerator`
     concreto é embrulhado.
7. **Fila (rev 2210)** — registro do filho lido em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`, 4.567.858 bytes,
   revisão confirmada 2210): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado. Bate com a spec exatamente.
8. **Inputs externos — verificação de ausência/presença**:
   `out/recon/il2cpp/global-metadata.dat` → **404** (confirmado);
   `out/recon/il2cpp/metadata_methods.jsonl` → **404** (confirmado);
   `out/recon/il2cpp/libil2cpp.so` → **404** (confirmado, nesse
   caminho). **Mas** `il2cpp_in/libil2cpp.so` **existe no main**
   (Range retornou HTTP 206, magic ELF confirmado) — ver
   "Divergências" abaixo.

## A checagem central (dependência requerida oculta)

- **(a) Os callees alcançam código de jogo? — NÃO FECHA.** Os 4 BLs
  têm `metadata_targets` vazios e não há índice de metadados para
  resolvê-los. Os três alvos na faixa `0x1b88xxx` são stubs de
  thunk/jump table cujos destinos finais não são identificados; o alvo
  `0x2fc1730` dereferencia uma cadeia de ponteiros e faz tail-call para
  `0x33783f0`, também não identificado. Nada prova que sejam só QA,
  só runtime, ou código de jogo.
- **(b) A máquina é acionada por código de jogo ou só pelo harness de
  QA? — NÃO FECHA.** A entrada é pública (`Run(IEnumerator)`), a
  rotina embrulhada é fornecida pelo chamador e opaca, nenhum chamador
  de `Run()` aparece no arquivo do dono, e não há `StartCoroutine` no
  arquivo. A rotina embrulhada pode ser qualquer `IEnumerator`
  fornecido por qualquer chamador, inclusive código de jogo.
- **(c) Tipos/campos compartilhados com sistemas de jogo? —
  PARCIALMENTE FECHA.** Os campos declarados são só tipos .NET
  genéricos (`IEnumerator`, `TaskCompletionSource<Boolean>`) — nenhum
  tipo de sistema de jogo é declarado na máquina. Mas a rotina
  embrulhada tem tipo concreto desconhecido e fornecido pelo chamador,
  então compartilhamento através dela não pode ser excluído.
- **(d) O motivo de exclusão registrado bate com bytes + `.cs`? —
  CONSISTENTE COMO REGISTRADO, NÃO VERIFICADO.** Namespace
  `PWC.QA.RTA`, classe-ponte de QA cuja única forma visível é embrulhar
  um `IEnumerator` fornecido pelo chamador num `Task`, bate com a
  redação da exclusão QA/automation/lobby. Consistência de nome e
  forma não é prova de que nenhuma dependência exigida está escondida.

**Resultado: `hidden_dependency_proof = NOT PROVEN` → veredito
partial.** As checagens (a) e (b) não fecham, e (c) só fecha em parte.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, status, janela, fluxo, 4 BLs sem metadata_targets | `out/recon/t026-flow-census/02001422.json` (baixado do main) | `9ec71bf1…` |
| `.bin` 152 B; disassembly capstone 38 instr., 0 divergências; arestas 5/36/1/42 | `out/recon/t026-flow-census/02001422.bin` | `e0e139d4…` |
| Classe/campos/métodos Cpp2IL, linhas; `Run` linha 158; `Wrapper_Internal` linhas 166–167; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` | `c3393115…` |
| Delta `0x4000` provado; janelas dos callees (64 B cada) | `il2cpp_in/libil2cpp.so` (só Range, `.so` inteiro NÃO baixado) | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 24 | `batch-20-24/specs_batch-24.json` | lido |
| Base (HEAD `5b583264`, rev 2210, PR #204 aberta) | `batch-20-24/BASE_NOTE.md` | lido |
| Formato do registro (modelo) | `pilot-results/020013cf/result.json` + `notes.md` + `claim.json` | lido |

SHAs dos inputs externos fixados (ausentes no main, não usados):
`global-metadata.dat` `1ea14cf5…`, `metadata_methods.jsonl` `7d6a73ce…`.

## Divergências encontradas

1. **`libil2cpp.so` — spec desatualizada quanto à disponibilidade.**
   A spec diz `out/recon/il2cpp/libil2cpp.so`, "404 on main (not
   versioned; user PC/Drive only)". O caminho
   `out/recon/il2cpp/libil2cpp.so` **é** 404 (confirmado nesta rodada),
   **mas** o mesmo arquivo **está versionado no repo em
   `il2cpp_in/libil2cpp.so`** (commit d59ef7f3, SHA `b63661fa…`):
   Range fetch retornou HTTP 206, magic ELF confirmado, e a janela de
   152 bytes no offset de arquivo `0x2232b80` é byte-idêntica ao `.bin`
   do censo. A entrada da spec está desatualizada como afirmação sobre
   disponibilidade. Impacto: o delta `0x4000` foi re-derivado dos bytes
   do próprio filho e as janelas dos callees foram inspecionadas
   somente-leitura; nenhum outro campo da spec foi afetado.
2. **Nenhuma outra divergência.** Censo == spec (SHA, bytes, status,
   instruções alcançáveis); fila == spec (id, dono, máquina, token,
   dependências, aceite); `.cs` == dono/máquina do censo e da fila;
   `tasks_main.json` == base registrada (rev 2210, SHA `c1c36dfa…`).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — dependências T022/T023/T024/T025 (blockers do aceite do
  pai; não examinadas nesta rodada).
- **U2** — identidades dos 4 callees BL (todos com `metadata_targets`
  vazios; `metadata_methods.jsonl` 404). Resolve com o índice de
  metadados do PC/Drive do usuário.
- **U3** — continuação do corpo após `0x2236c18` (a janela termina no
  fallthrough do último BL; `complete_body_proven: false`).
- **U4** — quem chama `Run()`, qual `IEnumerator` concreto é
  embrulhado, se algum código de jogo aciona a máquina; nenhum
  `StartCoroutine` no arquivo.
- **U5** — o que o caminho de estado 1 faz (o que a chamada para
  `0x2fc1730` faz com o `TaskCompletionSource`, e o que o ramo de
  `tcs` nulo em `0x1b88980` faz).
- **U6** — a qual classe/tipo pertence o guard de inicialização
  estática do prólogo e o que o BL de init (`0x1b886e8`) inicializa.
- **U7** — todo o comportamento de lifecycle além da janela medida
  (estados, yields, término, erro, cancelamento, Dispose, Current,
  Reset, efeitos).
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou
  os 1147 candidatos a closure.

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404 no
   main, só no PC/Drive do usuário) para nomear os 4 callees BL e
   checar seus namespaces (U2); então a checagem (a) pode fechar.
2. Resolução de call-sites de `Run()` + observação em runtime de
   quais rotinas são embrulhadas (U4); então a checagem (b) pode
   fechar.
3. Janela de inspeção mais larga após `0x2236c18` com prova de corpo
   completo (U3).
4. Revisão independente deste registro, e depois do futuro contrato
   completo, antes que o filho possa ser marcado como done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done deste
  filho depende dela, e o aceite do pai (T026) continua bloqueado por
  T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão registrada, não certifica lifecycle nem verifica a exclusão.
  Qualquer leitura futura que trate a consistência de nome/forma (QA)
  como prova de que a exclusão não esconde dependência exigida
  contradiz a evidência registrada aqui.
- O delta `0x4000` usado em `methods.move` e em `calls[]` foi provado
  para **este filho** por comparação byte a byte (janela do `.so` ==
  `.bin` do censo); não é um delta global assumido.
