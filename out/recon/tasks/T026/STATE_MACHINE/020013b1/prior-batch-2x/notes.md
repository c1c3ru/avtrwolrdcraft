# Notas — T026/STATE_MACHINE/020013b1 (filho 4/5 do lote 21)

Máquina: `<DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22`,
typedef 5039, token `0x020013b1`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`.
Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) aberta, não mergeada — base inalterada.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO PARCIAL, não um
contrato de lifecycle.** Recomendação: `partial` — segue pending,
documentado. A prova de que a exclusão não esconde dependência exigida
NÃO fecha: o único callee nomeado é de QA, mas 41 dos 42 sites de
chamada não têm classificação — incluindo stubs indiretos PLT, uma
função real sem nome e um alvo cujos bytes nem decodificam como código
— e os campos compartilham tipos de jogo. Nenhum estado, transição,
efeito ou semântica de yield foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013b1.json` (SHA
   `29a72a47479e6d855b4817093c82de39020631e42a0a7d3a83222566908381d9`,
   re-verificado contra a spec antes do uso — bate). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28669, token `0x06006ffe`, rid 28670,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f7534`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f7534`, fim exclusivo `0x21f78ac`, 888 bytes, `capped:
   false`, `complete_body_proven: false`, `next_metadata_start:
   0x21f78ac`. 220 instruções alcançáveis.
2. **Bin do censo** — `out/recon/t026-flow-census/020013b1.bin` (888
   bytes, SHA
   `c0eda23ea43bdc3797ec5df1f2cf1dee6af6cd19918ca25a021ff716c6380b56`,
   re-verificado contra `inspection.sha256` antes de desmontar — bate).
   Desmontado com capstone 5.0.7 (independente): a varredura linear
   decodifica 222 instruções, das quais 220 são o conjunto alcançável
   do censo; as 2 extras (`0x21f7834`, `0x21f787c`) NÃO são alcançáveis
   — cada uma é pulada por um salto incondicional (`0x21f7830` B
   `0x21f7838`; `0x21f7878` B `0x21f7880`) e nenhuma aresta do censo as
   tem como alvo — por isso são excluídas das contagens e nunca citadas
   como fluxo (ver divergência D2). Cada `BL` do desassembly bate com
   o alvo do censo. Contagem estrita: 21 taken e 1 RET (`0x21f7824`),
   RET nomeado separadamente, nunca contado como taken; 214 fallthrough.
3. **Desassembly (estrutura)** — Janela `0x21f7534`–`0x21f78ac`.
   Prólogo com frame (`sub sp, sp, #0x90`, salva x19–x30); guarda de
   init estático seguida de uma sequência de 13 `BL` para o stub de
   runtime `0x1b886e8` antes do despacho de estado, que lê o campo
   `[x19, #0x10]` (`<>1__state`) em `0x21f7610` (outros loads/stores
   de estado em `0x21f7628` e `0x21f7678`). O corpo coleta objetos de
   jogo em seus dicionários e aciona a máquina irmã de QA por
   `PWC.QA.Autoplay.QAAutoPlayLevel.
   DragVisibleLevelItemsToRandomDragActionConsumers` em `0x21f77ec`
   (alvo `0x21ef884`), depois segue um caminho de retorno verdadeiro
   (store em `[x19, #0x18]` em `0x21f77f0`, `BL` para o stub `0x1b88694`,
   valor 1 guardado em `[x19, #-8]`) até o único RET em `0x21f7824`.
   Uma segunda região após o RET (`0x21f7828`–`0x21f78a8`) traz
   caminhos de exceção/limpeza: dois `BL` para o stub `0x1b88980`, os
   stubs PLT `0x3f939e0`/`0x3f939f0`, chamadas para `0x29f822c`,
   `0x1c4d150` e `0x1b88978`, e um `BL` final para `0x1914dc0` em
   `0x21f78a8`, cujo fallthrough sai da janela (fim exclusivo
   `0x21f78ac`). Nenhuma semântica de estado/yield, término, erro,
   cancelamento, Dispose, Current ou Reset é afirmada: a janela é um
   limite de inspeção (`complete_body_proven: false`) e nenhuma tabela
   de transições foi construída.
4. **Chamadas (42 no total)** — nomeadas com metadados: só 1 método,
   1 site: `PWC.QA.Autoplay.QAAutoPlayLevel.
   DragVisibleLevelItemsToRandomDragActionConsumers` (Assembly-CSharp,
   alvo `0x21ef884`, site `0x21f77ec`) — a função de início da máquina
   irmã 020013b0. Sem metadados: 41 sites `BL` (17 alvos distintos,
   ver 5). Nenhum `BLR`.
