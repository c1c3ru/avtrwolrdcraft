# Notas — T026/STATE_MACHINE/020017f2 (filho 7/9 do sub-lote 9)

Máquina: `<CreateItemsWithIntervalsCoroutine>d__56`, typedef 6128, token
`0x020017f2`, dono `PWC.Level.Maker.LevelMakerItemsMenu`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA
     `e3de3cf262983f88f8d9ef212d991a8ecc3080e6fdda1dcbb784ddc4193b70d1`
     (confere com a spec; 43.881 bytes; 199 instruções alcançáveis).
   - `movenext.bin` — SHA
     `125c233678011470ff0a3015d95c8eca3ceafe09faf70dd8b91d8643094f8669`
     (confere com o `inspection.sha256` do census; 796 bytes).
   - `owner.cs` (`PWC/Level/Maker/LevelMakerItemsMenu.cs`) — SHA
     `4a95dd003a881a6f23617fc7476b4f9ea607fbeb9afb93e73c566db062fe2b82`
     (10.176 bytes).
2. **Desassembly independente de MoveNext** — o `.bin` (796 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `47cd85eb412835a4c1faedb516cc1d0504d32f53a7aa133d365e0b0bc991b9dd`,
   5.639 bytes). Cruzamento com o censo: **199/199 endereços alcançáveis,
   27/27 calls, 24/24 taken edges idênticos** ao `census.json` — e o
   desassembly linear dá exatamente 199 instruções, **sem nenhuma palavra
   extra** (sem jump table, sem bloco finally, sem words mortas). Janela
   `0x2372ad8..0x2372df4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   MoveNext: mdi 35342, token `0x06008a0f`, vaddr `0x2372ad8`.
   Contagens de calls recontadas da lista do censo: init `0x1b886e8` ×8
   (7 no prólogo + 1 dentro do loop), write barrier `0x1b88694` ×3,
   `RefreshPositions` ×2, demais ×1; total 27.
3. **Tabela de transições T0–T13** construída sobre esse desassembly.
   Esta máquina tem **só 2 estados (0 e 1)** — o despacho é `cmp #1` /
   `b.eq` estado 1 / `cbnz -> return false`; não há caminho de estado 2.
   - Prólogo + guarda lazy-init: flag em `0x44fe430`; se unset, 7 BLs
     `0x1b886e8` (GOT slots `0x41db000+0x630/+0x8c0/+0x8c8/+0x560/+0x828/
     +0x8d0` e `0x41ac000+0xbb8`).
   - Estado 0 (setup, T3): `state=-1`; `<>4__this` nulo → helper
     `0x1b88980`; grid = call não resolvida `0x24f0700` (`[this,#0x58]`,
     type) armazenado em `<grid>5__2`; `sizeFactor` =
     `GetSizeFactorForMultisizeItemGrid()` (`0x23718d8`); **List.Clear
     inline** da lista em `[this,#0xf0]` (`_size=0`, `_version++`,
     `Array.Clear` só quando o tamanho antigo ≥ 1); `ScrollRect`
     (`[this,#0x38]`) `set_verticalNormalizedPosition(1.0f)`; `i = 0`;
     cai no loop head **no mesmo MoveNext** — o primeiro item já é
     criado antes do primeiro yield.
   - Estado 1 (T4): `state=-1`, `i = i+1`, cai no loop head.
   - Loop head (T5): `prefabDatas` nulo → helper; `i >= count` (`b.ge`)
     → fim do loop (T8); senão corpo do item (T6/T7).
   - Corpo do item, parte 1 (T6): item = call não resolvida `0x2cf044c`
     (`prefabDatas`, `i`, type); botão = call não resolvida `0x25bb3a4`
     (`[this,#0x70]`, `[this,#0x58]`, type); `get_transform()`; segunda
     guarda lazy-init **dentro do loop** (flag `0x44f9ad0`, GOT
     `0x41ac000+0xde0`, 1 BL `0x1b886e8`); `set_localPosition(static.x,
     static.y, 0.0f)` — os valores estáticos **não** foram lidos (U4);
     guarda `0x1b8885c` (1 site, `[x,#0xe0]==0`, cadeia
     `0x41ac000+0xbb8`).
   - Corpo do item, parte 2 (T7): guid =
     `GetPrefabGuidFromName([prefabData,#0x18], true)`; **clamp de
     tamanho**: `s3 = s0²+s1²` dos floats em `[prefabData,#0x20]/[+0x24]`,
     comparado com um float `.rodata` em `0xb2fc78` **não lido** (U4);
     `fcsel pl` mantém os componentes originais quando `s3 >= threshold`
     (ou NaN/unordered), senão **ambos viram 300.0f exato**
     (`0x43960000`); depois `× sizeFactor`; `Init(button, this, guid,
     size)`; `PlayScaleTween()`; `RefreshPositions()` no grid;
     **List.Add inline** do botão na lista `[this,#0xf0]` (`_version++`,
     `_size++`, store + write barrier) ou caminho de grow via call não
     resolvida `0x2cf071c` quando `size >= capacity`.
   - Epílogo de yield (T9): `Current=null`, `state=1`, `return true` —
     **um item por frame**.
   - Fim do loop (T8): `RefreshPositions()` final no grid, `return
     false`. Com lista vazia, o estado 0 vai direto para cá: a coroutine
     completa sem nunca dar yield.
   - Helper de nulo (T11): um único site `0x2372df0` (BL `0x1b88980`,
     última instrução da janela), entrado de **13 sites `cbz` distintos**
     (recontados da lista de taken edges do censo).
   - Sem delegates no MoveNext (nenhum `BLR`).
