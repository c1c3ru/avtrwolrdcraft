# Notas — T026/STATE_MACHINE/020009f5 (sub-lote 4, filho 6/20)

Máquina: `<LightButton>d__41`, typedef 2547, token `0x020009f5`,
dono `Game.Level.LevelTurtleSimonGame`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `551deb36b5d644247e44b7a9a85de543a864716ba38c1116afbaa071b85ce180` ==
     spec) — janela MoveNext `0x1ed89e8..0x1ed8be4` (508 bytes),
     `bounded_flow_only`.
   - `movenext.bin` (508 bytes, SHA
     `dc72508d8bdf542b3206a456b7b22f006ea35614c49a9337a1d3f874b748da00` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTurtleSimonGame.cs` (SHA
     `f9e16584f7ada6920ca2a36bffecf35e727f12966c9902fec40bed7fe6d7402d` —
     mesmo arquivo dos filhos 020009f3/020009f4, baixado de novo para este
     filho).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `a724a3b23318f207ee343a504d1a445a8bc25b6f77041bf14f2dd1c49f903862`):
   **127 instruções** na janela. `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Cruzamento com o censo: completo** — **127/127 endereços alcançáveis,
   16/16 calls, 24/25 taken edges (+1 RET)**. Sem divergência de cobertura
   (ao contrário de 020009e8/020009f4, este filho não tem jump table: o
   despacho é por comparação direta de estado).
4. **Estrutura medida do MoveNext** (transições T0–T6 no `result.json`):
   - Despacho em `0x1ed8a54`: `cmp #1, b.eq 0x1ed8ac8` (estado 1 → T3);
     `cbnz w8, 0x1ed8bc8` (qualquer outro estado, incluindo -1 →
     `return false`, T4). Estado 0 cai em T1.
   - **T1 (estado 0, som opcional)**: `state=-1`; se `withButtonSound`
     (`+0x20`) for 0, pula o som; se 1 e `_soundPlayer` (`+0x98`) não for
     nulo (`UnityEngine.Object.op_Inequality`, 0x1ed8aa4), toca
     `PWC.GameSoundPlayer.Play` (0x1ed8b24) com o tipo selecionado por
     `index` (tabela estática em `0x3f99fc0`, 3 entradas — valores **não
     lidos**, U10; `index > 2` usa o tipo padrão do GOT) e volume `1.0f`.
   - **T2 (estado 0, continuação)**: gate de tempo — se `time` (`+0x34`)
     `<= 0.0`, `return false` sem yield e sem trocar o sprite. Se
     `time > 0`: `SpriteRenderer.set_sprite` (0x1ed8b84) no botão
     `_simonGameButtons[index]` com `_simonGameButtonOnSprites[index]`
     (ambos os acessos com bounds-check); depois yield de um
     **novo `WaitForSeconds(time)`** (alocado em 0x1ed8b98/0x1ed8ba8, a
     duração é o campo `time`, não uma constante), `state=1`,
     `return true`.
   - **T3 (estado 1)**: `state=-1`;
     `Game.Level.LevelButton.SetOff(_simonGameButtons[index])` (0x1ed8afc),
     `return false`. Estado terminal, sem yield.
   - Sumidouros: `0x1ed8bdc` (`bl 0x1b88980`, **10 guardas nulas** `cbz`) e
     `0x1ed8be0` (`bl 0x1b88988`, **3 guardas-de-limite** `b.hs`) — contados
     do desassembly e conferindo com as taken edges do censo.
5. **Cpp2IL** — `owner.cs`: classe `d__41` linhas 113–148 (6 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `withButtonSound +0x20`,
   `<>4__this +0x28`, `index +0x30`, `time +0x34`); factory
   `LightButton(int index, float time, bool withButtonSound = false)`
   linhas 382–383, **privada**, com `[IteratorStateMachine]`;
   `_simonGameButtons +0x28` (linha 316, `LevelButton[]`),
   `_simonGameButtonOnSprites +0x30` (linha 318, `Sprite[]`),
   `_soundPlayer +0x98` (linha 345). Corpos de método são stubs vazios.
6. **Chamadas — 16 sites BL, 0 BLR, e TODOS os 5 alvos gerenciados
   RESOLVIDOS pelos `metadata_targets` do censo** (token + mdi no
   `result.json`): `UnityEngine.Object.op_Inequality` (`0x3ccab90`,
   `0x060007c7`, mdi 87071), `PWC.GameSoundPlayer.Play` (`0x207487c`,
   `0x06005733`, mdi 22322), `UnityEngine.SpriteRenderer.set_sprite`
   (`0x3cd6428`, `0x060008cf`, mdi 87335),
   `UnityEngine.WaitForSeconds..ctor` (`0x3cd11cc`, `0x060007e5`, mdi
   87101), `Game.Level.LevelButton.SetOff` (`0x1e536dc`, `0x06003112`, mdi
   12561). Helpers de runtime sem identidade: `0x1b886e8` ×6,
   `0x1b8885c` ×1, `0x1b88970` ×1, `0x1b88694` ×1, `0x1b88980` ×1,
   `0x1b88988` ×1. MoveNext em si: token `0x06003929`, mdi 14632, vaddr
   `0x1ed89e8` (registro `method` do censo, incluído no `result.json`).

## Correção que esta rodada revelou nos filhos anteriores

Ao ler os `metadata_targets` do censo deste filho, verifiquei que os
censos de **020009ce (44 calls resolvidas), 020009d6 (4) e 020009f3 (9)**
também resolvem alvos gerenciados — mas os contratos já entregues desses
3 filhos afirmam em prosa (U4 e `dependency_effects`) que nenhum alvo se
resolve. O `result.json` deles já continha os `metadata_targets` (o
`build_contract.py` os copia), então o dado de máquina estava certo; a
**prosa estava errada**. Correção aplicada nesta rodada aos 3 filhos
(ver `notes.md` de cada um): U4 reescrito listando os alvos resolvidos
com token/mdi e só os não-resolvidos restantes; `dependency_effects`
ajustado; `result.json` regenerado e revalidado. 020009e8 e 020009f4 não
têm `metadata_targets` no censo (0 resolvidos) — os contratos deles
estão corretos nesse ponto e não foram tocados.

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (U8).
- **Conteúdo da tabela de tipos de som** em `0x3f99fc0` (U10) — qual tipo
  cada `index` 0..2 seleciona; e o tipo padrão do GOT usado quando
  `index > 2`.
- **Efeitos colaterais/exceções** dos 5 alvos resolvidos (U4 — identidades
  conhecidas, comportamento interno não modelado), **scheduler** do
  `WaitForSeconds(time)` (U3), **helpers** `0x1b88980`/`0x1b88988` (U1/U2),
  **dependências T022–T025** (U9).
- `field_index`/`token` dos 6 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: janela 508 B; censo 127 instr./16 calls | `census.json` + `movenext.bin` | `551deb36…` / `dc72508d…` |
| Desassembly MoveNext, 127 instr., 16 calls (esta rodada) | `move-next.asm.txt` | `a724a3b2…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f9e16584…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

Nenhuma para este filho. (A correção de prosa nos filhos 020009ce,
020009d6 e 020009f3, descrita acima, é uma correção de texto dos
contratos anteriores, não uma divergência de evidência deste filho.)

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (10 arestas) / `0x1b88988` (3 guardas).
- **U3** — scheduler Unity do `WaitForSeconds(time)`.
- **U4** — efeitos/exceções dos 5 alvos **resolvidos** (identidades com
  token/mdi no `result.json`); helpers de runtime sem identidade.
- **U5** — regiões de exceção / corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — conteúdo da tabela de tipos de som em `0x3f99fc0` (não lida).
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
- O único yield usa `time` como duração — um float de runtime, não uma
  constante; a duração real depende do chamador da factory.
