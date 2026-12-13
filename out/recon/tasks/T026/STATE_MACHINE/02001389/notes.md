# Notas — T026/STATE_MACHINE/02001389 (filho 1/5 do lote 20)

Máquina: `<Start>d__6`, typedef 4999, token `0x02001389`,
dono `PWC.QA.Level.LevelQAManager`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — o filho segue pending.** A exclusão registrada foi
revista contra bytes medidos, e a prova de que ela não esconde dependência
exigida **não fecha**: o MoveNext chama código de jogo
(`PWC.Level.LevelManager.IsManagerPostInit`) e o retorno dessa chamada
decide o rumo do fluxo. Nenhum contrato semântico de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census.json` baixado da main
   (`out/recon/t026-flow-census/02001389.json`, 16.482 bytes, SHA
   `cae3df129be81f719a8c6dc3a75308f0a18fab076596f69d5f8688d0b1dfd2d8`,
   re-verificado contra a spec — bate). Status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`. Método
   MoveNext: `method_definition_index` 28414, token `0x06006eff`, rid
   28415, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21eee94`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21eee94`, parada exclusiva `0x21eefa4`, 272 bytes, SHA
   `b6ad4cce42ecde068b166fcc6c9c0441a15c799fe40281c34960b341c23de3a7`,
   `next_metadata_start: 0x21eefa4`, `capped: false`,
   `complete_body_proven: false`. 68 instruções alcançáveis. Arestas:
   74 no total — 65 fallthrough, 8 taken, 1 RET (em `0x21eef9c`,
   contado separadamente, nunca como taken). `unknown_control: []`,
   `exception_edges_recovered: false`.
   (Atenção: o `bytes: 272` da spec é a contagem de bytes da janela de
   inspeção do MoveNext, não o tamanho do arquivo JSON do censo, que tem
   16.482 bytes.)
2. **.bin + desassembly independente** — `census.bin` baixado da main
   (`out/recon/t026-flow-census/02001389.bin`, 272 bytes, SHA
   `b6ad4cce…`, re-verificado contra `inspection.sha256` antes de
   desmontar). Desmontado com capstone 5.0.7 (ARM64, base `0x21eee94`):
   **68/68 endereços** iguais aos `reachable_addresses` do censo e os
   **11 BL** são o mesmo conjunto de sites/alvos do censo. Leitura do
   fluxo (só o que os bytes mostram): despacho de estado em
   `[x19, #0x10]` (offset `0x10`, bate com o campo `<>1__state` do .cs);
   caminho estado<2 zera o estado, faz uma checagem de palavra de vtable
   (`[x0, #0xe0]`, com chamada condicional a helper em `0x21eef4`),
   chama `IsManagerPostInit` em `0x21eefc` e testa o retorno com `tbz`
   em `0x21eef00`: bit 0 limpo → caminho de yield-null em `0x21eef7c`
   (current=null, estado=1, retorna true, re-poll no próximo resume);
   bit 0 setado → caminho `WaitForSeconds` (ctor em `0x21eef24`,
   current=`<WaitForSeconds>`, estado=2, retorna true). Caminho
   estado==2 em `0x21eef48`: carrega `<>4__this` de `[x19, #0x20]`
   (offset `0x20`, bate com o .cs), chama `LevelQAManager.Init` em
   `0x21eef60` e `MonoBehaviour.StartCoroutine` em `0x21eef70`, retorna
   false. `<>4__this` nulo cai numa chamada a helper em `0x21eefa0`.
   Taken condicionais: `0x21eeea8`, `0x21eeed4`, `0x21eeef0`,
   `0x21eef00`, `0x21eef48`, `0x21eef58` (6); taken incondicionais:
   `0x21eef44`, `0x21eef78` (2).