4. **Cpp2IL** — `LevelMakerItemsMenu.cs` (10.176 bytes, SHA
   `4a95dd00…`): classe `d__56` nas linhas 139–178, **7 campos** (linhas
   141–147: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20,
   `prefabDatas` 0x28 — parâmetro hoisted, público —, `<grid>5__2` 0x30,
   `<sizeFactor>5__3` 0x38, `<i>5__4` 0x3C); factory
   `CreateItemsWithIntervalsCoroutine(List<PrefabData>)` com
   `[IteratorStateMachine(typeof(<CreateItemsWithIntervalsCoroutine>d__56))]`
   nas linhas 272–273; `CreateItemsWithIntervals()` (aparente starter)
   na linha 270, corpo não medido.
5. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`):
   identidades do wrapper StartCoroutine/StopCoroutine citadas só como
   externos.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 199 instr., 796 B, arestas, 27 calls | `census.json` + `movenext.bin` | `e3de3cf2…` / `125c2336…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `47cd85eb…` (capstone 5.0.7) |
| 7 campos, offsets, factory + `[IteratorStateMachine]` | `owner.cs` | `4a95dd00…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (199 instr., 796 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `3eb4c173…` (medido nesta rodada; o notes do piloto cita o SHA pré-fix-up `f90b96c3…`) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado do piloto (nem dos filhos 5–6)

Este filho **não tem contrato prévio de produtor**. Nada foi carregado
verbatim de outro filho: factory/ctor/Dispose/get_Current/Reset constam só
como declarações Cpp2IL, com `vaddr`/`token`/`method_definition_index` nulos
e corpos **não medidos** (U8). Em particular: Dispose **não** é afirmado
como um único `RET` e Reset **não** é afirmado como throw de
`NotSupportedException` nesta máquina. Os endereços de helper
`0x1b886e8`/`0x1b88694`/`0x1b8885c`/`0x1b88980` recorrem nesta janela e são
referenciados, não assumidos. O clamp de tamanho (`fcsel pl`, threshold
`.rodata` `0xb2fc78`, piso 300.0f) e as sequências inline de `List.Clear` /
`List.Add` foram lidos **instrução por instrução** nesta janela — nada foi
herdado da leitura do `clamp`/NaN de outro filho (lição do piloto: o D1/D2
do NaN no clamp estava errado no `t026_condition.json` e só foi pego pelo
desassembly instrução por instrução). As identidades dos campos do dono em
`+0x58/+0x70/+0xf0/+0x38`, dos alvos não resolvidos e dos valores estáticos
**não** foram nomeadas: só os sites, offsets e a sequência de calls foram
medidos (U4).

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (199/199, 27/27,
24/24), sem palavras extras; os campos/offsets Cpp2IL batem com a
identidade do censo; o registro da fila rev 1919 bate com a spec.
`divergences: []` no contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (falha de nulo). Mesmo endereço do U1 do
  piloto; aqui é um **único site** (`0x2372df0`, última instrução da
  janela), entrado de 13 sites `cbz` distintos (recontados).
- **U2** — helper `0x1b8885c` (guarda `[x,#0xe0]==0`), 1 site dentro do
  corpo do item.
- **U3** — semântica do scheduler Unity (yields nulos, um item por frame,
  pausa/timescale, parada, destruição do host).
- **U4** — corpos/efeitos de `GetSizeFactorForMultisizeItemGrid`,
  `GetPrefabGuidFromName`, `Init`, `PlayScaleTween`, `RefreshPositions`;
  alvos não resolvidos (`0x24f0700`, `0x2cf044c`, `0x25bb3a4`,
  `0x2cf071c`); campos do dono em `+0x58/+0x70/+0xf0/+0x38`; threshold
  `.rodata` `0xb2fc78`; valores estáticos de `localPosition`; significado
  dos dois floats de `prefabData`.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`); o que acontece se o helper de nulo
  retornar (continuaria em `0x2372df4`, fora da janela).
- **U6** — internos dos helpers (`0x1b886e8` ×8, `0x1b88694` ×3, e os 4
  alvos não resolvidos).
- **U7** — wiring de `CreateItemsWithIntervals`, StopCoroutine, destruição
  do host, cancelamento; se Dispose cancela algo aqui é **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — se algo muta `prefabDatas` entre resumes (o bound do loop é
  relido a cada resume) ou a lista `[this,#0xf0]` fora dos sites medidos
  de Clear/Add; quem mais escreve os campos do dono.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- O revisor deve re-checar em particular a leitura do **clamp de tamanho**
  (`fcsel pl`, threshold `.rodata` `0xb2fc78` não lido, piso 300.0f) e as
  sequências inline de **`List.Clear` / `List.Add`** — ver `review_gate`
  no contrato.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Com lista vazia, a coroutine completa **sem nenhum yield** (o setup do
  estado 0 roda e o fim do loop retorna `false` no segundo MoveNext) —
  consequência direta do grafo medido, não observada em execução. Se parada
  no meio do loop, os itens restantes nunca são criados e o
  `RefreshPositions` final nunca roda.
