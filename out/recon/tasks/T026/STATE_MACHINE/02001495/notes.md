# Notas — T026/STATE_MACHINE/02001495 (filho 1/20 do sub-lote 8)

Máquina: `<UpdateTransformByRampSlope>d__20`, typedef 5267, token `0x02001495`,
dono `PWC.Level.LevelDragActionSkateboardItemHandlerBase`. Base: main HEAD
`9491571f`, tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (32.764 bytes, SHA
     `82bcad839946c38682a4f2ae2654c052925423c281397ae7599f8a90888ae4cd`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (568 bytes, SHA
     `8b29cf39e30862c7d78c33b996a9da4f247376ea409d177847ae8807a47252ab`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (3.028 bytes, SHA
     `f745204569ce3e228cac5eee421d7cccdf564f3e57eec445de270c0f6f78de48`).
2. **Desassembly independente de MoveNext** — o `.bin` foi desmontado nesta
   rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip —
   não é código do repo; o `objdump` do sistema não suporta aarch64).
   Resultado salvo em `move-next.asm.txt` (SHA
   `66520e3667c7aa8b60638ac8b7d8ea9cc4160921be985b2fbee2fcbb7c6363d6`).
   Cruzamento com o censo (ver `crosscheck.json`, SHA
   `3b19b1280d7c02a20cb25d4ad3754a240991f8cd58dd271ca67695a714154acb`):
   **142/142 endereços alcançáveis, 14/14 calls, 28/28 taken edges
   idênticos** ao `flow-census/02001495.json`. Janela
   `0x224f408..0x224f640`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x224f420`, `cmp #1`, `b.eq 0x224f480`
     (estado 1), `cbnz -> 0x224f624` (qualquer outro estado → `false`).
   - Estado 0 (`0x224f43c`): `state=-1` em `0x224f440` **antes** de qualquer
     null-check ou chamada; cadeia de nulls (`<>4__this`, `_skateboardHandler`
     `+0xb8`, `[handler,#0x58]`) → helper `0x1b88980` (`0x224f63c`); seletor
     em `[..,#0x64]`: 3→w1=7, 1→w1=2, outro→w1=3; dispatch virtual por `BLR`
     em `0x224f4bc` (slot `[x8,#0x198]`); `GetPointerPositionForDrag`
     (`0x224f4d0`); factory `EnterRamp` (`0x224f4e4`, filho irmão 020014a2
     deste sub-lote) com float em `0xb2fdfc`; `StartCoroutine`
     (`0x224f4f4`); cai no corpo compartilhado na mesma invocação.
   - Estado 1 (`0x224f480`): `state=-1` em `0x224f484`; `<>4__this` nulo →
     helper; senão corpo compartilhado.
   - Corpo compartilhado (`0x224f4f8`): flag bool em `[handler,#0x50]` —
     falsa → `return false` (término, T5); verdadeira →
     `GetPointerPositionForDrag`, `GetAngleAndClosestPointOfRamp` (escreve o
     ângulo local `[sp,#0xc]` e `_closestPosition` `+0xc8`), rotação só se
     `[..,#0x64]==1` (ângulo × float em `0xb2fe20` via
     `Internal_FromEulerRad`/`set_rotation`), posição sempre
     (`_closestPosition + staticDir × [handler,#0x40]`, `set_position`),
     yield: `Current=null` (`0x224f604`), write barrier (`0x224f610`),
     `state=1` (`0x224f618`), `return true`.
   - Todos os `cbz` do window convergem para `0x224f63c` (`BL 0x1b88980`,
     última instrução do window; semântica desconhecida, U1).
4. **Cpp2IL** — `LevelDragActionSkateboardItemHandlerBase.cs` (3.028 bytes,
   SHA `f7452045…`): classe `d__20` nas linhas 6–38 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current`
   com `Length: 8` (linhas 15 e 21, só hint de tamanho); factory
   `UpdateTransformByRampSlope` com `[IteratorStateMachine]` (linhas 90–91);
   campos do dono `_skateboardHandler +0xb8`, `_skateboardTransformUpdateCoroutine +0xc0`,
   `_closestPosition +0xc8` — confirmam os acessos do desassembly.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar (diferente do piloto). O censo foi reconciliado
   instrução por instrução contra o desassembly independente; offsets Cpp2IL
   == acessos do desassembly. Factory/ctor/Dispose/Current/Reset são
   registrados como **não medidos** (só assinaturas no `.cs`), não assumidos
   a partir do piloto — em particular, o Dispose de um único `RET` do piloto
   **não** é evidência para esta máquina.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 142 instr., 568 B, arestas, 14 calls | `census.json` + `.bin` | `82bcad83…` / `8b29cf39…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `66520e36…` (capstone 5.0.7) |
| Cross-check 142/142, 14/14, 28/28 | `crosscheck.json` | `3b19b128…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f7452045…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b886e8/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente. Duas
armadilhas evitadas e registradas no contrato:
- O `file_offset` de `Internal_FromEulerRad` no censo é `0x3cbcc68`
  (delta 0x4000 do vaddr), não `vaddr−0x40000` — file offsets foram copiados
  do metadado do censo, nunca calculados à mão. (O `file_offset` de MoveNext,
  `0x220f408`, foi derivado como `vaddr−0x40000`, delta confirmado pelos
  próprios campos `file_offset` do censo para alvos em Assembly-CSharp.dll.)
- O float em `0xb2fdfc` é o **mesmo endereço** do literal 0.1f medido no
  piloto, mas o valor **não foi relido nesta rodada** (libil2cpp.so ausente)
  — registrado como medição prévia, não como fato desta rodada (U10). O
  float em `0xb2fe20` não tem nenhuma medição prévia (U10).

**Fix-up 2026-12-11 (revisão independente, `review_sub-batch-8.json`):** a
revisão encontrou 3 registros de alvo de call com token/mdi sem
proveniência, que contradiziam o `metadata_targets` do censo para o mesmo
vaddr/file_offset/nome — `Internal_FromEulerRad` (`0x0600067e`/86748, pc 3),
`set_rotation` (`0x060008d7`/87235) e `set_position` (`0x060008d1`/87229).
Os 3 foram corrigidos para o censo verbatim (`0x0600058b`/86499, pc 1;
`0x06000883`/87259, pc 1; `0x06000876`/87246, pc 1). A tensão
registrador-vs-pc do `Internal_FromEulerRad` é real e foi re-medida no
fix-up (capstone 5.0.7 sobre o `.bin`: `mov x0,xzr` em `0x224f56c`,
`fmul s2,s0,s1` em `0x224f570`, `fmov s0,wzr` em `0x224f574`,
`fmov s1,wzr` em `0x224f578` — 3 registradores float + x0=0 contra pc=1
do censo) e registrada como anomalia **U12**, no mesmo padrão do
`GetAngleAndClosestPointOfRamp` — censo verbatim + tensão sinalizada, sem
substituir identificadores. Após o fix-up, `divergences: []` volta a ser
verdadeiro: todo o `calls[]` confere com o censo (token/mdi/pc/vaddr/
file_offset).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (todos os null-checks). Mesmo endereço do
  piloto, fora da faixa gerenciada; é a última instrução do window.
- **U2** — nomes/tipos dos campos de classes-base acessados (`<>4__this+0x30`,
  `handler+0x38/+0x40/+0x50/+0x58`, `[..]+0x64`): só offsets medidos.
- **U3** — semântica do scheduler Unity (yield null, StartCoroutine,
  parada, destruição do host).
- **U4** — alvo/efeitos do dispatch virtual `BLR 0x224f4bc` e significado do
  seletor w1 (7/2/3).
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b88694`, `0x1b886e8`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido — não se sabe se cancela).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados nesta
  rodada. A certificação final depende deles.
- **U10** — valores dos literais float em `0xb2fdfc` (citado do piloto) e
  `0xb2fe20` (sem medição).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — tensão registrador-vs-pc de `Internal_FromEulerRad`
  (`0x224f57c`): censo pc=1 contra 3 registradores float preparados
  (s0=0, s1=0, s2=ângulo×mult) + x0=0. Metadado copiado verbatim do censo;
  a tensão é anomalia, não divergência (fix-up 2026-12-11).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada (desassembly, tabela T0–T9,
  scheduler_boundary, unknowns) **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte. Além
  disso, a certificação final depende de T024/T025 (U9).
- Cross-check digno de nota: este MoveNext chama a factory `EnterRamp`
  (filho 020014a2, mesmo sub-lote) — a revisão pode querer conferir os dois
  contratos juntos.
