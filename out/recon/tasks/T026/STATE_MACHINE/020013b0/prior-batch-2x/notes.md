# Notas — T026/STATE_MACHINE/020013b0 (filho 3/5 do lote 21)

Máquina: `<DragVisibleLevelItemsToRandomDragActionConsumers>d__23`,
typedef 5038, token `0x020013b0`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`.
Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) aberta, não mergeada — base inalterada.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO PARCIAL, não um
contrato de lifecycle.** Recomendação: `partial` — segue pending,
documentado. A prova de que a exclusão não esconde dependência exigida
NÃO fecha: a janela medida chama código de jogo que a reimplementação
precisaria — incluindo uma chamada que muta estado de jogo —, compartilha
tipos de jogo nos campos e tem alvos de chamada que não podem ser
resolvidos estaticamente. Nenhum estado, transição, efeito ou semântica
de yield foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013b0.json` (SHA
   `779646f3635430bf43dd93ce9f2487b04a67036270a082c8399b414e85997d3e`,
   re-verificado contra a spec antes do uso — bate). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28663, token `0x06006ff8`, rid 28664,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f6798`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f6798`, fim exclusivo `0x21f74c0`, 3.368 bytes, `capped:
   false`, `complete_body_proven: false`, `next_metadata_start:
   0x21f74c0`. 842 instruções alcançáveis.
2. **Bin do censo** — `out/recon/t026-flow-census/020013b0.bin` (3.368
   bytes, SHA
   `46c8b21af5edd813a706392ee44dd1048e32c296b8c41a52afc7c677f684d7b2`,
   re-verificado contra `inspection.sha256` antes de desmontar — bate).
   Desmontado com capstone 5.0.7 (independente): as 842 instruções
   reproduzem exatamente os 842 endereços alcançáveis do censo, e cada
   `BL`/`BLR` do desassembly bate com o alvo do censo. Contagem
   estrita: 96 taken e 1 RET (`0x21f72dc`), RET nomeado separadamente,
   nunca contado como taken; 831 fallthrough.
3. **Desassembly (estrutura)** — Janela `0x21f6798`–`0x21f74c0`.
   Prólogo com frame (`sub sp, sp, #0xa0`, salva d8–d11/x19–x30);
   guarda de init estático seguida de uma sequência de 45 `BL` para o
   stub de runtime `0x1b886e8` (sites `0x21f67d4`–`0x21f69e4`) antes do
   despacho de estado, que lê o campo `[x19, #0x10]` (`<>1__state`)
   em `0x21f69f0`. O corpo consulta e muta o estado vivo do nível
   pelos callees de jogo nomeados (ver 4) e aciona um drag por
   `PWC.QA.Autoplay.QAAutoPlayLevel.DragLevelItemTo` em `0x21f748c`,
   mais os auxiliares de QA `GetVisibleObjects` e `GetVisibleConsumers`.
   4 chamadas indiretas `BLR` (sites `0x21f703c`, `0x21f7108`,
   `0x21f7240`, `0x21f7340`) despacham pelo slot de vtable `0x138`;
   os alvos são desconhecidos estaticamente. A janela termina em
   `0x21f74bc` com `BL` para o stub de runtime `0x1b88980`, cujo
   fallthrough sai da janela (fim exclusivo `0x21f74c0`). Nenhuma
   semântica de estado/yield, término, erro, cancelamento, Dispose,
   Current ou Reset é afirmada: a janela é um limite de inspeção
   (`complete_body_proven: false`) e nenhuma tabela de transições foi
   construída.
4. **Chamadas (138 no total)** — nomeadas com metadados (19 métodos
   distintos, 28 sites):
   - Código de jogo, 9 métodos, 10 sites:
     `LevelItemOrientationHandler.SetOrientation` (`0x21f6fd0`,
     muta estado de jogo),
     `CShapes.CShape.UpdateTransformDataIfNeeded` (`0x21f705c`),
     `PWC.GameShapeBase.GetWorldPosition` (`0x21f7410`),
     `Area.GetWorldPosition` (`0x21f7274`),
     `Area.UpdateBoneData`,
     `LevelCharacterInteractionHandler.GetAreaByType`,
     `LevelConsumerExtensionMethods.IsAlive`,
     `LevelUndroppableArea.SortedUndroppableAreas`,
     `LevelUtils.IsTouchingPointVisibleToUser` (2 sites).
   - QA, 3 métodos, 3 sites: `QAAutoPlayLevel.DragLevelItemTo`,
     `.GetVisibleObjects`, `.GetVisibleConsumers`.
   - UnityEngine, 6 métodos, 13 sites: `Component.get_transform`
     (4), `Transform.get_position` (3), `Behaviour.get_isActiveAndEnabled`
     (2), `Object.op_Inequality` (2), `Object.op_Equality`,
     `Renderer.get_bounds`.
   - `System.Object..ctor` (2 sites).
   - Sem metadados: 106 sites `BL` (28 alvos distintos, ver 5) e 4
     sites `BLR` com alvo nulo (ver 3).
