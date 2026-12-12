# Notas — T026/STATE_MACHINE/0200156a (filho 11/20 do sub-lote 8)

Máquina: `<TrackItems>d__28`, typedef 5480, token `0x0200156a`,
dono `PWC.Level.LevelDragActionArea`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (46.550 bytes, SHA
     `0dccdd78776059cd806fe7067427993120a21921ccad0ca553d238aa2b605990`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (904 bytes, SHA
     `f22b33db3aafa56a666d70ee69165eb8e8262bf0c403075a663cd3740cd953fb`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (3.728 bytes, SHA
     `0aed81c7d7d29e0e9f1f0684684ef22567ef12e890ed130afcadd3818cd9d40c`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `b31e41540f7c797553703dd24468df4ef6d02e5014dcfd0331c86d99e5757c89`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `692160fe54d58a305ec04b65424aea7552c4a171cb868f903fa58ea2832f4ab9`): **214/214 endereços alcançáveis, 38/38 calls,
   31/31 taken edges idênticos**. Janela `0x2288514..0x228889c`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`. O desassembly linear tem 226
   instruções: 12 a mais que o censo — onze stubs `b 0x2288828` em
   `0x22887fc..0x2288824` e a entrada `0x228886c` (`mov x20,x0`), entradas
   de finally/exceção sem aresta de fluxo normal (U13).
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Dois estados válidos (0, 1) com **o mesmo corpo**: despacho `b.hi`
     → `false` para estado > 1; estados 0 e 1 caem no mesmo código;
     `state=-1` na entrada do corpo; o yield grava `state=1`.
   - Corpo: lê a lista estática de itens arrastados (tipo em GOT
     `0x41b5000+0x5c0`, `[type,#0xb8]`, `[x8,#0x20]`, `Length` em `+0x18`);
     lista vazia → `StopTrackItems` + `ExitCurrentTargets(4 =
     CurrentlyDraggingItemsListIsEmpty)` + `return false`.
   - Foreach (sem yield dentro): por item — `_filter` (Predicate) → false
     pula; `CanItemInteractWithConsumer` (item, dono, IsStrict,
     IsPointOnly, x4=0) → false vai para o ramo de saída; dispatch virtual
     (slot `+0x218`) → false vai para o ramo de saída; helper `0x2b5b5a0`
     (provável `HashSet.Add`) → true dispara `OnItemEnterAction`.
   - Ramo de saída: helper `0x2b5ac7c` (provável `HashSet.Remove`) → true
     dispara `OnItemExitAction` com `w2=1` (`WhileDrag`).
   - Fim do loop: Dispose do enumerador (`0x29c0b1c`); yield null,
     `state=1`, `return true` (por frame).
   - Região de finally/exceção (`0x22887f8..0x2288898`): 12 stubs
     `b 0x2288828` + código compartilhado (Dispose, helpers `0x3f939e0`,
     `0x3f939f0`, `0x1b88978`, `0x1c4d150`, `0x1914dc0`) — arestas não
     recuperadas, nenhuma transição reivindicada (U5/U13).
   - Nulls → helper `0x1b88980` (SEIS sites: `0x22887e0`, `0x22887e4`,
     `0x22887e8`, `0x22887ec`, `0x22887f0`, `0x22887f4`).
4. **Cpp2IL** — `LevelDragActionArea.cs` (3.728 bytes, SHA `0aed81c7…`):
   classe `d__28` nas linhas 6–41 (3 campos: `<>1__state` `+0x10`,
   `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current` com
   `Length: 8` (linhas 15 e 21, só hint); factory `TrackItems()` com
   `[IteratorStateMachine]` (linhas 142–143). Campos do dono nomeados:
   `_currentItems` (HashSet) `+0x58`, `_filter` `+0x68`,
   `OnItemEnterAction` `+0x70`, `OnItemExitAction` `+0x78`,
   `<IsPointOnlyInteractionTest>` `+0x80`,
   `<IsStrictInteractionTest>` `+0x81`; enum `ExitReasonType` (linhas
   43–50).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 214 instr. alcançáveis, 904 B, 38 calls | `census.json` + `.bin` | `0dccdd78…` / `f22b33db…` |
| Desassembly MoveNext (esta rodada, 226 instr.) | `move-next.asm.txt` | `b31e41540f7c797553703dd24468df4ef6d02e5014dcfd0331c86d99e5757c89` (capstone 5.0.7) |
| Cross-check 214/214, 38/38, 31/31 (+12 instr. finally) | `crosscheck.json` | `692160fe54d58a305ec04b65424aea7552c4a171cb868f903fa58ea2832f4ab9` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `0aed81c7…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente no seu
conjunto alcançável. A novidade é o bloco de finally/exceção (12
instruções fora do conjunto do censo): não é divergência de conteúdo, é
limite do extrator de fluxo diante de landing pads de exceção — registrado
aqui como achado (U13), não como erro do censo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U14)

- **U1** — helper `0x1b88980` (seis sites de null-check).
- **U2** — tipo/campo da coleção estática de itens arrastados (GOT
  `0x41b5000+0x5c0`): só offsets medidos.
- **U3** — semântica do scheduler Unity (yield null por frame, parada,
  destruição do host).
- **U4** — alvos/efeitos dos 4 `BLR` (`_filter`, slot `+0x218`,
  `OnItemEnterAction`, `OnItemExitAction`).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`,
  `0x1b8885c`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — n/a: sem literal temporal (yields null por frame).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helpers genéricos/enumerador/HashSet (`0x2cf12b4`,
  `0x29c0b20`, `0x29c0b1c`, `0x2b5b5a0`, `0x2b5ac7c`) — leituras
  `GetEnumerator/MoveNext/Dispose` e `Add/Remove` plausíveis, não provadas.
- **U13** — região de finally/exceção (12 stubs + entrada `0x228886c` +
  código compartilhado; helpers `0x3f939e0`, `0x3f939f0`, `0x1c4d150`,
  `0x1914dc0`, `0x1b88978`).
- **U14** — quinto argumento (x4=0) de `CanItemInteractWithConsumer`
  (`parameter_count` 4).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  enumeração por frame, eventos de entrada/saída, parada e destruição do
  host vivem fora deste recorte.
- Pontos para o revisor: (1) os estados 0 e 1 executam o mesmo corpo —
  verificar se é intencional (o yield grava sempre `state=1`); (2) as
  leituras `HashSet.Add/Remove` dos helpers `0x2b5b5a0`/`0x2b5ac7c` precisam
  de confirmação por metadados; (3) a região de finally (U13) precisa da
  tabela de exceções para ser certificada.
