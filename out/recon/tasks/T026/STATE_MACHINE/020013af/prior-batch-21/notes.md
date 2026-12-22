# Notas — T026/STATE_MACHINE/020013af (filho 2/5 do lote 21)

Máquina: `<DragVisibleLevelItemsToRandomConsumers>d__24`, typedef 5037,
token `0x020013af`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) aberta, não mergeada — base inalterada.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO PARCIAL, não um
contrato de lifecycle.** Recomendação: `partial` — segue pending,
documentado. A prova de que a exclusão não esconde dependência exigida
NÃO fecha: a janela medida chama código de jogo que a reimplementação
precisaria, compartilha tipos de jogo nos campos e tem alvos de chamada
que não podem ser resolvidos estaticamente. Nenhum estado, transição,
efeito ou semântica de yield foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013af.json` (SHA
   `a385e7fe809f1b4b45b7ebfaee38d93ec943e551e8c92a2bbcdd57135ed01f96`,
   re-verificado contra a spec antes do uso — bate). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28657, token `0x06006ff2`, rid 28658,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f5594`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f5594`, fim exclusivo `0x21f6608`, 4.212 bytes, `capped:
   false`, `complete_body_proven: false`, `next_metadata_start:
   0x21f6608`. 1.053 instruções alcançáveis.
2. **Bin do censo** — `out/recon/t026-flow-census/020013af.bin` (4.212
   bytes, SHA
   `0114bf68e680d5ec2ae8c331ff3247dfc4ef529333e0ea40a6dd4306f3706702`,
   re-verificado contra `inspection.sha256` antes de desmontar — bate).
   Desmontado com capstone 5.0.7 (independente): as 1.053 instruções
   reproduzem exatamente os 1.053 endereços alcançáveis do censo, e
   cada `BL`/`BLR` do desassembly bate com o alvo do censo. Contagem
   estrita: 150 taken e 1 RET (`0x21f5b58`), RET nomeado separadamente,
   nunca contado como taken; 1.034 fallthrough.
3. **Desassembly (estrutura)** — Janela `0x21f5594`–`0x21f6608`.
   Prólogo com frame grande (`sub sp, sp, #0xe0`, salva d8–d11/x19–x30);
   guarda de init estático (ldrb/tbnz em `0x21f55bc`) seguida de uma
   sequência de 35 `BL` para o stub de runtime `0x1b886e8` (sites
   `0x21f55d0`–`0x21f5768`) antes do despacho de estado, que lê o campo
   `[x19, #0x10]` (`<>1__state`) em `0x21f5784`. O corpo consulta o
   estado vivo do nível pelos callees de jogo nomeados (ver 4) e aciona
   drags por `PWC.QA.Autoplay.QAAutoPlayLevel.DragLevelItemTo` em 4
   sites (`0x21f6480`, `0x21f64e8`, `0x21f6570`, `0x21f65e8`), mais os
   auxiliares de QA `GetVisibleObjects` (`0x21f58f0`) e
   `GetVisibleConsumers` (`0x21f5930`) e `QAAutoPlayLevelMap.IsMatch`
   (`0x21f6104`, alvo `0x21f6608` = `next_metadata_start`). 6 chamadas
   indiretas `BLR` (sites `0x21f5da8`, `0x21f6004`, `0x21f6060`,
   `0x21f624c`, `0x21f6334`, `0x21f64b4`) despacham por slots de vtable
   (offsets `0x138`, `0x378`) e, em `0x21f624c`, por um ponteiro de
   função carregado de `[x8, #0x218]` (o delegate `consumerCondition`,
   `Predicate<ILevelConsumer>`); os alvos são desconhecidos
   estaticamente. A janela termina em `0x21f6604` com `BL` para o stub
   de runtime `0x1b88988`, cujo fallthrough sai da janela (fim
   exclusivo `0x21f6608`). Nenhuma semântica de estado/yield, término,
   erro, cancelamento, Dispose, Current ou Reset é afirmada: a janela
   é um limite de inspeção (`complete_body_proven: false`) e nenhuma
   tabela de transições foi construída.
