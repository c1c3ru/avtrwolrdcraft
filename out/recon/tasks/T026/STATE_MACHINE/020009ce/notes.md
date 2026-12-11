# Notas — T026/STATE_MACHINE/020009ce (sub-lote 4, filho 1/20)

Máquina: `<PlayItemsFlyingAway>d__14`, typedef 2508, token `0x020009ce`,
dono `Game.Level.LevelTreasureHuntButton`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (161.933 bytes, SHA
     `0677f868ce87d0ae06bb88d8230c3ebad663beb360fdfea9e28a946df9bc4c27` ==
     spec) — 721 instruções alcançáveis, janela MoveNext
     `0x1ecd770..0x1ece2b4` (2.884 bytes), `bounded_flow_only`.
   - `movenext.bin` (2.884 bytes, SHA
     `30f339024967c88171f0df223d4d4589e0dcddde59e9cf5b0cfcd467a43e682c` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelTreasureHuntButton.cs` (3.377 bytes, SHA
     `ac0e67a7cedc7fe9d8780fab1d014a24e08acf4982ab901e0980f48781703c32`).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema via
   pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA
   `eb985b003bf3f849764f8bba231da885285a5580ac298b419378968db442b194`).
   Cruzamento com o censo: **721/721 endereços alcançáveis, 113/113 calls,
   98/98 taken edges** (+1 aresta RET com alvo nulo, o `ret` do epílogo em
   `0x1ecdf50`). `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Estrutura medida do MoveNext** (transições T0–T12 no `result.json`):
   - Despacho em `0x1ecd8f4`: estado 2 → `0x1ecdbf4`, estado 1 → `0x1ecdca4`,
     estado 0 → fallthrough `0x1ecd914`, outros → `return false`.
   - Estado 0: `state=-1` antes de tudo; aloca `<>c__DisplayClass14_0`
     (`+0x28`); chamada gerenciada `0x24f1424` (receiver `_dropArea`,
     `w1=1`) cujo resultado vai para `levelItemsToHide (+0x18)` da display
     class; **gate: length < 5 → `return false`** (`0x1ecd998`/`0x1ecd99c`);
     `_wasPressed = 1` (`[<>4__this+0x3c]`); chamada `0x1e48634`; aloca
     lista scratch (x22).
   - Loop A (`0x1ecda10–0x1ecdb80`): itens 4..len do array, com predicado
     `0x3ccb8d8` (pula o item se verdadeiro) e append na lista scratch
     (inline Add ou `0x2cf071c`).
   - Loop B (`0x1ecdf8c–0x1ece1b0`): aloca `<flyingItems>5__2` (`+0x30`),
     por item da lista scratch faz setup de floats (`s9=-1.0`, literal em
     `0xb2f000+0xe24` **não lido**) e chamadas gerenciadas (incl.
     `0x3caf19c` com `w1=0x32=50`), append em `<flyingItems>`.
   - Loop C (`0x1ece1e4–0x1ece2a8`): `finishCounter = 0`, por item de
     `flyingItems` registra Action via `0x32cd13c` (em `<>9__0 +0x20`) e
     chama `0x1d93e90`. Saída → check-1.
   - Check-1 / estado 1 (`0x1ecdcb0`): `finishCounter == flyingItems._size`
     ? loop D : **yield-1** (`Current=null`, `state=1`, `return true`).
   - Loop D (`0x1ecdd24–0x1ecdee4`): `finishCounter = 0`, por item aloca
     `<>c__DisplayClass14_1`, preenche floats de posição (literal em
     `0xb2f000+0xd3c` **não lido**), tween `0x1c6e438` (`s0=0.0, s1=1.0`),
     Action em `<>9__2 +0x28`. Saída → check-2.
   - Check-2 / estado 2 (`0x1ecdc00`): `finishCounter == _size` ? (`count<1`
     → conclusão : loop E) : **yield-2** (`Current=null`, `state=2`,
     `return true`).
   - Loop E (`0x1ecdc3c–0x1ecdc8c`) + conclusão: chamada `0x1ecc76c`,
     `return false`.
   - **Os dois yields retornam `Current=null`** — nenhum `WaitForSeconds`
     ou outro objeto de yield é criado nesta máquina.
   - Sumidouro de erro `0x1ece2ac`: `bl 0x1b88980` (+ fallthrough para
     `bl 0x1b88988` em `0x1ece2b0`). **56 arestas** de guarda-nula e
     **3 arestas** de guarda-de-limite — contadas a partir das taken edges
     do censo nesta rodada, não copiadas de prosa.
4. **Cpp2IL** — `owner.cs` lido por completo: classe `d__14` linhas 38–72
   (5 campos, offsets confirmados); display classes `<>c__DisplayClass14_0`
   linhas 6–18 e `<>c__DisplayClass14_1` linhas 21–34; factory
   `PlayItemsFlyingAway()` linhas 109–110 com `[IteratorStateMachine]`;
   campos do dono `_dropArea +0x20` (linha 78), `_button +0x30` (linha 82),
   `_wasPressed +0x3C` (linha 85). Corpos de método são stubs vazios —
   nenhuma semântica foi tirada deles.
5. **Chamadas** — 113 sites BL, 0 BLR: helpers de runtime 58
   (`0x1b886e8` lazy-init ×29, `0x1b88694` write barrier ×10, `0x1b88970`
   alloc ×8, `0x1b8885c` ×7, `0x1b88980` ×1, `0x1b88988` ×1,
   `Object..ctor 0x339a46c` ×2) e **55 chamadas gerenciadas para 35 alvos
   distintos, todos sem identidade resolvida** (`metadata_methods.jsonl`
   404 — U4). Contagens recontadas do censo nesta rodada.

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Não há `.bin`/`.asm.txt` nem SHA de janela para nenhum
  deles, e **não existe** arquivo de produtor anterior para esta máquina
  (diferente do piloto). Por isso o contrato **não** afirma que Dispose é
  um único `RET`, **não** afirma que Reset lança, e **não** registra
  vaddr/token/method_definition_index para esses métodos — todos `null`
  com nota (U8).
- **Alvos das 35 chamadas gerenciadas** (U4), **literais float**
  (`0xb2f000+0xe24`, `0xb2f000+0xd3c`, U10), **se os callbacks registrados
  incrementam `finishCounter`** (inferido apenas dos checks T5/T7, U4/U10),
  **semântica do scheduler** do yield nulo (U3), **helpers** `0x1b88980` /
  `0x1b88988` (U1/U2), **dependências T022–T025** (U9).
- `field_index`/`token` dos 5 campos: `null` — o metadata está ausente
  (404); só nome + offset (do `.cs`) são registrados.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 721 instr., 2.884 B, arestas, 113 calls | `census.json` + `movenext.bin` | `0677f868…` / `30f33902…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `eb985b00…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ac0e67a7…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`,
`AVATAR_WORLD_MASTER_PLAN.md`, `loading_fade_contract.json`) também não
estão presentes localmente (SHA não registrado no trecho da spec lido) e
não foram usados.

## Divergências encontradas

Nenhuma — não existe contrato anterior para esta máquina com que divergir.
A única correção de processo aplicada: as contagens de guardas (56 nulas,
3 de limite) e de chamadas por alvo foram **recontadas** a partir do censo
nesta rodada, seguindo a lição do piloto (não copiar prosa).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1/U2** — helpers `0x1b88980` (nulo) / `0x1b88988` (limite); efeito
  desconhecido (throw? retorno?).
- **U3** — scheduler Unity do yield nulo; sem duração medida.
- **U4** — 35 alvos gerenciados sem identidade (metadata 404); inclui o
  predicado por item, os tweens, a chamada de conclusão e os callbacks
  (incremento de `finishCounter` não provado).
- **U5** — regiões de exceção / corpos completos (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (contagens recontadas).
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido, nenhuma afirmação de cancelamento.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes; sem vaddr,
  token ou SHA de janela.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — literais float (`0xb2f000+0xe24`, `0xb2f000+0xd3c`) não lidos;
  incremento do contador pelos callbacks não provado.
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada do yield nulo, parada e destruição do host vivem fora deste
  recorte. Além disso, a certificação final depende de T024/T025 (U9) e da
  resolução dos 35 alvos gerenciados (U4).
- Os dois yields retornam `Current=null`: se o contador nunca alcançar o
  tamanho da lista, o `MoveNext` rende nulo para sempre (até parada
  externa/destruição do host, U7). Não há limite temporal medido nesta
  máquina.

## Correção aplicada em 2026-12-11 (após o filho 020009f5)

Releitura do `census.json` revelou que os `metadata_targets` do censo
resolvem **29 dos 36 alvos não-helpers (44 sites)** — o contrato original
afirmava, errado, que nenhum alvo se resolvia ("35 alvos sem identidade").
Corrigido: U4 e `dependency_effects` reescritos com as identidades
resolvidas (token/mdi, ex.: `LeanTween.moveLocalY 0x1c78b40`,
`LTDescr.setEaseOutExpo 0x1d9182c`, `LevelButton.SetUnlockedState
0x1e48634`, `LevelTreasureHuntButton.UpdateButtonState 0x1ecc76c`,
`UnityEngine.Object.op_Equality 0x3ccb8d8`); restam sem resolução apenas
`0x24f1424`, `0x24f0964`, `0x2573e50`, `0x2881704`, `0x2cefee8`,
`0x2cf044c`, `0x2cf071c`. Notas de transição e `scope` ajustados no mesmo
sentido. `result.json` regenerado a partir do `child.json` corrigido e
revalidado (cruzamento inalterado: 721/721, 113/113, 98/98 +1 RET); os
`metadata_targets` já estavam no `result.json` desde a primeira entrega
(o `build_contract.py` os copia do censo) — só a prosa estava errada.
Nenhuma outra afirmação do contrato muda. As linhas anteriores destas
notas que dizem "sem identidade resolvida" ficam substituídas por esta
seção.
