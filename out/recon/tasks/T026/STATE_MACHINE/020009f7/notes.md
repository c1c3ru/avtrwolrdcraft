# Notas — T026/STATE_MACHINE/020009f7 (sub-lote 4, filho 8/20)

Máquina: `<StartGamePlay>d__39`, typedef 2549, token `0x020009f7`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `dd4a702d137a1935dde4242a437df17b06c8e2514971329c35b98a5a0eda1307` ==
     spec) — janela MoveNext `0x1ed8e9c..0x1ed96fc` (2144 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (2144 bytes, SHA
     `810cf507d802096163ca1269467cb38475e61a88385e44181ba5e093b3940645` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` —
     mesmo arquivo dos filhos 020009f3–020009f6, baixado de novo para este
     filho).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `d1dbe14365b95280b0bfc250d67ac7c75f7c7a09329233de2d1308131d32fd13`):
   **536 instruções** na janela — a maior máquina deste sub-lote.
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **DIVERGÊNCIA D1 — o censo está incompleto para esta máquina (quarta
   ocorrência do padrão sistemático).** O censo registra só **72 instruções
   alcançáveis e 13 calls** (todos `BL 0x1b886e8` do prólogo), porque a
   extração de fluxo não segue o despacho indireto por jump table
   (`br x10` em `0x1ed8f90`). O desassembly independente da mesma `.bin`
   verificada encontra o corpo inteiro do switch: **536 instruções e 59
   call sites (58 BL + 1 BLR)**. Cruzamento: **72/72 endereços do censo e
   13/13 calls presentes no desassembly** (subconjunto consistente) — mas
   quem confiasse em `reachable_instruction_count=72` erraria por 464
   instruções e 46 call sites. O `result.json` usa a lista de calls da
   janela inteira (`calls_from_full_window`) e registra o gap em
   `flow_census_crosscheck`.
4. **Estrutura medida do MoveNext** (transições T0–T11 no `result.json`):
   - Despacho em `0x1ed8f6c`: `cmp #3, b.hi 0x1ed9474` (estado > 3 →
     `return false`); senão jump table em `0xb55a2d`, base `0x1ed8f94`.
     Os 4 blocos de entrada **só** são alcançáveis pelo `br` (verificado
     por censo de alvos de branch do desassembly nesta rodada).
   - **Mapeamento estado→bloco INFERIDO (U10)**, por ordem de endereço +
     coerência do grafo de yields: estado 0 → `0x1ed8f94` (setup);
     estado 1 → `0x1ed9084` (yield `WaitForSeconds`, estado 2);
     estado 2 → `0x1ed90e0` (`<i> += 1`, 9 rounds); estado 3 →
     `0x1ed9104` (`<i> += 1`, countdown). Os bytes da tabela em
     `0xb55a2d` vivem em `libil2cpp.so` (404) e **não foram lidos**.
   - **Fluxo**: estado 0 faz o setup (loop A nas luzes de
     `_giftsSequenceSuccessCheckpoints`, som opcional, loop B nos braços
     do Simon com tween por braço, constrói a lista
     `<randromIndexes> = [0,1,2,3]`, `<i>=0`) e cai no sorteio (T6) →
     yield estado 1. Estados 1↔2 alternam por até 9 rounds (a duração do
     `WaitForSeconds` do estado 1 muda quando `<i>==6` — literais em
     `0xb30000+0xc80/0xc84`, **valores não lidos**). Com `<i> >= 9`, entra
     o countdown (T5: som + `<>7__wrap4 = _countdownSprites`, `<i>=0`);
     o estado 3 mostra um sprite de contagem por yield
     (`WaitForSeconds(1.0)`) até `<i> >= length`, e então T8 termina:
     `<>7__wrap4=null`, sprite vazio, reset da posição do score,
     `_currentRound=1`, `return false`.
   - **Sorteio compartilhado (T6, `0x1ed95d0`)**: chamada **virtual**
     `blr x9` (slot `[x8,#0x198]`) em `_random` (`+0x110`) com
     `(w1=0, w2=tamanho da lista)`; o resultado alimenta `0x2ca3394`
     (elemento da lista → `<randromIndex>`), `0x2ca4c20` remove o
     elemento do pool, e o índice anterior (`w21`, -1 no primeiro sorteio)
     é re-adicionado ao pool — o pool fica com 4 elementos após o
     primeiro sorteio e nunca esvazia na janela medida. O yield é o
     resultado de `0x1ed76e0` (com `s0` = literal em `0xb2f000+0xdfc` ou
     `1.0f` quando `<i>==8`), estado 1.
   - **4 yields**: objeto de `0x1ed76e0` (sorteio, estados 0 e 2),
     `WaitForSeconds` com duração por `<i>==6` (estado 1),
     `WaitForSeconds(1.0)` (countdown, estado 3).
   - Sumidouros: `0x1ed96f4` (`bl 0x1b88980`, **37 arestas**: 34 `cbz` +
     3 `b` incondicionais nos latches dos loops) e `0x1ed96f8`
     (`bl 0x1b88988`, **8 guardas-de-limite** `b.hs`) — contados do
     desassembly completo (o censo registra 0 para ambos). Nota: o `b.hs`
     em `0x1ed8fc0` é inalcançável para índices não-negativos (segue um
     `b.ge` de saída na mesma comparação) — registrado como escrito, não
     elidido.
5. **Cpp2IL** — `owner.cs`: classe `d__39` linhas 193–232 (7 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `<randromIndexes>5__2 +0x28` (List<Int32>, com o typo "randrom" da
   fonte), `<i>5__3 +0x30`, `<randromIndex>5__4 +0x34`,
   `<>7__wrap4 +0x38` (Sprite[])); factory `StartGamePlay()` linhas
   402–403, **privada**, sem parâmetros, com `[IteratorStateMachine]`;
   `_countdownSprites +0x38` (linha 320), `_emptySprite +0x48` (linha
   324), `_progressionLights +0x50` (linha 326), `_progressionLightOn
   +0x58` (linha 328), `_simonArms +0x88` (linha 341), `_score +0x90`
   (linha 343), `_soundPlayer +0x98` (linha 345), `_currentRound +0xA4`
   (linha 347), `_sequence +0xB0` (linha 349),
   `_giftsSequenceSuccessCheckpoints +0xB8` (linha 350),
   `_gameStartTweenIds +0xC8` (linha 353), `_givenTopGift +0xD0` (linha
   354), `_random +0x110` (linha 362). Corpos de método são stubs vazios.
6. **Chamadas (janela inteira)** — 59 sites (58 BL + 1 BLR): helpers
   `0x1b886e8` ×13, `0x1b8885c` ×5, `0x1b88970` ×3, `0x1b88694` ×6,
   `0x1b88980` ×1, `0x1b88988` ×1; não-helpers 20 alvos distintos
   (39 sites): `0x3cd6428` ×3, `0x2085a10` ×1, `0x3cd11cc` ×2,
   `0x3ccab90` ×2, `0x207487c` ×2, `0x2082868` ×1, `0x1c78b40` ×1,
   `0x1d93e74` ×1, `0x1d91704` ×1 (vaddr novo, não aparece no irmão f3),
   `0x1d8b480` ×1, `0x2ca2e30` ×1, `0x3cc84a8` ×1, `0x3cd3c30` ×1,
   `0x1ed77a0` ×1, `0x1ed764c` ×1, `0x3ccbf8c` ×1, `0x2ca3684` ×5,
   `0x2ca3394` ×1, `0x2ca4c20` ×1, `0x1ed76e0` ×1; mais o `blr` virtual
   em `_random` (slot `[x8,#0x198]`). **Este censo tem 0
   `metadata_targets`** — nenhum alvo se resolve a partir da evidência
   deste filho (U4). Pista para o revisor (não afirmada como evidência
   deste filho): os mesmos vaddrs se resolvem nos censos dos irmãos
   (lista em U4/`dependency_effects`); `0x2085a10`, `0x1d91704`,
   `0x2ca2e30`, `0x1ed77a0`, `0x1ed764c`, `0x3ccbf8c`, `0x2ca3684`,
   `0x2ca3394`, `0x2ca4c20` e `0x1ed76e0` não se resolvem em nenhum censo
   lido até aqui. MoveNext em si: token `0x06003935`, mdi 14644, vaddr
   `0x1ed8e9c` (registro `method` do censo, incluído no `result.json`).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Mapeamento estado→bloco da jump table** (U10) — inferido, não provado.
- **Alvos das 20 chamadas não-helpers + slot virtual** (U4), **literais
  float** (`0xb30000+0xc80/0xc84`, `0xb2f000+0xe48`, `0xb2f000+0xcfc`,
  `0xb2f000+0xdfc`, `0xb30000+0xac` — endereços medidos, valores **não
  lidos**, U10), **scheduler** dos yields (U3), **helpers** `0x1b88980`/
  `0x1b88988` (U1/U2), **dependências T022–T025** (U9).
- `field_index`/`token` dos 7 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 2144 B; censo 72 instr./13 calls (subconjunto) | `census.json` + `movenext.bin` | `dd4a702d…` / `810cf507…` |
| Desassembly MoveNext, 536 instr., 58 calls (esta rodada) | `move-next.asm.txt` | `d1dbe143…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

**D1 (censo incompleto)** — ver item 3 acima. Quarta ocorrência do padrão
sistemático (antes 020009e8, 020009f4, 020009f6): o extrator do censo não
segue `br` indireto. Nos demais filhos o censo bateu integralmente
(020009ce, 020009d6, 020009f3, 020009f5).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (37 arestas) / `0x1b88988` (8 guardas).
- **U3** — scheduler Unity dos yields.
- **U4** — 20 alvos não-helpers + slot virtual sem identidade **neste**
  filho (censo com 0 `metadata_targets`); pista dos irmãos registrada,
  não afirmada.
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — mapeamento estado→bloco da jump table (inferido) + 6 literais
  float não lidos.
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- **Os pontos que mais precisam de revisão são o mapeamento estado→bloco
  (U10) e a resolução dos alvos (U4)**: ler os 4 bytes da tabela em
  `0xb55a2d` e resolver `0x1ed76e0`, `0x2ca3394`/`0x2ca4c20`/`0x2ca3684`
  (pool da lista) e o slot virtual confirmaria ou corrigiria os rótulos
  T1–T4 e o sentido do yield de sorteio sem retrabalhar o resto.
- O campo `<i>` é compartilhado entre a fase de rounds (até 9) e a fase
  de countdown (resetado a 0 por T5) — medido, não inferido; vale
  confirmar no aceite do pai que o reuso do campo é intencional.
- Correção de processo nesta rodada: o `child.json` inicial dizia
  "quatro" escritas de `Current`; corrigido para **três** antes da
  entrega (T6, T2, T7 — T1 cai em T6 e compartilha a escrita).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
