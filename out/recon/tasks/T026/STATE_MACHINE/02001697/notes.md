# Notas — T026/STATE_MACHINE/02001697 (filho 16/20 do sub-lote 8)

Máquina: `<Paint>d__12`, typedef 5781, token `0x02001697`,
dono `PWC.Level.LevelDragActionPaintItemHandler`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (24.608 bytes, SHA
     `8eb3f346e930bd0b0775d406c613d911b28a95b54caa6d4b873396df9eac2d6b`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (460 bytes, SHA
     `94a9e82a34026546cb98db2d5b95c352b7a6bce7c333c696c72494b9acfc3dc2`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.042 bytes, SHA
     `9005aaef711a939c70302237da82fe9aeb540c3306d88051cc7b3315d5ab3013`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `d29d53bca2f0da292fc20b177f7707a7f655a5ff572606c993792ad6492d02ce`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `d9040a73ab785dd178aac0c7204805ccb686336e29bac39e06a68e02dc6e801d`): **115/115 endereços alcançáveis, 13/13 calls,
   16/16 taken edges idênticos**. Janela `0x22d5e2c..0x22d5ff8`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Dois estados válidos (0, 1) com **um corpo compartilhado**: despacho
     `cmp #1; b.hi` → estado > 1 vai direto ao epílogo, que retorna
     `cset w0,lo` sobre o estado original (true sse estado < 2). Sem
     `StartCoroutine`; o único `BLR` é o dispatch de interface por alvo.
   - Corpo: posição do pincel — centro do `Bounds` de
     `_brushSpriteRenderer` quando ele existe (`op_Inequality`), senão
     `GetWorldPosition` do campo `+0x48` da classe base; depois, para cada
     elemento de `_currentTargets` (`List<ILevelPaintableTarget>`), busca
     da interface na tabela do tipo + `BLR` com a posição em `v0`/`v1`;
     yield `Current = null`, `state=1`.
   - Não há caminho de conclusão a partir dos estados 0 ou 1 — a máquina
     pinta a cada frame para sempre (só para por StopCoroutine/destruição
     do host, fora deste recorte, U7).
   - Helpers sem metadados no censo: `0x1b8885c` (mesmo endereço do irmão
     `020014a2`, outro site), `0x2cf044c` (mesmo do irmão `0200153d`),
     `0x1b7ba44` (interface não encontrada na tabela do elemento).
   - Nulls → helper `0x1b88980` (`0x22d5fb8`).
4. **Cpp2IL** — `LevelDragActionPaintItemHandler.cs` (2.042 bytes, SHA
   `9005aaef…`): classe `d__12` nas linhas 6–41 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current`
   com `Length: 8` (linhas 15 e 21, só hint); factory `Paint()` com
   `[IteratorStateMachine]` (linhas 65–66). Campos do dono usados:
   `_brushSpriteRenderer` `+0xB0`, `_currentTargets` `+0xB8`
   (`List<ILevelPaintableTarget>`); o campo `+0x48` é da classe base e
   não é nomeado neste `.cs`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 115 instr., 460 B, arestas, 13 calls | `census.json` + `.bin` | `8eb3f346…` / `94a9e82a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d29d53bca2f0da292fc20b177f7707a7f655a5ff572606c993792ad6492d02ce` (capstone 5.0.7) |
| Cross-check 115/115, 13/13, 16/16 | `crosscheck.json` | `d9040a73ab785dd178aac0c7204805ccb686336e29bac39e06a68e02dc6e801d` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `9005aaef…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — nome do campo `+0x48` da classe base e do campo estático
  `[type,#0xe0]`; campos do dono nomeados no `.cs`.
- **U3** — semântica do scheduler Unity (yield null por frame, parada,
  destruição do host).
- **U4** — n/a: sem dispatch virtual de método do dono nesta janela
  (o `BLR` é dispatch de interface, U13).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×4, `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido). Relevante aqui: a máquina nunca completa sozinha.
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helpers `0x1b8885c`, `0x2cf044c`, `0x1b7ba44` (sem metadados).
- **U13** — nome e lista de parâmetros do método de interface (`BLR`
  `0x22d5fa8`); o `z` da posição no caminho do `Bounds` não é carregado
  do struct.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: no caminho do `Bounds`, só `center.x`/`center.y`
  são carregados (`ldp s8, s9`); o `center.z` não é lido — a forma exata
  do argumento de posição do `BLR` precisa ser resolvida na revisão
  (U13), não assumida.