5. **Alvos BL sem metadados — resolvidos só por endereço** — Os stubs
   de runtime conhecidos se repetem: `0x1b886e8` (13 sites, guarda de
   init estático), `0x1b88694` (4 sites, stub `B 0x1b7edbc`), `0x1b88970`
   (3 sites, `B 0x1bd86d0`), `0x1b88978` (2 sites, `BL 0x1b48f08`),
   `0x1b88980` (2 sites, `BL 0x1b48f78`) — todos dentro do
   `libil2cpp.so`, com primeiros saltos na região de runtime
   (`0x1b4xxxx`–`0x1bdxxxx`). Os demais alvos não são classificáveis
   nesta rodada: `0x28f8fa8`, `0x28f9a44`, `0x28f9d50`, `0x28fa194`,
   `0x29f810c`, `0x29f822c`, `0x2b5a4ac`, `0x2bfe9c0` (faixas
   `0x28fxxxx`–`0x2bfxxxx`; primeiras instruções chamam auxiliares de
   runtime ou endereços próximos nas mesmas faixas, corpos não
   classificados); `0x3f939e0` e `0x3f939f0` são stubs estilo PLT de 16
   bytes (`adrp x16`; `ldr x17, [x16, #offset]`; `br x17`) cujos slots
   GOT (`0x422fa08`, `0x422fa10`, lidos no .so) contêm ambos
   `0x3f939a0` — o stub resolvedor — ou seja, os alvos finais são
   desconhecidos estaticamente; `0x1c4d150` é uma função real
   (prólogo `paciasp`, `sub sp, #0x480`, `BL 0x1c5116c`) sem nome de
   metadados; `0x1914dc0` (offset de arquivo `0x1910dc0`, 0x54 bytes
   dentro do segmento executável) **não decodifica como código A64** —
   os bytes ali não são instruções válidas (varredura com skipdata
   mostra sequências `.byte`) — e também não é classificável. Nenhum
   desses pode ser provado como não-código-de-jogo sem
   `metadata_methods.jsonl` (ver U2). O `.so` usado é o mesmo dos filhos
   anteriores (`il2cpp_in/libil2cpp.so`, SHA `b63661fa…` verificado).
6. **file_offset (re-derivado dos metadata_targets do próprio filho)**
   — O único alvo com metadados dá delta `0x4000` (o callee QA
   `0x21ef884`/`0x21eb884`); o segmento executável ELF confirma o mesmo
   delta `0x4000`. `methods.move`: MoveNext vaddr `0x21f7534`,
   file_offset `0x21f3534`. File offsets de todas as 42 chamadas estão
   em `result.json`, `flow_census.calls`. Sinalizado explicitamente:
   o delta se apoia em 1 único alvo com metadados neste filho (mais a
   confirmação independente do ELF e a concordância com os 4 filhos
   anteriores do lote).