4. **Chamadas (153 no total)** — nomeadas com metadados (27 métodos
   distintos, 57 sites):
   - Código de jogo (`PWC.Level.*`, `Area`, `Bounds1D`), 14 métodos,
     20 sites: `LevelConsumerExtensionMethods.IsAlive`,
     `LevelUtils.IsTouchingPointVisibleToUser` (5 sites),
     `LevelItem.HasLevelItemsOnSelf` (2 sites),
     `LevelCharacterInteractionHandler.CanEatOrDrink`,
     `.GetAreaByType`, `.TryGetClothingArea`,
     `LevelClothingItem.GetCategoryType`,
     `CharacterCategoryTypeLevelExtensionMethods.GetLevelClothingType`,
     `LevelDropArea.GetRandomPositionForItem`,
     `LevelDropAreaQuery.PerformBasicTests` (`PWC.Level.Queries`),
     `LevelUndroppableArea.SortedUndroppableAreas`,
     `Area.UpdateBoneData`, `Area.GetWorldPosition`,
     `Bounds1D..ctor`.
   - QA, 4 métodos, 7 sites: `QAAutoPlayLevel.DragLevelItemTo` (4),
     `.GetVisibleObjects`, `.GetVisibleConsumers`,
     `QAAutoPlayLevelMap.IsMatch`.
   - UnityEngine, 7 métodos, 29 sites: `Component.get_transform`
     (10), `Transform.get_position` (6), `Renderer.get_bounds` (3),
     `Behaviour.get_isActiveAndEnabled` (2), `Object.op_Equality`
     (2), `Object.op_Inequality` (2), `Transform.get_parent` (2).
   - `System.Object.GetType` (2 sites).
   - Sem metadados: 90 sites `BL` (21 alvos distintos, ver 5) e 6
     sites `BLR` com alvo nulo (ver 3).
5. **Alvos BL sem metadados — resolvidos só por endereço** — Os 4
   stubs de runtime conhecidos se repetem: `0x1b886e8` (35 sites,
   guarda de init estático), `0x1b88694` (11 sites, stub `B 0x1b7edbc`),
   `0x1b8885c` (9 sites, entrada de jump table `B 0x1bbd2d8`),
   `0x1b88970` (4 sites, `B 0x1bd86d0`), `0x1b7ba44` (4 sites),
   `0x1b88980`/`0x1b88988` (1 site cada) — todos dentro do
   `libil2cpp.so`, com primeiros saltos na região de runtime
   (`0x1b4xxxx`–`0x1bdxxxx`). Os demais alvos distintos estão nas
   faixas `0x24fxxxx`–`0x2eaxxxx` (`0x24f0fdc`, `0x24f1214`,
   `0x24f17fc`, `0x2502fd0`, `0x2512bf4`, `0x251daf0`, `0x2520358`,
   `0x28f2950`, `0x28f36fc`, `0x28f4ecc`, `0x2b311e0`, `0x2cf044c`,
   `0x2cf1f90`, `0x2eae6ec`); suas primeiras instruções chamam
   auxiliares de runtime (p. ex. `BL 0x1b7b99c`) ou endereços próximos
   nas mesmas faixas, mas os corpos não foram classificados e não há
   nome de metadados para eles nesta rodada. Sem
   `metadata_methods.jsonl` não dá para provar que não são código de
   jogo (ver U2). O `.so` usado é o mesmo do filho anterior
   (`il2cpp_in/libil2cpp.so`, SHA `b63661fa…` verificado).
6. **file_offset (re-derivado dos metadata_targets do próprio filho)**
   — Todos os alvos com metadados concordam em delta `0x4000`
   (57 sites). O segmento executável ELF confirma o mesmo delta
   `0x4000`. `methods.move`: MoveNext vaddr `0x21f5594`, file_offset
   `0x21f1594`. File offsets de todas as 153 chamadas estão em
   `result.json`, `flow_census.calls` (alvos `BLR`: nulo).
