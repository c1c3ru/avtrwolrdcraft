# Notas — T026/STATE_MACHINE/020009f8 (sub-lote 4, filho 9/20)

Máquina: `<StartRound>d__40`, typedef 2550, token `0x020009f8`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `4a41f9bcf41665169db1e5003d045e88e878fcddc39411eabfb757d3326334dc` ==
     spec) — janela MoveNext `0x1ed9748..0x1ed99a8` (608 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (608 bytes, SHA
     `6fb2a621b8d3c47a9e794805160cce5614095d4be652532e7b8baff8319ac10b` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` —
     mesmo arquivo dos filhos 020009f3–020009f7, baixado de novo para este
     filho).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `68eda6506ed3afa649f9f81265769569deac0bce396cef6bb22e22440d0c311d`):
   **152 instruções** na janela. `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **DIVERGÊNCIA D1 — o censo está incompleto para esta máquina (quinta
   ocorrência do padrão sistemático).** O censo registra só **38 instruções
   alcançáveis e 4 calls** (todos `BL 0x1b886e8` do prólogo), porque a
   extração de fluxo não segue o despacho indireto por jump table
   (`br x10` em `0x1ed97c0`). O desassembly independente da mesma `.bin`
   verificada encontra o corpo inteiro do switch: **152 instruções e 17
   call sites (16 BL + 1 BLR)**. Cruzamento: **38/38 endereços do censo e
   4/4 calls presentes no desassembly** (subconjunto consistente) — mas
   quem confiasse em `reachable_instruction_count=38` erraria por 114
   instruções e 13 call sites. O `result.json` usa a lista de calls da
   janela inteira (`calls_from_full_window`) e registra o gap em
   `flow_census_crosscheck`.
4. **Estrutura medida do MoveNext** (transições T0–T8 no `result.json`):
   - Despacho em `0x1ed979c`: `cmp #3, b.hi 0x1ed98c8` (estado > 3 →
     `return false`); senão jump table em `0xb55a31`, base `0x1ed97c4`.
     Os 4 blocos de entrada **só** são alcançáveis pelo `br` (verificado
     por censo de alvos de branch do desassembly nesta rodada).
   - **Mapeamento estado→bloco INFERIDO (U10)**, por ordem de endereço +
     coerência do grafo de yields: estado 0 → `0x1ed97c4` (yield
     `WaitForSeconds(1.0)`, estado 1); estado 1 → `0x1ed9808` (`<i>=0`,
     corpo de round); estado 2 → `0x1ed981c` (yield `WaitForSeconds`
     com literal, estado 3); estado 3 → `0x1ed9868` (`<i> += 1`, corpo
     de round). Os bytes da tabela em `0xb55a31` vivem em `libil2cpp.so`
     (404) e **não foram lidos**.
   - **Ciclo de round (T5, `0x1ed987c`)**: o estado 1 toca o índice 0 e
     o estado 3 incrementa `<i>` e toca o próximo índice; cada toque
     yielda o objeto de `0x1ed76e0` para o estado 2 (que espera um
     `WaitForSeconds` e volta ao estado 3). Quando o índice alcança
     `_currentRound`, a máquina completa: `_indexChecking = 0`, chamada
     `0x1ed6e84`, `return false`. O round toca exatamente
     `_currentRound` itens (índices `0.._currentRound-1`).
   - **Fonte do item**: se o índice `< _sequence._size`, o item vem de
     `0x2ca3394(_sequence, índice)`; se o índice esgotou a sequência, um
     sorteio virtual `blr` em `_random` (slot `[x9,#0x198]`, com
     `w2=_simonGameButtons.Length`) gera um índice que é **anexado** a
     `_sequence` (Add inline + slow path `0x2ca3684`) e usado como item.
   - **3 yields**: `WaitForSeconds(1.0)` (estado 0),
     `WaitForSeconds(literal em 0xb30000+0x110 — valor não lido)`
     (estado 2), objeto de `0x1ed76e0` (corpo de round, com o mesmo
     literal em `s0` e `w2=1`).
   - Sumidouro: `0x1ed99a4` (`bl 0x1b88980`, **6 guardas nulas** `cbz`)
     — contados do desassembly completo (o censo registra 0). **Não há**
     sumidouro de bounds nesta janela: nenhuma chamada `0x1b88988`
     existe aqui (ausência explícita, U2); o `b.hs` em `0x1ed992c` é um
     check de capacidade da lista que desvia para o slow path
     `0x2ca3684`, não para um sumidouro de erro.
5. **Cpp2IL** — `owner.cs`: classe `d__40` linhas 235–270 (4 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `<i>5__2 +0x28`); factory `StartRound()` linhas 405–406, **privada**,
   sem parâmetros, com `[IteratorStateMachine]`; `_simonGameButtons
   +0x28` (linha 316), `_currentRound +0xA4` (linha 347), `_indexChecking
   +0xA8` (linha 348), `_sequence +0xB0` (linha 349), `_random +0x110`
   (linha 362). Corpos de método são stubs vazios.
6. **Chamadas (janela inteira)** — 17 sites (16 BL + 1 BLR): helpers
   `0x1b886e8` ×4, `0x1b88970` ×2, `0x1b88694` ×3, `0x1b88980` ×1;
   não-helpers `0x3cd11cc` ×2, `0x2ca3394` ×1, `0x1ed6e84` ×1,
   `0x2ca3684` ×1, `0x1ed76e0` ×1, mais o `blr` virtual em `_random`
   (slot `[x9,#0x198]`). **Este censo tem 0 `metadata_targets`** —
   nenhum alvo se resolve a partir da evidência deste filho (U4). Pista
   para o revisor (não afirmada como evidência deste filho): `0x3cd11cc`
   = `WaitForSeconds..ctor` (d6, f5); `0x2ca3394`, `0x2ca3684`,
   `0x1ed6e84` e `0x1ed76e0` não se resolvem em nenhum censo lido até
   aqui. MoveNext em si: token `0x0600393b`, mdi 14650, vaddr `0x1ed9748`
   (registro `method` do censo, incluído no `result.json`).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Mapeamento estado→bloco da jump table** (U10) — inferido, não provado.
- **Alvos das 5 chamadas não-helpers + slot virtual** (U4), **literal
  float** em `0xb30000+0x110` (endereço medido, valor **não lido**, U10),
  **scheduler** dos yields (U3), **helper** `0x1b88980` (U1),
  **dependências T022–T025** (U9).
- `field_index`/`token` dos 4 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 608 B; censo 38 instr./4 calls (subconjunto) | `census.json` + `movenext.bin` | `4a41f9bc…` / `6fb2a621…` |
| Desassembly MoveNext, 152 instr., 17 calls (esta rodada) | `move-next.asm.txt` | `68eda650…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

**D1 (censo incompleto)** — ver item 3 acima. Quinta ocorrência do padrão
sistemático (antes 020009e8, 020009f4, 020009f6, 020009f7): o extrator do
censo não segue `br` indireto. Nos demais filhos o censo bateu
integralmente (020009ce, 020009d6, 020009f3, 020009f5).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (6 arestas).
- **U2** — **ausência**: nenhum guarda-de-limite / nenhuma chamada
  `0x1b88988` nesta janela.
- **U3** — scheduler Unity dos yields.
- **U4** — 5 alvos não-helpers + slot virtual sem identidade **neste**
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
- **Os pontos que mais precisam de revisão são o mapeamento estado→bloco
  (U10) e a resolução dos alvos (U4)**: ler os 4 bytes da tabela em
  `0xb55a31` e resolver `0x1ed76e0`/`0x1ed6e84`/o slot virtual confirmaria
  ou corrigiria os rótulos T1–T4 e o sentido do yield de round sem
  retrabalhar o resto.
- Detalhe medido que vale confirmar no aceite: o caminho de outro-estado
  (T6) **compartilha** o bloco `0x1ed98c8` com o caminho de fim de round
  (T5) — ambos chegam ao epílogo com `w22` já ajustado (0 ou 1).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