3. **Chamadas (11)** — 4 com `metadata_targets` resolvidos, 7 sem
   resolução:
   - `0x21eefc` BL `0x23045a0` → `PWC.Level.LevelManager.IsManagerPostInit`
     (Assembly-CSharp, token `0x06008498`, def idx 33943, file_offset
     `0x23005a0`) — **código de jogo, fora de QA/lobby/automation**.
   - `0x21eef24` BL `0x3cd11cc` → `UnityEngine.WaitForSeconds..ctor`
     (file_offset `0x3ccd1cc`).
   - `0x21eef60` BL `0x21ec4c0` → `PWC.QA.Level.LevelQAManager.Init`
     (token `0x06006ee6`, def idx 28389, file_offset `0x21e84c0`) — a
     função de início da máquina irmã `<Init>d__7` (filho 02001388).
   - `0x21eef70` BL `0x3ccbf8c` → `UnityEngine.MonoBehaviour.StartCoroutine`
     (file_offset `0x3cc7f8c`).
   - Sem resolução: `0x1b886e8` (sites `0x21eeeb4`, `0x21eeec0`),
     `0x1b8885c` (`0x21eeef4`), `0x1b88970` (`0x21eef10`), `0x1b88694`
     (`0x21eef34`, `0x21eef88`), `0x1b88980` (`0x21eefa0`).
   Delta file_offset re-derivado dos 4 alvos resolvidos **deste filho**:
   4/4 dão vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x21eee94`
   → file_offset `0x21eae94`. Os file_offsets dos 7 alvos sem resolução
   foram derivados por esse delta e marcados como não-pinned por
   metadados no `result.json`.
4. **.cs do dono — EXISTE e foi lido** — `owner.cs` baixado da main
   (`out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Level/LevelQAManager.cs`,
   5.115 bytes, 181 linhas, SHA
   `2d78fe0c836baa3ba9a47e0ec56257118fd7dd3ca0b4d4329cb7bb13c52d803b`).
   Classe `private sealed class <Start>d__6 : IEnumerator<Object>,
   IEnumerator, IDisposable` (linhas 106–142). Campos: `<>1__state`
   (`int`, offset `0x10`), `<>2__current` (`object`, `0x18`),
   `<>4__this` (`LevelQAManager`, `0x20`) — offsets batem com os
   acessos medidos no .bin. Métodos com corpo vazio no Cpp2IL: `MoveNext()`
   (linha 128), `.ctor` (126), `Dispose` (140), `Reset` (137), ambos os
   `get_Current` (131, 134). `Start()` (linhas 173–174) com
   `[IteratorStateMachine(typeof(<Start>d__6))]`, assinatura `private
   IEnumerator Start()`. `Init()` (linhas 165–166) com
   `[IteratorStateMachine(typeof(<Init>d__7))]`. **Nenhuma menção a
   `StartCoroutine` em todo o arquivo** (grep: 0 ocorrências) — nada
   mostra como, ou se, o `Start()` é acionado; a função de início
   sozinha não certifica a coroutine. A máquina irmã `<Init>d__7`
   (linhas 56–104) declara campos sobre tipos de jogo
   (`List<LevelCharacter>`, `List<PDPrefab>`, `Bounds`,
   `Dictionary<LevelCharacter, Vector2>`, `LevelCharacter`); o dono
   expõe singleton `Instance` (linhas 145–153), `Awake` (160),
   `OnDestroy` (168), `SwitchHands` (176) e `TryPutInHand` (178) sobre
   `LevelCharacter`/`LevelItem`.
5. **Fila (rev 2210)** — `tasks_main.json` re-verificado (SHA
   `c1c36dfa…`, revisão 2210, done=667, ready=11, pending=209,
   blocked=20, rejected=1, total 908): filho `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.

## A checagem central (dependência requerida oculta)

- **(a) Callees alcançam código de jogo? SIM.** `IsManagerPostInit`
  (`PWC.Level.LevelManager`, Assembly-CSharp) é chamado em `0x21eefc` e
  seu retorno decide o rumo do fluxo (`tbz` em `0x21eef00`): o laço de
  espera só avança para `Init` quando o LevelManager do jogo sinaliza
  pós-init. A reimplementação do comportamento observável desta máquina
  precisaria da semântica desse método de jogo, não certificada em
  nenhuma evidência desta rodada.