7. **.cs do dono — MESMO arquivo dos filhos anteriores, já verificado**
   (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   1.819 linhas; copiado localmente, sem novo download). O que ele
   mostra para ESTA máquina:
   - Classe `private sealed class
     <DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22 :
     IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1104–1144).
   - Campos com offsets RECUPERADOS: `<>1__state` (`int`, 0x10, linha
     1106), `<>2__current` (`object`, 0x18, linha 1107), `<>4__this`
     (`QAAutoPlayLevel`, 0x20, linha 1108), `maxLevelItems` (`int`,
     0x28, linha 1109), `count` (`int`, 0x2C, linha 1110),
     `<usedConsumersForItems>5__2`
     (`Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>`, 0x30, linha
     1111), `<i>5__3` (`int`, 0x38, linha 1112), `<before>5__4`
     (`Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>`, 0x40, linha
     1113).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1130),
     ambos os `get_Current` (1133, 1136), `Reset` (1139), `Dispose`
     (1142).
   - `DragVisibleLevelItemsToRandomDragActionConsumers_Multiple()`
     (linhas 1741–1742) com `[IteratorStateMachine(typeof(
     <DragVisibleLevelItemsToRandomDragActionConsumers_Multiple>d__22))]`,
     assinatura `private IEnumerator
     DragVisibleLevelItemsToRandomDragActionConsumers_Multiple(int count
     = 5, int maxLevelItems = 5) { }`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) e o único uso do nome da máquina
     no arquivo é a própria declaração (linha 1742) — nada mostra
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
| Censo: status, método, janela, chamadas, arestas | `out/recon/t026-flow-census/020013b1.json` | `29a72a47…` |
| Bytes da janela + desassembly | `out/recon/t026-flow-census/020013b1.bin` | `c0eda23e…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e0654096…` |
| Stubs dos BL sem metadados; delta ELF 0x4000; slots GOT | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | ver `result.json` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | ver `result.json` |
| Base rev 2210, HEAD 5b583264, PR #204 aberta | `batch-20-24/BASE_NOTE.md` | — |

## A checagem central (dependência requerida oculta)

(a) Os callees alcançam código de jogo? O único callee nomeado é de
QA (a função de início da irmã 020013b0) — nenhum callee de jogo
nomeado aparece. Mas 41 dos 42 sites de chamada não têm classificação,
incluindo stubs indiretos PLT, uma função real sem nome e um alvo que
não decodifica como código; nenhum deles pode ser provado como
não-código-de-jogo. A checagem NÃO fecha. (b) A máquina é acionada por
código de jogo ou só pelo harness de QA? Não provado a partir do
arquivo do dono (sem `StartCoroutine`, sem chamador); isso por si só
não é o que bloqueia a prova. (c) Tipos/campos compartilhados com
sistemas de jogo? **Sim** — dois
`Dictionary<MonoBehaviour, HashSet<ILevelConsumer>>`: o estado da
máquina é construído a partir de tipos de jogo. A checagem NÃO fecha.
(d) O motivo de exclusão bate com bytes + `.cs`? Parcialmente: a posse
é de QA e o único callee nomeado é uma irmã de QA, mas isso não prova
que nenhuma dependência exigida está escondida diante de 41 sites sem
classificação e de campos com tipos de jogo. Prova registrada como
`NOT PROVEN`; veredito `partial`.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — dependências T022/T023/T024/T025 (T024 sem reconciliação,
  T025 parcial; não examinados nesta rodada).
- **U2** — identidades dos 17 alvos `BL` sem metadados; para onde os
  stubs PLT resolvem; o que há em `0x1914dc0`, cujos bytes não
  decodificam como código A64. Resolve com: `metadata_methods.jsonl`
  (404) + observação em runtime.
- **U3** — todo o comportamento de lifecycle além da janela medida;
  inclui a divergência D2 (2 endereços decodificados linearmente mas
  fora do grafo de fluxo). Janela é limite de inspeção
  (`complete_body_proven: false`).
- **U4** — entrada/factory/ctor: função de início com o atributo, mas
  corpo vazio e sem `StartCoroutine` nem chamador no arquivo.
- **U5** — callees transitivos da função de início da irmã 020013b0:
  esta máquina aciona a máquina 020013b0, cujo próprio veredito neste
  lote é partial — a questão de dependência se propaga.
- **U6** — semântica de valores dos campos em runtime (o que vai para
  os dois dicionários, como o snapshot `<before>` é usado, de que
  depende a contagem de repetições).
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
- **D2 — varredura linear decodifica 222, censo registra 220.**
  Os 2 endereços extras (`0x21f7834`, `0x21f787c`) decodificam como
  instruções válidas, mas NÃO são alcançáveis no grafo de fluxo do
  censo: cada um é pulado por um salto incondicional (`0x21f7830` B
  `0x21f7838`; `0x21f7878` B `0x21f7880`) e nenhuma aresta do censo os
  tem como alvo. Diferença de medição, não erro do censo: o conjunto
  alcançável do censo é a autoridade para o grafo de fluxo, e os 2
  endereços inalcançáveis são excluídos de todas as contagens aqui e
  nunca citados como fluxo. Efeito: as contagens deste registro usam o
  conjunto alcançável do censo (220 instruções, 21 taken, 1 RET). A
  checagem de igualdade estrita do script foi corrigida para subconjunto
  + registro explícito dos extras lineares; nova rodada limpa para os
  4 filhos processados até aqui (extras [] em ae/af/b0, os 2 acima em
  b1).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente**.
- O aceite do pai como certificação de lifecycle **não** está atendido
  por este registro: ele revê a exclusão, não certifica lifecycle.
- O que falta para fechar a prova: `metadata_methods.jsonl` para
  classificar os 17 alvos sem metadados, resolução dos stubs PLT
  (observação em runtime), esclarecimento do alvo `0x1914dc0`,
  contratos dos tipos `ILevelConsumer`/coleções sob seus próprios
  T-tasks, e a reconciliação de T024/T025.
