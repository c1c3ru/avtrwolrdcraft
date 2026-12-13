# Notas — T026/STATE_MACHINE/020013b2 (filho 5/5 do lote 21)

Máquina: `<DragVisibleLevelItemsToRandomDropConsumers>d__18`, typedef
5040, token `0x020013b2`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base:
fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) aberta, não mergeada — base inalterada.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO PARCIAL, não um
contrato de lifecycle.** Recomendação: `partial` — segue pending,
documentado. É o filho mais próximo de fechar neste lote (único callee
nomeado de QA, campos sem tipos de jogo, nenhum `BLR`), mas um site de
chamada atinge uma função real sem classificação (`0x2eae6ec`), e a
regra estrita não deixa a prova fechar sobre um alvo não classificado.
Nenhum estado, transição, efeito ou semântica de yield foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013b2.json` (SHA
   `9ca3c943fd118ba8bd06a4ff4efd4d6ae6771519e1d834705968e6f2a00c5d5b`,
   re-verificado contra a spec antes do uso — bate). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28675, token `0x06007004`, rid 28676,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f7920`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f7920`, fim exclusivo `0x21f7a64`, 324 bytes, `capped:
   false`, `complete_body_proven: false`, `next_metadata_start:
   0x21f7a64`. 81 instruções alcançáveis.
2. **Bin do censo** — `out/recon/t026-flow-census/020013b2.bin` (324
   bytes, SHA
   `a4d52b6e444bf483ce7f058031d716d282d8eb266d1fa6090cc7efda92239636`,
   re-verificado contra `inspection.sha256` antes de desmontar — bate).
   Desmontado com capstone 5.0.7 (independente): as 81 instruções
   reproduzem exatamente os 81 endereços alcançáveis do censo, e cada
   `BL` do desassembly bate com o alvo do censo. Contagem estrita:
   8 taken (sites `0x21f793c`, `0x21f7978`, `0x21f797c`, `0x21f79a0`,
   `0x21f79b4`, `0x21f79bc`, `0x21f7a10`, `0x21f7a40`) e 1 RET
   (`0x21f7a5c`), RET nomeado separadamente, nunca contado como taken;
   79 fallthrough.
3. **Desassembly (completo, 81 instruções)** — Prólogo salva
   x30/x24–x19; guarda de init estático (ldrb/tbnz em `0x21f7934`/
   `0x21f793c`) chama o stub de runtime `0x1b886e8` três vezes (sites
   `0x21f7948`, `0x21f7954`, `0x21f7960`, um por slot de init de tipo
   carregado da região de metadados). Despacho de estado lê o campo
   `[x19, #0x10]` (`<>1__state`) em `0x21f796c`: estado 1 vai para
   `0x21f7a44` (estado = -1, retorna falso); qualquer outro estado
   diferente de zero vai para `0x21f7a4c` (retorna falso); estado 0
   continua, põe estado = -1, carrega `<>4__this` (`[x19, #0x20]`) e
   `maxLevelItems` (`[x19, #0x28]`), faz checagens de nulo/tipo
   guardadas pelo stub `0x1b8885c` (sites `0x21f79a4`, `0x21f79c0`),
   chama a entrada de jump table `0x1b88970` em `0x21f79dc` e a função
   não classificada `0x2eae6ec` em `0x21f79f8`, depois em `0x21f7a10`
   testa a referência `<>4__this`: se nula, chama o stub `0x1b88980`
   em `0x21f7a60` (fallthrough para além do fim da janela, `0x21f7a64`);
   senão chama `PWC.QA.Autoplay.QAAutoPlayLevel.
   DragVisibleLevelItemsToRandomConsumers` em `0x21f7a24` (alvo
   `0x21ef91c`), guarda o IEnumerator retornado em `[x19, #0x18]`
   (`<>2__current`), chama o stub `0x1b88694`, retorna valor 1 com
   estado = -1 e chega ao único RET em `0x21f7a5c`. A lista completa
   das 81 instruções está em `result.json`,
   `disassembly.instructions`. Nenhuma semântica de estado/yield,
   término, erro, cancelamento, Dispose, Current ou Reset é afirmada:
   a janela é um limite de inspeção (`complete_body_proven: false`) e
   nenhuma tabela de transições foi construída.
4. **Chamadas (11 no total)** — nomeadas com metadados: só 1 método,
   1 site: `PWC.QA.Autoplay.QAAutoPlayLevel.
   DragVisibleLevelItemsToRandomConsumers` (Assembly-CSharp, alvo
   `0x21ef91c`, site `0x21f7a24`) — a função de início da máquina irmã
   020013af. Sem metadados: 10 sites `BL` (6 alvos distintos, ver 5).
   Nenhum `BLR`.
5. **Alvos BL sem metadados — resolvidos só por endereço** — 5 alvos
   são stubs de runtime conhecidos dentro do `libil2cpp.so`, com
   primeiros saltos na região de runtime (`0x1b4xxxx`–`0x1bdxxxx`):
   `0x1b886e8` (3 sites, guarda de init estático, `BL 0x1bc8270`),
   `0x1b8885c` (2 sites, entrada de jump table `B 0x1bbd2d8`),
   `0x1b88694` (2 sites, stub `B 0x1b7edbc`), `0x1b88970` (1 site,
   `B 0x1bd86d0`), `0x1b88980` (1 site, `BL 0x1b48f78`). O 6º alvo,
   `0x2eae6ec` (site `0x21f79f8`), **não** é um stub: o desassembly do
   `.so` verificado por SHA no offset de arquivo `0x2eaa6ec` mostra uma
   função real — setup de frame (`str x30`; `stp x22/x21`; `stp
   x20/x19`), stores dos argumentos em campos de um objeto novo
   (`[x0, #0x28]`, `[x0, #0x10]`, `[x0, #0x20]`), chamadas para
   `0x1b88694`, `0x1b887e4` e `0x1b887dc`, e saltos dentro de
   `0x2eae6ec`–`0x2eae7dc`. A forma é compatível com um auxiliar de
   instanciação genérica ou setup de closure, mas não há nome de
   metadados para ele nesta rodada e ele não pode ser provado como
   não-código-de-jogo sem `metadata_methods.jsonl` (ver U2). O mesmo
   alvo aparece sem classificação nos vereditos irmãos 020013af e
   020013b0. O `.so` usado é o mesmo dos filhos anteriores
   (`il2cpp_in/libil2cpp.so`, SHA `b63661fa…` verificado).
6. **file_offset (re-derivado dos metadata_targets do próprio filho)**
   — O único alvo com metadados dá delta `0x4000` (o callee QA
   `0x21ef91c`/`0x21eb91c`); o segmento executável ELF confirma o mesmo
   delta `0x4000`. `methods.move`: MoveNext vaddr `0x21f7920`,
   file_offset `0x21f3920`. File offsets de todas as 11 chamadas estão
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
     <DragVisibleLevelItemsToRandomDropConsumers>d__18 :
     IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1191–1227).
   - Campos com offsets RECUPERADOS: `<>1__state` (`int`, 0x10, linha
     1193), `<>2__current` (`object`, 0x18, linha 1194), `<>4__this`
     (`QAAutoPlayLevel`, 0x20, linha 1195), `maxLevelItems` (`int`,
     0x28, linha 1196). **Nenhum tipo de jogo nos campos.**
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1213),
     ambos os `get_Current` (1216, 1219), `Reset` (1222), `Dispose`
     (1225).
   - `DragVisibleLevelItemsToRandomDropConsumers()` (linhas 1744–1745)
     com `[IteratorStateMachine(typeof(
     <DragVisibleLevelItemsToRandomDropConsumers>d__18))]`, assinatura
     `private IEnumerator DragVisibleLevelItemsToRandomDropConsumers(int
     maxLevelItems = 5) { }`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) e o único uso do nome da máquina
     no arquivo é a própria declaração (linha 1745) — nada mostra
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
| Censo: status, método, janela, chamadas, arestas | `out/recon/t026-flow-census/020013b2.json` | `9ca3c943…` |
| Bytes da janela + desassembly | `out/recon/t026-flow-census/020013b2.bin` | `a4d52b6e…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e0654096…` |
| Stubs dos BL sem metadados; função 0x2eae6ec; delta ELF 0x4000 | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | ver `result.json` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | ver `result.json` |
| Base rev 2210, HEAD 5b583264, PR #204 aberta | `batch-20-24/BASE_NOTE.md` | — |