5. **Alvos BL sem metadados — resolvidos só por endereço** — Os stubs
   de runtime conhecidos se repetem: `0x1b886e8` (45 sites, guarda de
   init estático), `0x1b88694` (11 sites, stub `B 0x1b7edbc`),
   `0x1b88970` (10 sites, `B 0x1bd86d0`), `0x1b8885c` (6 sites, entrada
   de jump table `B 0x1bbd2d8`), `0x1b7ba44` (4 sites), `0x1b88980`
   (2 sites), `0x1b88860` (1 site) — todos dentro do `libil2cpp.so`,
   com primeiros saltos na região de runtime (`0x1b4xxxx`–`0x1bdxxxx`).
   Os demais alvos distintos estão nas faixas `0x24fxxxx`–`0x2eaxxxx`
   (`0x24f0b84`, `0x24f17fc`, `0x2502fd0`, `0x250e30c`, `0x251279c`,
   `0x2517c40`, `0x251fc6c`, `0x2520358`, `0x2521fdc`, `0x28f8fa8`,
   `0x28f9b94`, `0x28f9d50`, `0x28fb570`, `0x28fb5e8`, `0x2b311e0`,
   `0x2b31888`, `0x2b5a3bc`, `0x2b5b5a0`, `0x2cf044c`, `0x2cf071c`,
   `0x2cf1f90`, `0x2eae6ec`); suas primeiras instruções chamam
   auxiliares de runtime (p. ex. `BL 0x1b7b99c` / `0x1b7b940` /
   `0x1b886e8`) ou endereços próximos nas mesmas faixas, mas os corpos
   não foram classificados e não há nome de metadados para eles nesta
   rodada. Sem `metadata_methods.jsonl` não dá para provar que não são
   código de jogo (ver U2). O `.so` usado é o mesmo dos filhos
   anteriores (`il2cpp_in/libil2cpp.so`, SHA `b63661fa…` verificado).
6. **file_offset (re-derivado dos metadata_targets do próprio filho)**
   — Todos os alvos com metadados concordam em delta `0x4000`
   (28 sites). O segmento executável ELF confirma o mesmo delta
   `0x4000`. `methods.move`: MoveNext vaddr `0x21f6798`, file_offset
   `0x21f2798`. File offsets de todas as 138 chamadas estão em
   `result.json`, `flow_census.calls` (alvos `BLR`: nulo).
