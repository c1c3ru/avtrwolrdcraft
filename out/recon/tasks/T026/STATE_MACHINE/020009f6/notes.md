# Notas — T026/STATE_MACHINE/020009f6 (sub-lote 4, filho 7/20)

Máquina: `<PlayIdleState>d__36`, typedef 2548, token `0x020009f6`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `6d56790eb5dd1858f46e8b7f4056bb558cf507787f7dfecaa35b7c92904dc2c5` ==
     spec) — janela MoveNext `0x1ed8c30..0x1ed8e50` (544 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (544 bytes, SHA
     `4b4dfce8d75132086229ce82869bf8705a9e2462c7c524feff1ba30362b5d713` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` —
     mesmo arquivo dos filhos 020009f3/020009f4/020009f5, baixado de novo
     para este filho).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `c63e6e18bdaa941a8b2a38f2a976c18bc1f7d5cae20aa5460726f8dc6ab24fd7`):
   **136 instruções** na janela. `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **DIVERGÊNCIA D1 — o censo está incompleto para esta máquina (terceira
   ocorrência do padrão sistemático).** O censo registra só **29 instruções
   alcançáveis e 2 calls** (ambos `BL 0x1b886e8` do prólogo), porque a
   extração de fluxo não segue o despacho indireto por jump table
   (`br x10` em `0x1ed8c8c`). O desassembly independente da mesma `.bin`
   verificada encontra o corpo inteiro do switch: **136 instruções e 17
   call sites (16 BL + 1 BLR)**. Cruzamento: **29/29 endereços do censo e
   2/2 calls presentes no desassembly** (subconjunto consistente) — mas
   quem confiasse em `reachable_instruction_count=29` erraria por 107
   instruções e 15 call sites. O `result.json` usa a lista de calls da
   janela inteira (`calls_from_full_window`) e registra o gap em
   `flow_census_crosscheck`.
4. **Estrutura medida do MoveNext** (transições T0–T8 no `result.json`):
   - Despacho em `0x1ed8c68`: `cmp #3, b.hi 0x1ed8c9c` (estado > 3 →
     `return false`); senão jump table em `0xb55a29`, base `0x1ed8c90`.
     Os 4 blocos de entrada **só** são alcançáveis pelo `br` (verificado
     por censo de alvos de branch do desassembly nesta rodada).
   - **Mapeamento estado→bloco INFERIDO (U10)**, por ordem de endereço +
     coerência do grafo de yields: estado 0 → `0x1ed8c90` (reset do
     contador + corpo de loop, T5); estado 1 → `0x1ed8ca4` (yield
     `WaitForSeconds(2.0)`, estado 2); estado 2 → `0x1ed8cdc` (contador
     `<i>5__2` + gate de `_highestScore`); estado 3 → `0x1ed8d90`
     (SetOff/score/unlock + reset + corpo de loop). Os bytes da tabela em
     `0xb55a29` vivem em `libil2cpp.so` (404) e **não foram lidos**.
   - **Ciclo sem estado terminal**: 1 → 2 → (1 | 3 → 1), repetindo
     indefinidamente. O contador `<i>` (`+0x28`) incrementa a cada
     entrada em estado 2; enquanto `<i> < 3`, reentra o corpo de loop
     (yield estado 1) sem reset; quando `<i> >= 3`, `_highestScore`
     decide: `< 1` reseta o contador e reentra o loop; `>= 1` faz o
     caminho play-button/score e yield `WaitForSeconds(1.5)` para o
     estado 3. Estado 3 sempre reseta o contador antes de reentrar o
     loop. A conclusão só acontece por T6 (outro estado, ex. após
     Dispose — não medido) ou por falha de guarda (U1).
   - **Corpo de loop compartilhado (T5, `0x1ed8ddc`/`0x1ed8de4`)**:
     chamada **virtual** `blr x8` (slot `[x9,#0x198]`) em `_random`
     (`+0x110`) com `(w1=0, w2=_simonGameButtons.Length)`; o resultado
     (`w0`) vai para `0x1ed76e0` com `s0` = literal em `0xb30000+0x110`
     (**valor não lido**, U10); o resultado de `0x1ed76e0` é o `Current`,
     estado 1, `return true`.
   - **3 yields**: `WaitForSeconds(2.0)` (estado 1), `WaitForSeconds(1.5)`
     (estado 2, só com `<i> >= 3` e `_highestScore >= 1`), resultado de
     `0x1ed76e0` (corpo de loop). Nenhum `WaitForSeconds` é reutilizado.
   - Sumidouro: `0x1ed8e4c` (`bl 0x1b88980`, **12 guardas nulas** `cbz`)
     — contados do desassembly completo (o censo registra 0). **Não há**
     sumidouro de bounds nesta janela: nenhuma chamada `0x1b88988`
     existe aqui (ausência explícita, U2).
5. **Cpp2IL** — `owner.cs`: classe `d__36` linhas 154–189 (4 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `<i>5__2 +0x28`); factory `PlayIdleState()` linhas 395–396,
   **privada**, sem parâmetros, com `[IteratorStateMachine]`;
   `_playButton +0x20` (linha 314), `_simonGameButtons +0x28` (linha
   316), `_scoreSprite +0x40` (linha 322), `_score +0x90` (linha 343),
   `_highestScore +0xD4` (linha 355), `_random +0x110` (linha 362).
   Corpos de método são stubs vazios.
6. **Chamadas (janela inteira)** — 17 sites (16 BL + 1 BLR): helpers
   `0x1b886e8` ×2, `0x1b88970` ×2, `0x1b88694` ×1, `0x1b88980` ×1;
   não-helpers `0x3cd11cc` ×2, `0x1e48634` ×2, `0x3da3d74` ×2,
   `0x3cd6428` ×1, `0x3354594` ×1, `0x1e536dc` ×1, `0x1ed76e0` ×1, e o
   `blr` virtual. **Este censo tem 0 `metadata_targets`** — nenhum alvo
   se resolve a partir da evidência deste filho (U4). Pista para o
   revisor (não afirmada como evidência deste filho): os mesmos vaddrs
   se resolvem nos censos dos irmãos — `0x3cd11cc` =
   `WaitForSeconds..ctor` (d6, f5), `0x1e48634` =
   `LevelButton.SetUnlockedState` (ce, f3), `0x3cd6428` =
   `SpriteRenderer.set_sprite` (ce, f3, f5), `0x3354594` =
   `Int32.ToString` (ce), `0x1e536dc` = `LevelButton.SetOff` (f5);
   `0x3da3d74` e `0x1ed76e0` não se resolvem em nenhum censo lido até
   aqui. MoveNext em si: token `0x0600392f`, mdi 14638, vaddr `0x1ed8c30`
   (registro `method` do censo, incluído no `result.json`).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Mapeamento estado→bloco da jump table** (U10) — inferido, não provado.
- **Alvos das 8 chamadas não-helpers + slot virtual** (U4), **literal
  float** em `0xb30000+0x110` (endereço medido, valor **não lido**, U10),
  **scheduler** dos yields (U3), **helper** `0x1b88980` (U1),
  **dependências T022–T025** (U9).
- `field_index`/`token` dos 4 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 544 B; censo 29 instr./2 calls (subconjunto) | `census.json` + `movenext.bin` | `6d56790e…` / `4b4dfce8…` |
| Desassembly MoveNext, 136 instr., 17 calls (esta rodada) | `move-next.asm.txt` | `c63e6e18…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

**D1 (censo incompleto)** — ver item 3 acima. Terceira ocorrência do padrão
sistemático (antes 020009e8, 020009f4): o extrator do censo não segue `br`
indireto. Nos demais filhos o censo bateu integralmente (020009ce,
020009d6, 020009f3, 020009f5).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (12 arestas).
- **U2** — **ausência**: nenhum guarda-de-limite / nenhuma chamada
  `0x1b88988` nesta janela.
- **U3** — scheduler Unity dos yields (2.0f, 1.5f, objeto de `0x1ed76e0`).
- **U4** — 8 alvos não-helpers + slot virtual sem identidade **neste**
  filho (censo com 0 `metadata_targets`); pista dos irmãos registrada,
  não afirmada.
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — mapeamento estado→bloco da jump table (inferido) + literal
  float em `0xb30000+0x110` não lido.
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- **O ponto que mais precisa de revisão é o mapeamento estado→bloco
  (U10)** e a **resolução dos alvos (U4)**: ler os 4 bytes da tabela em
  `0xb55a29` e resolver `0x1ed76e0`/`0x3da3d74`/o slot virtual confirmaria
  ou corrigiria os rótulos T1–T4 e o sentido do yield do corpo de loop
  sem retrabalhar o resto.
- **A máquina não tem estado terminal**: o ciclo 1→2→(1|3→1) é infinito
  por construção estática; a parada depende de Dispose/StopCoroutine
  (não medidos) ou de falha de guarda. Isso é medido, não inferido — mas
  vale confirmar no aceite do pai se "sem término" é o comportamento
  esperado de um idle state.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