## A checagem central (dependência requerida oculta)

(a) Os callees alcançam código de jogo? O único callee nomeado é de
QA (a função de início da irmã 020013af) — nenhum callee de jogo
nomeado aparece. 9 dos 10 sites sem metadados caem em stubs de runtime
resolvidos por forma. Mas 1 site (`0x21f79f8`) chama `0x2eae6ec`, um
corpo de função real, não um stub — e ele não pode ser provado como
não-código-de-jogo. A checagem NÃO fecha, por esse único alvo.
(b) A máquina é acionada por código de jogo ou só pelo harness de QA?
Não provado a partir do arquivo do dono (sem `StartCoroutine`, sem
chamador); isso por si só não é o que bloqueia a prova. (c) Tipos/
campos compartilhados com sistemas de jogo? **Não** — só `int`,
`object`, `QAAutoPlayLevel`: a checagem fecha, a única dos 5 filhos
neste lote em que ela fecha sozinha. (d) O motivo de exclusão bate com
bytes + `.cs`? Sim em posse, callee nomeado e campos — o filho mais
próximo de fechar neste lote — mas um callee real sem classificação
basta para deixar a prova aberta pela regra estrita. Prova registrada
como `NOT PROVEN`; veredito `partial`.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — dependências T022/T023/T024/T025 (T024 sem reconciliação,
  T025 parcial; não examinados nesta rodada).
- **U2** — identidade de `0x2eae6ec` — o único item aberto da checagem
  (a). Resolve com: `metadata_methods.jsonl` (404).
- **U3** — todo o comportamento de lifecycle além da janela medida.
  Janela é limite de inspeção (`complete_body_proven: false`).
- **U4** — entrada/factory/ctor: função de início com o atributo, mas
  corpo vazio e sem `StartCoroutine` nem chamador no arquivo.
- **U5** — callees transitivos da função de início da irmã 020013af:
  esta máquina aciona a máquina 020013af, cujo próprio veredito neste
  lote é partial — a questão de dependência se propaga.
- **U6** — semântica de valores dos campos em runtime (qual instância
  de `QAAutoPlayLevel` aciona a máquina, que valor de `maxLevelItems`
  ocorre, o sentido temporal do caminho de retorno verdadeiro).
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
  classificar `0x2eae6ec` (um único alvo), a resolução do veredito
  020013af (partial neste lote) e a reconciliação de T024/T025. Se
  `0x2eae6ec` for confirmado como auxiliar de runtime/genérico sem
  alcance de código de jogo, este é o filho com o caminho mais curto
  para `accept_exclusion_record` numa re-checagem.
