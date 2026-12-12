# Notas — T026/STATE_MACHINE/020009e8 (sub-lote 4, filho 3/20)

Máquina: `<AnimateLights>d__3`, typedef 2534, token `0x020009e8`,
dono `Game.Level.LevelLockedCarrotCabinet`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `b9d13872897fd750d3ee7e7d480bb78ad2a815aa2a36c7de3dce008d430455a6` ==
     spec) — janela MoveNext `0x1ed4eac..0x1ed5194` (744 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (744 bytes, SHA
     `8e5c86902f47593f000e3895848e24416d900c30453fa78f0d32c2ba7782da37` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelLockedCarrotCabinet.cs` (SHA
     `139c56f88bc21f1df3715ceff70abb22ca6c2ca07c05af5965098ec24f68e8fc`).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `7e41fb729900384f58a55ae69103ddd54b4cb2e6287faf1db5d7c6d71dd972aa`):
   **186 instruções** na janela. `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **DIVERGÊNCIA D1 — o censo está incompleto para esta máquina.** O censo
   registra só **26 instruções alcançáveis e 1 call**, porque a extração de
   fluxo não segue o despacho indireto por jump table (`br x11` em
   `0x1ed4efc`): ela parou no `br` (aresta `BR`, alvo nulo) e registrou só
   o prólogo (21 instruções) + o epílogo (5 instruções). O desassembly
   independente da mesma `.bin` verificada encontra o corpo inteiro do
   switch: **186 instruções e 20 call sites (19 BL + 1 BLR)**. Cruzamento:
   **26/26 endereços do censo e 1/1 call presentes no desassembly** (o
   censo é um subconjunto consistente, não um erro de bytes) — mas quem
   confiasse em `reachable_instruction_count=26` como o `MoveNext` inteiro
   erraria por 160 instruções e 19 call sites. Por isso o `result.json`
   usa a lista de calls da janela inteira (`calls_from_full_window`) e
   registra o gap em `flow_census_crosscheck`. **Problema sistemático
   potencial**: qualquer outro filho do lote cujo `MoveNext` use jump
   table terá o mesmo sub-registro no censo — verificar em cada filho
   (ver "Ressalvas").
4. **Estrutura medida do MoveNext** (transições T0–T10 no `result.json`):
   - Despacho em `0x1ed4ed8`: `cmp #4, b.hi 0x1ed5178` (estado > 4 →
     `return false`); senão jump table em `0xb55a20` (`adr x11, #0x1ed4f00;
     ldrb w12, [x10, x9]; add x11, x11, x12, lsl #2; br x11`). Os 5
     blocos de entrada (`0x1ed4f00`, `0x1ed4f18`, `0x1ed4fa4`,
     `0x1ed5048`, `0x1ed50cc`) **só** são alcançáveis pelo `br` — nenhum
     branch direto na janela os alveja (verificado por censo de alvos de
     branch do desassembly nesta rodada).
   - **Mapeamento estado→bloco INFERIDO (U10)**, por ordem de endereço
     (codegen padrão de switch denso) + coerência do grafo de yields:
     estado 0 → `0x1ed4f00` (`<i>=0`, turn-on `w1=1`, yield estado 1);
     estado 1 → `0x1ed4f18` (turn-off `w1=0` em todas as lâmpadas, yield
     estado 2); estado 2 → `0x1ed4fa4` (`<i>+=1`; `>2` → init do
     countdown; senão turn-on + yield estado 1); estado 3 → `0x1ed5048`
     (lâmpada `<i>` com `w1=0` se `<i>>=1`, yield estado 4); estado 4 →
     `0x1ed50cc` (`<i>-=1`; `<0` → callback + fim; senão lâmpada `<i>`
     com `w1=1`, yield estado 3). Os bytes da tabela em `0xb55a20` vivem
     em `libil2cpp.so` (404) e **não foram lidos** — o mapeamento é o
     único elemento inferido; cada comportamento por bloco é medido, com
     sites.
   - **4 yields, todos `WaitForSeconds(0.25f)` novo** (alocações em
     `0x1ed5018`, `0x1ed4f78`, `0x1ed5098`, `0x1ed5130`; `fmov s0, #0.25`
     antes de cada `.ctor 0x3cd11cc`); `Current` com write barrier;
     estados de yield 1/2/4/3 (o `stur` de `0x1ed50c0` é compartilhado
     pelos yields de estado 2 e 4).
   - Contagem: a alternância 1↔2 roda exatamente 3 visitas ao estado 2
     (`<i>` = 1, 2, 3) e sai para o countdown quando `<i>>2`; o countdown
     3↔4 decrementa `<i>` de `length-1` até -1.
   - Fim (T7, `0x1ed5160`): `onAnimationEnd` nulo → `return false` sem
     callback; não nulo → invoke por `BLR` (`x9=[x8,#0x18]`,
     `x0=[x8,#0x40]`, `x1=[x8,#0x28]` — mesma forma de dispatch de
     delegate do filho piloto), depois `return false`.
   - Sumidouros: `0x1ed518c` (`bl 0x1b88980`, **14 guardas-nulas**) e
     `0x1ed5190` (`bl 0x1b88988`, **4 guardas-de-limite**) — contados do
     desassembly completo nesta rodada (o censo registra 0 para ambos).
5. **Cpp2IL** — `owner.cs`: classe `d__3` linhas 6–34 (5 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `onAnimationEnd +0x28`, `<i>5__2 +0x30`); factory
   `AnimateLights(Action onAnimationEnd)` linhas 55–56, **privada**, com
   `[IteratorStateMachine]`; `_lamps +0x20` (linha 46). Corpos de método
   são stubs vazios.
6. **Chamadas (janela inteira)** — 20 sites: `0x22b6b44` ×4 (por lâmpada,
   `w1=0` ou `1`), `0x3cd11cc` (WaitForSeconds .ctor) ×4, `0x1b88970`
   (alloc) ×4, `0x1b88694` (write barrier) ×4, `0x1b886e8` (lazy init) ×1,
   `0x1b88980` ×1, `0x1b88988` ×1, `BLR` (delegate) ×1. O único alvo
   gerenciado (`0x22b6b44`) está **sem identidade resolvida** (metadata
   404 — U4).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Mapeamento estado→bloco da jump table** (U10) — inferido, não provado;
  os bytes da tabela não foram lidos.
- **Alvo de `0x22b6b44`** e **alvo do delegate `onAnimationEnd`** (U4),
  **scheduler** dos yields (U3), **helpers** `0x1b88980`/`0x1b88988`
  (U1/U2), **dependências T022–T025** (U9).
- `field_index`/`token` dos 5 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 744 B; censo 26 instr./1 call (subconjunto) | `census.json` + `movenext.bin` | `b9d13872…` / `8e5c8690…` |
| Desassembly MoveNext, 186 instr., 20 calls (esta rodada) | `move-next.asm.txt` | `7e41fb72…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `139c56f8…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

**D1 (censo incompleto)** — ver item 3 acima. O censo não segue o `br`
indireto e sub-registra o `MoveNext` (26 vs 186 instruções, 1 vs 20
calls). Nenhuma afirmação do censo foi tratada como falsa — é um
subconjunto — mas o contrato foi construído do desassembly, não do censo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (14 guardas) / `0x1b88988` (4 guardas);
  efeito desconhecido.
- **U3** — scheduler Unity dos yields `WaitForSeconds(0.25f)`.
- **U4** — alvo de `0x22b6b44` (×4) e do delegate `onAnimationEnd`.
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — mapeamento estado→bloco da jump table (inferido; bytes da
  tabela em `0xb55a20` não lidos).
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- **O ponto que mais precisa de revisão é o mapeamento estado→bloco
  (U10)**: se a tabela em `0xb55a20` não seguir a ordem de endereço, os
  rótulos de estado T1–T5 trocam — mas os comportamentos por bloco, os
  yields e o fim por callback não mudam. Ler os 5 bytes da tabela em
  `libil2cpp.so` confirmaria ou corrigiria os rótulos sem retrabalhar o
  resto.
- **D1 é potencialmente sistemático**: o extrator do censo não segue `br`
  indireto. Nos próximos filhos do lote, comparar
  `reachable_instruction_count` com o total desmontado da janela; se
  houver jump table, aplicar o mesmo tratamento (calls da janela inteira
  + divergência D1).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