7. **.cs do dono — MESMO arquivo do filho anterior, já verificado**
   (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   1.819 linhas; copiado localmente, sem novo download). O que ele
   mostra para ESTA máquina:
   - Classe `private sealed class
     <DragVisibleLevelItemsToRandomConsumers>d__24 :
     IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1058–1101).
   - Campos com offsets RECUPERADOS: `<>1__state` (`int`, 0x10, linha
     1060), `<>2__current` (`object`, 0x18, linha 1061), `<>4__this`
     (`QAAutoPlayLevel`, 0x20, linha 1062), `consumerCondition`
     (`Predicate<ILevelConsumer>`, 0x28, linha 1063), `maxLevelItems`
     (`int`, 0x30, linha 1064), `<levelItems>5__2`
     (`List<LevelItem>`, 0x38, linha 1065), `<consumers>5__3`
     (`List<ILevelConsumer>`, 0x40, linha 1066), `<counter>5__4`
     (`int`, 0x48, linha 1067), `<usedConsumersCounters>5__5`
     (`Dictionary<ILevelConsumer, Int32>`, 0x50, linha 1068),
     `<consumer>5__6` (`ILevelConsumer`, 0x58, linha 1069),
     `<i>5__7` (`int`, 0x60, linha 1070).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1087),
     ambos os `get_Current` (1090, 1093), `Reset` (1096), `Dispose`
     (1099).
   - `DragVisibleLevelItemsToRandomConsumers()` (linhas 1735–1736)
     com `[IteratorStateMachine(typeof(
     <DragVisibleLevelItemsToRandomConsumers>d__24))]`, assinatura
     `private IEnumerator DragVisibleLevelItemsToRandomConsumers(int
     maxLevelItems = 5, Predicate<ILevelConsumer> consumerCondition =
     null) { }`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) e o único uso do nome da máquina
     no arquivo é a própria declaração (linha 1736) — nada mostra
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
   no filho anterior, 020013ae). `out/recon/il2cpp/libil2cpp.so`: 404
   (confirmado no filho anterior). `il2cpp_in/libil2cpp.so`: 200, SHA
   verificado — ver divergência D1 (mesma do filho anterior).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, chamadas, arestas | `out/recon/t026-flow-census/020013af.json` | `a385e7fe…` |
| Bytes da janela + desassembly | `out/recon/t026-flow-census/020013af.bin` | `0114bf68…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e0654096…` |
| Stubs dos BL sem metadados; delta ELF 0x4000 | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | ver `result.json` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | ver `result.json` |
| Base rev 2210, HEAD 5b583264, PR #204 aberta | `batch-20-24/BASE_NOTE.md` | — |

## A checagem central (dependência requerida oculta)

(a) Os callees alcançam código de jogo? **Sim** — 14 métodos de jogo
nomeados em 20 sites (`PWC.Level.*`, `Area`, `Bounds1D`), lendo estado
vivo do nível (vivo/morto, visibilidade, áreas, posições, roupas) e
decidindo drags. A reimplementação precisaria desse código; a máquina
está entrelaçada com os sistemas de jogo, não isolada atrás do rótulo
QA. A checagem NÃO fecha. (b) A máquina é acionada por código de jogo
ou só pelo harness de QA? Não provado a partir do arquivo do dono (sem
`StartCoroutine`, sem chamador); isso por si só não é o que bloqueia
a prova. (c) Tipos/campos compartilhados com sistemas de jogo? **Sim**
— `List<LevelItem>`, `List<ILevelConsumer>`,
`Dictionary<ILevelConsumer, Int32>`, `ILevelConsumer`,
`Predicate<ILevelConsumer>`: a máquina guarda referências vivas a
objetos do nível. A checagem NÃO fecha. (d) O motivo de exclusão bate
com bytes + `.cs`? Parcialmente: a posse é de QA (namespace
`PWC.QA.Autoplay`), mas a posse sozinha não prova que nenhuma
dependência exigida está escondida, diante das chamadas diretas a
código de jogo, dos 6 alvos `BLR` irresolúveis estaticamente e dos 90
sites `BL` sem classificação. Prova registrada como `NOT PROVEN`;
veredito `partial`.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — dependências T022/T023/T024/T025 (T024 sem reconciliação,
  T025 parcial; não examinados nesta rodada).
- **U2** — identidades dos 21 alvos `BL` sem metadados e dos 6 alvos
  `BLR` (vtable/delegate; um deles é o delegate `consumerCondition`).
  Resolve com: `metadata_methods.jsonl` (404) + observação em runtime.
- **U3** — todo o comportamento de lifecycle além da janela medida.
  Janela é limite de inspeção (`complete_body_proven: false`).
- **U4** — entrada/factory/ctor: função de início com o atributo, mas
  corpo vazio e sem `StartCoroutine` nem chamador no arquivo.
- **U5** — se algum método de jogo chamado por esta máquina é lógica
  de jogo de escopo exigido cujo único acionador é esta máquina de QA,
  e o que cada um desses métodos faz (contratos fora deste filho).
- **U6** — semântica de valores dos campos em runtime (quais itens/
  consumidores são coletados, como os contadores evoluem).
- **U7** — cobertura global: este registro cobre exatamente 1 máquina.

## Divergências encontradas

- **D1 — `libil2cpp.so` presente no repo, spec desatualizada** (mesma
  do filho 020013ae). A spec diz "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`; esse caminho É 404, mas o arquivo
  ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, 200 on
  main, SHA `b63661fa…`, 74.680.624 bytes, verificado). A afirmação da
  spec vale só para o caminho antigo. `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes (404 confirmados no
  filho anterior).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente**.
- O aceite do pai como certificação de lifecycle **não** está atendido
  por este registro: ele revê a exclusão, não certifica lifecycle.
- O que falta para fechar a prova: `metadata_methods.jsonl` para
  classificar os 21 alvos sem metadados, resolução dos 6 alvos `BLR`
  (observação em runtime ou análise de vtable/delegate), contratos
  dos sistemas `PWC.Level` sob seus próprios T-tasks com um censo de
  chamadores mostrando se o código de QA é o único chamador desses
  métodos de jogo, e a reconciliação de T024/T025.