- **(b) Acionada por código de jogo ou só pelo harness de QA? NÃO
  PROVADO.** `<Start>d__6` é acionado pela mensagem `Start` do Unity se
  o componente estiver numa cena ativa — mas nada nesta rodada mostra
  quem adiciona o `LevelQAManager` à cena nem se o build distribuído o
  inclui. O único `StartCoroutine` medido é o que esta máquina faz
  (inicia `Init`).
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM.**
  `<>4__this` + a conclusão da máquina (iniciar `Init`) entregam o
  controle a uma máquina cujos campos cobrem `LevelCharacter`,
  `LevelItem`, `PDPrefab`, `Bounds`, `Vector2`; o dono manipula
  `LevelCharacter`/`LevelItem` em `SwitchHands`/`TryPutInHand`.
- **(d) O motivo registrado bate com bytes + .cs? PARCIALMENTE.** O
  rótulo QA/automation bate com o namespace do dono (`PWC.QA.Level`),
  mas os bytes mostram dependência viva de código de jogo — o motivo, por
  si só, não fecha a checagem de dependência oculta.
- **Adicional:** 7 dos 11 alvos de chamada não têm resolução de
  metadados (`metadata_methods.jsonl` 404), então o conjunto completo de
  callees não pode ser provado livre de jogo.

Conclusão: `hidden_dependency_proof = NOT PROVEN`, veredito **partial**.

## Divergências encontradas

**Uma, registrada no `result.json`.** A spec diz que `libil2cpp.so`
está "404 on main (not versioned; user PC/Drive only)" em
`out/recon/il2cpp/libil2cpp.so`. Esse caminho continua 404 (verificado
por HEAD nesta rodada), mas o arquivo **está** versionado no repo em
`il2cpp_in/libil2cpp.so` (commit d59ef7f3, SHA `b63661fa…`, HEAD 200).
A afirmação da spec está desatualizada quanto à disponibilidade do
arquivo no repo; só o caminho antigo é 404. `global-metadata.dat` e
`metadata_methods.jsonl` continuam 404 em `out/recon/il2cpp/`
(verificado nesta rodada). O `.so` não foi baixado nem usado aqui (não
havia jump table a resolver; o .bin foi desmontado direto com capstone).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — lifecycle completo (corpo completo não provado, arestas de
  exceção não recuperadas, Dispose/Current/Reset ausentes).
- **U2** — identidade dos 7 alvos de chamada sem resolução
  (`0x1b886e8`, `0x1b8885c`, `0x1b88970`, `0x1b88694`, `0x1b88980`).
- **U3** — semântica de `LevelManager.IsManagerPostInit` (dependência de
  jogo que trava o laço de espera).
- **U4** — lifecycle da irmã `Init` (`<Init>d__7`, filho 02001388), que
  esta máquina inicia ao concluir.
- **U5** — gatilho/ativação (quem adiciona o componente à cena; se o
  build distribuído o inclui).
- **U6 — dependências T022/T023/T024/T025** (T024 sem reconciliação,
  T025 parcial; T022/T023 não examinados).
- **U7** — valor do float de `WaitForSeconds` (`ldr s0, [x8, #0x110]`)
  e o objeto da checagem de vtable (`[x0, #0xe0]`) — não medidos.
- **U8** — cobertura global (este registro cobre exatamente 1 máquina).

## O que falta para resolver o veredito

1. Certificação de `IsManagerPostInit` + decisão sobre se uma máquina
   de QA travada em estado de jogo mantém a exclusão (com a dependência
   registrada) ou exige tratamento de escopo requerido.
2. Resolução dos 7 alvos sem metadados via `metadata_methods.jsonl` +
   `global-metadata.dat` (ambos 404; `.so` já está no repo em
   `il2cpp_in/`).
3. Veredito/contrato da irmã 02001388 (`<Init>d__7`).
4. Reconciliação/aceite de T024 e T025, e re-checagem deste registro.
5. Revisão independente deste registro antes de qualquer movimento do
   filho.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão,
  não certifica lifecycle nem verifica a exclusão.
