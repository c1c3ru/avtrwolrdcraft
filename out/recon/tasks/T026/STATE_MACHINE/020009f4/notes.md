# Notas — T026/STATE_MACHINE/020009f4 (sub-lote 4, filho 5/20)

Máquina: `<GameOver>d__46`, typedef 2546, token `0x020009f4`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `d4d8c6b179ad90d45b6531a455032718f78621db9ce8f07a221b3148772c8b48` ==
     spec) — janela MoveNext `0x1ed8604..0x1ed899c` (920 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (920 bytes, SHA
     `3ab9816bcab42005a8db73f8c5ca159367bbc6c42c5527b263336ec20f7e4b2e` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` —
     mesmo arquivo do filho 020009f3, baixado de novo para este filho).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `5b3123f1a2e9e41d2d1359ced32fff4dddab0dd16398361aa8d0b00cdb4a4a8f`):
   **230 instruções** na janela. `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **DIVERGÊNCIA D1 — o censo está incompleto para esta máquina (mesmo
   padrão sistemático de 020009e8).** O censo registra só **50 instruções
   alcançáveis e 8 calls** (todos `BL 0x1b886e8` do prólogo), porque a
   extração de fluxo não segue o despacho indireto por jump table
   (`br x10` em `0x1ed86b0`). O desassembly independente da mesma `.bin`
   verificada encontra o corpo inteiro do switch: **230 instruções e 34
   call sites (todos BL, 0 BLR)**. Cruzamento: **50/50 endereços do censo
   e 8/8 calls presentes no desassembly** (subconjunto consistente) — mas
   quem confiasse em `reachable_instruction_count=50` erraria por 180
   instruções e 26 call sites. O `result.json` usa a lista de calls da
   janela inteira (`calls_from_full_window`) e registra o gap em
   `flow_census_crosscheck`.
4. **Estrutura medida do MoveNext** (transições T0–T8 no `result.json`):
   - Despacho em `0x1ed868c`: `cmp #3, b.hi 0x1ed897c` (estado > 3 →
     `return false`); senão jump table em `0xb55a25` (`adr x10, #0x1ed86b4;
     ldrb w11, [x9, x8]; add x10, x10, x11, lsl #2; br x10`). Os 4 blocos
     de entrada (`0x1ed86b4`, `0x1ed870c`, `0x1ed8820`, `0x1ed8854`)
     **só** são alcançáveis pelo `br` (verificado por censo de alvos de
     branch do desassembly nesta rodada).
   - **Mapeamento estado→bloco INFERIDO (U10)**, por ordem de endereço +
     coerência do grafo de yields (cadeia linear 0→1→2→3→fim): estado 0 →
     `0x1ed86b4` (som `0x207487c` com `s0=1.0` + `0x1ed6e84`, yield nulo
     estado 1); estado 1 → `0x1ed870c` (tween `0x2082868` com
     `&_gameOverTweenId`, `0x1c78ab4`, Action `0x32cd13c` + `0x1d93e90`,
     `_gameOverTweenId =` resultado de `0x1d8b480`, yield do resultado de
     `0x1ed76e0(falseIndex, 1.5f)`, estado 2); estado 2 → `0x1ed8820`
     (yield do resultado de `0x1ed7364`, estado 3); estado 3 →
     `0x1ed8854` (loop das `_progressionLights` + score + `_playButton`,
     `return false` sem yield). Os bytes da tabela em `0xb55a25` vivem em
     `libil2cpp.so` (404) e **não foram lidos**.
   - **3 yields, nenhum `WaitForSeconds`**: nulo (estado 0), resultado de
     `0x1ed76e0` (estado 1), resultado de `0x1ed7364` (estado 2). Os dois
     yields não-nulos são objetos de chamadas gerenciadas (U4).
   - Loop de T4 (`0x1ed8874–0x1ed8900`): índice de -1, por luz
     `0x3cd6428` (com `_progressionLightOff`) + `0x2085a10` (floats 1.0);
     saída → `0x3da3d74`/`0x3cc84a8`/`0x3cd3c30` no `_score`, `0x1e48634`
     no `_playButton` (`w1=1`), `0x3ccbde8`, `return false`.
   - Sumidouros: `0x1ed8994` (`bl 0x1b88980`, **16 arestas**: 15 `cbz` +
     1 `b` incondicional em `0x1ed8904` quando o array de luzes é nulo no
     latch do loop) e `0x1ed8998` (`bl 0x1b88988`, **2 guardas-de-limite**)
     — contados do desassembly completo (o censo registra 0 para ambos).
5. **Cpp2IL** — `owner.cs`: classe `d__46` linhas 74–104 (4 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`,
   `falseIndex +0x28`); factory `GameOver(int falseIndex)` linha 378,
   **privada**, com `[IteratorStateMachine]`; `_playButton +0x20` (linha
   314), `_progressionLights +0x50` (linha 326), `_progressionLightOff
   +0x60` (linha 330), `_simonHead +0x80` (linha 339), `_score +0x90`
   (linha 343), `_soundPlayer +0x98` (linha 345), `_gameOverTweenId
   +0xC0` (linha 352), `_simonHeadStartX +0xD8` (linha 356). Corpos de
   método são stubs vazios.
6. **Chamadas (janela inteira)** — 34 sites BL, 0 BLR: helpers
   `0x1b886e8` ×8, `0x1b88694` ×3, `0x1b88970` ×1, `0x1b8885c` ×3,
   `0x1b88980` ×1, `0x1b88988` ×1; gerenciadas 17 alvos distintos ×1 cada
   (`0x207487c`, `0x1ed6e84`, `0x2082868`, `0x1c78ab4`, `0x1d915dc`,
   `0x32cd13c`, `0x1d93e90`, `0x1d8b480`, `0x1ed76e0`, `0x1ed7364`,
   `0x3cd6428`, `0x2085a10`, `0x3da3d74`, `0x3cc84a8`, `0x3cd3c30`,
   `0x1e48634`, `0x3ccbde8`) — todos **sem identidade resolvida**
   (metadata 404 — U4). Contagens recontadas do desassembly; correção de
   processo: o texto inicial do contrato dizia "15 alvos" por engano e
   foi **corrigido para 17** antes da entrega (a lista de 17 vaddrs
   estava certa).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Mapeamento estado→bloco da jump table** (U10) — inferido, não provado.
- **Alvos das 17 chamadas gerenciadas** (U4), **literais float**
  (`0xb2f000+0xc84`, `0xb2f000+0xdfc`, `0xb30000+0x18` — endereços medidos,
  valores **não lidos**, U10; nota: `0xb2f000+0xdfc` é o mesmo endereço do
  literal 0.1f do filho piloto, mas os bytes não foram relidos aqui, então
  nenhum valor é afirmado), **scheduler** dos yields (U3), **helpers**
  `0x1b88980`/`0x1b88988` (U1/U2), **dependências T022–T025** (U9).
- `field_index`/`token` dos 4 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 920 B; censo 50 instr./8 calls (subconjunto) | `census.json` + `movenext.bin` | `d4d8c6b1…` / `3ab9816b…` |
| Desassembly MoveNext, 230 instr., 34 calls (esta rodada) | `move-next.asm.txt` | `5b3123f1…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

**D1 (censo incompleto)** — ver item 3 acima. Segunda ocorrência do padrão
sistemático (a primeira foi 020009e8): o extrator do censo não segue `br`
indireto. Confirmado como sistemático para filhos com jump table; nos
demais filhos o censo bateu integralmente (020009ce, 020009d6, 020009f3).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (16 arestas) / `0x1b88988` (2 guardas).
- **U3** — scheduler Unity do yield nulo e dos objetos de yield de T2/T3.
- **U4** — 17 alvos gerenciados sem identidade (metadata 404).
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — mapeamento estado→bloco da jump table (inferido) + 3 literais
  float não lidos.
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- **O ponto que mais precisa de revisão é o mapeamento estado→bloco
  (U10)**: se a tabela em `0xb55a25` não seguir a ordem de endereço, os
  rótulos de estado T1–T4 trocam — mas os comportamentos por bloco, os
  yields e o fim sem yield não mudam. Ler os 4 bytes da tabela em
  `libil2cpp.so` confirmaria ou corrigiria os rótulos sem retrabalhar o
  resto.
- A cadeia é estritamente linear (0→1→2→3→fim, exatamente 3 yields) — sem
  contador e sem limite temporal medido; a duração dos yields de T2/T3
  depende da resolução de `0x1ed76e0`/`0x1ed7364` (U4).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