7. **.cs do dono — MESMO arquivo dos filhos anteriores, já verificado**
   (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   1.819 linhas; copiado localmente, sem novo download). O que ele
   mostra para ESTA máquina:
   - Classe `private sealed class
     <DragVisibleLevelItemsToRandomDragActionConsumers>d__23 :
     IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1147–1188).
   - Campos com offsets RECUPERADOS: `<>1__state` (`int`, 0x10, linha
     1149), `<>2__current` (`object`, 0x18, linha 1150),
     `usedConsumersForLevelItems`
     (`Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>`, 0x20, linha
     1151), `<>4__this` (`QAAutoPlayLevel`, 0x28, linha 1152),
     `<>8__1` (`<>c__DisplayClass23_0`, 0x30, linha 1153),
     `maxLevelItems` (`int`, 0x38, linha 1154), `<levelItems>5__2`
     (`List<LevelItem>`, 0x40, linha 1155), `<counter>5__3` (`int`,
     0x48, linha 1156), `<itemsOnConsumerTries>5__4`
     (`Dictionary<LevelItem, ILevelConsumer>`, 0x50, linha 1157).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1174),
     ambos os `get_Current` (1177, 1180), `Reset` (1183), `Dispose`
     (1186).
   - `DragVisibleLevelItemsToRandomDragActionConsumers()` (linhas
     1738–1739) com `[IteratorStateMachine(typeof(
     <DragVisibleLevelItemsToRandomDragActionConsumers>d__23))]`,
     assinatura `private IEnumerator
     DragVisibleLevelItemsToRandomDragActionConsumers(int maxLevelItems
     = 5, Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>
     usedConsumersForLevelItems = null) { }`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) e o único uso do nome da máquina
     no arquivo é a própria declaração (linha 1739) — nada mostra
     como, ou se, a máquina é acionada, nem por código de jogo.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor
     de estado, nenhuma ordem de yield, nenhum comportamento de
     término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
     factory/ctor, nenhuma evidência de que algo no jogo execute esta
     máquina. A função de início sozinha NÃO certifica a coroutine.
8. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
9. **Entradas externas** — `global-metadata.dat` e
   `metadata_methods.jsonl`: 404 (confirmados por tentativa de leitura
   no filho 020013ae). `out/recon/il2cpp/libil2cpp.so`: 404 (confirmado
   no filho 020013ae). `il2cpp_in/libil2cpp.so`: 200, SHA verificado —
   ver divergência D1 (mesma dos filhos anteriores).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, chamadas, arestas | `out/recon/t026-flow-census/020013b0.json` | `779646f3…` |
| Bytes da janela + desassembly | `out/recon/t026-flow-census/020013b0.bin` | `46c8b21a…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e0654096…` |
| Stubs dos BL sem metadados; delta ELF 0x4000 | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | ver `result.json` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | ver `result.json` |
| Base rev 2210, HEAD 5b583264, PR #204 aberta | `batch-20-24/BASE_NOTE.md` | — |

## A checagem central (dependência requerida oculta)

(a) Os callees alcançam código de jogo? **Sim** — 9 métodos de jogo
nomeados em 10 sites, incluindo `SetOrientation`, que muta estado de
jogo, e consultas de forma/mundo (`UpdateTransformDataIfNeeded`,
`GetWorldPosition` em `PWC.GameShapeBase` e `Area`). A reimplementação
precisaria desse código; a máquina aciona comportamento de jogo, não
só o observa. A checagem NÃO fecha. (b) A máquina é acionada por
código de jogo ou só pelo harness de QA? Não provado a partir do
arquivo do dono (sem `StartCoroutine`, sem chamador); isso por si só
não é o que bloqueia a prova. (c) Tipos/campos compartilhados com
sistemas de jogo? **Sim** — `Dictionary<MonoBehaviour,
HashSet<ILevelConsumer>>`, `List<LevelItem>`,
`Dictionary<LevelItem, ILevelConsumer>` e uma closure gerada pelo
compilador (`<>c__DisplayClass23_0`): a máquina guarda referências
vivas a objetos do nível. A checagem NÃO fecha. (d) O motivo de
exclusão bate com bytes + `.cs`? Parcialmente: a posse é de QA
(namespace `PWC.QA.Autoplay`), mas a posse sozinha não prova que
nenhuma dependência exigida está escondida, diante das chamadas
diretas a código de jogo (incluindo uma mutação), dos 4 alvos `BLR`
irresolúveis estaticamente e dos 106 sites `BL` sem classificação.
Prova registrada como `NOT PROVEN`; veredito `partial`.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — dependências T022/T023/T024/T025 (T024 sem reconciliação,
  T025 parcial; não examinados nesta rodada).
- **U2** — identidades dos 28 alvos `BL` sem metadados e dos 4 alvos
  `BLR` (slot de vtable `0x138`). Resolve com:
  `metadata_methods.jsonl` (404) + observação em runtime.
- **U3** — todo o comportamento de lifecycle além da janela medida.
  Janela é limite de inspeção (`complete_body_proven: false`).
- **U4** — entrada/factory/ctor: função de início com o atributo, mas
  corpo vazio e sem `StartCoroutine` nem chamador no arquivo.
- **U5** — se algum método de jogo chamado por esta máquina
  (sobretudo o mutante `SetOrientation`) é lógica de jogo de escopo
  exigido cujo único acionador é esta máquina de QA, e o que cada um
  desses métodos faz (contratos fora deste filho).
- **U6** — semântica de valores dos campos em runtime (quais itens/
  consumidores são coletados, como o dicionário de tentativas evolui,
  o que a closure captura).
- **U7** — cobertura global: este registro cobre exatamente 1 máquina.

## Divergências encontradas

- **D1 — `libil2cpp.so` presente no repo, spec desatualizada** (mesma
  dos filhos anteriores). A spec diz "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`; esse caminho É 404, mas o arquivo
  ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, 200 on
  main, SHA `b63661fa…`, 74.680.624 bytes, verificado). A afirmação da
  spec vale só para o caminho antigo. `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes (404 confirmados no
  filho 020013ae).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente**.
- O aceite do pai como certificação de lifecycle **não** está atendido
  por este registro: ele revê a exclusão, não certifica lifecycle.
- O que falta para fechar a prova: `metadata_methods.jsonl` para
  classificar os 28 alvos sem metadados, resolução dos 4 alvos `BLR`
  (observação em runtime ou análise de vtable), contratos dos sistemas
  `PWC.Level`/`CShapes` sob seus próprios T-tasks com um censo de
  chamadores mostrando se o código de QA é o único chamador desses
  métodos de jogo (em especial `SetOrientation`), e a reconciliação
  de T024/T025.
