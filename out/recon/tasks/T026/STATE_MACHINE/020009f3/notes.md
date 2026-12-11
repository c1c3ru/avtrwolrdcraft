# Notas — T026/STATE_MACHINE/020009f3 (sub-lote 4, filho 4/20)

Máquina: `<AnimateGivingGifts>d__47`, typedef 2545, token `0x020009f3`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `a290c3bb42e7b3f81f7663663229e128cedf88d19eeea7cab9bc6edbd6af85ce` ==
     spec) — 211 instruções alcançáveis, janela MoveNext
     `0x1ed826c..0x1ed85b8` (844 bytes), `bounded_flow_only`.
   - `movenext.bin` (844 bytes, SHA
     `e9d4a0357f85b6716766a08d4a801c2f2084251455afd980487f0a7c92255cd7` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d`).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `436a9323c8143f59df9a163c366fe7d8153d34276054cf9c8f37b27d870e50cb`).
   Cruzamento com o censo: **211/211 endereços alcançáveis, 35/35 calls,
   22/22 taken edges** com alvo (+1 aresta RET com alvo nulo, o `ret` do
   epílogo em `0x1ed85ac`). Sem divergência de censo neste filho (diferente
   de 020009e8: aqui não há jump table e o censo cobre a janela inteira;
   844 bytes = 211 instruções). `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Estrutura medida do MoveNext** (transições T0–T8 no `result.json`):
   - Despacho em `0x1ed82fc`: estado 2 → `0x1ed8360`, estado 1 →
     `0x1ed841c`, estado 0 → fallthrough `0x1ed8318`, outros →
     `return false`.
   - Estado 0: `state=-1`; chamada `0x24f1424` (receiver `_giftSpawnPoint
     +0x78`, `w1=1`) → array em `<>7__wrap1 (+0x30)`; `<>7__wrap2 = 0`;
     entra no loop compartilhado.
   - Loop compartilhado (`0x1ed8388`, estados 0/2): índice `<>7__wrap2`
     contra o comprimento do array (`b.ge` → conclusão); por item, aloca
     **nova** `<>c__DisplayClass47_0` em `<>8__1 (+0x28)`, põe o
     `LevelItem` em `levelItem (+0x10)` da display class (bounds-checked)
     e rende **`Current=null`, estado 1, `return true`**.
   - Estado 2 (`0x1ed8360`): `<>8__1 = null`, `state=-1`,
     `<>7__wrap2 += 1`, re-entra no loop.
   - Estado 1 (`0x1ed841c`): `state=-1`; display class
     `waitingForGiftAnimation (+0x1c) = 1`, `loopCount (+0x18) = 0`;
     chamadas `0x2082868` (x1 = endereço de `_giftTweenId +0xC0`),
     `0x1c78b40` (`s0=1.5, s1=1.0`), `0x1d93e74`/`0x1d93dbc` (`w1=1`),
     Action via `0x32cd13c` + `0x1d93e90`, `_giftTweenId =` resultado de
     `0x1d8b480`; segunda Action via `0x2b2b114`; objeto de yield =
     resultado de `0x3cd1388` → `Current`, **`state=2`, `return true`**.
     **Não há `WaitForSeconds` criado nesta janela** — o objeto rendido
     no estado 1 vem da chamada gerenciada (U4/U10).
   - Conclusão (T5, `0x1ed8590`): índice >= comprimento →
     `<>7__wrap1 = null` (com write barrier), `return false`.
   - Sumidouros: `0x1ed85b0` (`bl 0x1b88980`, **11 guardas-nulas**) e
     `0x1ed85b4` (`bl 0x1b88988`, **1 guarda-de-limite**) — contados do
     desassembly e conferidos com as taken edges do censo (mesmos 12).
4. **Cpp2IL** — `owner.cs`: classe `d__47` linhas 33–57 (6 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `<>8__1 +0x28`, `<>7__wrap1 +0x30`, `<>7__wrap2 +0x38`); display class
   `<>c__DisplayClass47_0` linhas 17–22 (`levelItem +0x10`, `loopCount
   +0x18`, `waitingForGiftAnimation +0x1C`); factory `AnimateGivingGifts()`
   linhas 372–373, **privada**, com `[IteratorStateMachine]`;
   `_giftSpawnPoint +0x78` (linha 337), `_simonHead +0x80` (linha 339),
   `_giftTweenId +0xC0` (linha 351). Corpos de método são stubs vazios.
   (O mesmo `.cs` contém as outras 6 máquinas Simon — `GameOver`,
   `LightButton`, `PlayIdleState`, `StartGamePlay`, `StartRound`,
   `Unpress` — que são outros filhos do lote; só a `d__47` foi usada aqui.)
5. **Chamadas** — 35 sites BL, 0 BLR: helpers `0x1b886e8` ×9, `0x1b88694`
   ×7, `0x1b88970` ×4, `0x1b8885c` ×2, `0x1b88980` ×1, `0x1b88988` ×1,
   `Object..ctor 0x339a46c` ×1; gerenciadas 10 alvos distintos ×1 cada
   (`0x24f1424`, `0x2082868`, `0x1c78b40`, `0x1d93e74`, `0x1d93dbc`,
   `0x32cd13c`, `0x1d93e90`, `0x1d8b480`, `0x2b2b114`, `0x3cd1388`) — todos
   **sem identidade resolvida** (metadata 404 — U4).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Alvos das 10 chamadas gerenciadas** (U4) — incluindo o objeto de yield
  de `0x3cd1388` (U10) e se as Actions registradas tocam
  `loopCount`/`waitingForGiftAnimation`; **scheduler** dos yields (U3);
  **helpers** `0x1b88980`/`0x1b88988` (U1/U2); **dependências T022–T025**
  (U9).
- `field_index`/`token` dos 6 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).
- Detalhe: `0x24f1424` também é chamado pelo filho 020009ce com receiver
  diferente — nenhum nome compartilhado foi afirmado a partir disso.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 211 instr., 844 B, arestas, 35 calls | `census.json` + `movenext.bin` | `a290c3bb…` / `e9d4a035…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `436a9323…` (capstone 5.0.7) |
| Classe/campos/factory/display class Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

Nenhuma — não existe contrato anterior para esta máquina, e o censo bateu
integralmente com o desassembly (211/211, 35/35, 22/22).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (11 guardas) / `0x1b88988` (1 guarda).
- **U3** — scheduler Unity do yield nulo e do objeto de yield de T4.
- **U4** — 10 alvos gerenciados sem identidade (metadata 404).
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — semântica de espera do objeto de yield de T4 (não é
  `WaitForSeconds` criado na janela).
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
- O número de yields é exatamente `2 × len(wrap1)` (um nulo + um tween
  por item) — limitado pelo comprimento do array, sem limite temporal
  medido. A duração/condição do yield de T4 depende da resolução de
  `0x3cd1388` (U4/U10).

## Correção aplicada em 2026-12-11 (após o filho 020009f5)

Releitura do `census.json` revelou que os `metadata_targets` do censo
resolvem **9 dos 11 alvos não-helpers (9 sites)** — o contrato original
afirmava, errado, que nenhum alvo se resolvia ("10 alvos sem
identidade"). Corrigido: U4 e `dependency_effects` reescritos com as
identidades resolvidas (token/mdi, ex.: `PWC.PWCUtils.TryCancelTween
0x2082868`, `LeanTween.moveLocalY 0x1c78b40`, `LTDescr.setLoopPingPong
0x1d93e74`, `LTDescr.setOnCompleteOnRepeat 0x1d93dbc`,
`System.Action..ctor 0x32cd13c`, `LTDescr.setOnComplete 0x1d93e90`,
`LTDescr.get_id 0x1d8b480`, `UnityEngine.WaitWhile..ctor 0x3cd1388`,
`System.Object..ctor 0x339a46c`); restam sem resolução apenas `0x24f1424`
e `0x2b2b114`. Notas de transição e `scope` ajustados no mesmo sentido.
`result.json` regenerado a partir do `child.json` corrigido e
revalidado (cruzamento inalterado: 211/211, 35/35, 22/22 +1 RET); os
`metadata_targets` já estavam no `result.json` desde a primeira entrega
(o `build_contract.py` os copia do censo) — só a prosa estava errada.
Nenhuma outra afirmação do contrato muda. As linhas anteriores destas
notas que dizem "sem identidade resolvida" ficam substituídas por esta
seção.
