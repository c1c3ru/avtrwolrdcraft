# Notas — T026/STATE_MACHINE/020014a4 (filho 5/20 do sub-lote 8)

Máquina: `<RailRouteCoroutine>d__67`, typedef 5282, token `0x020014a4`,
dono `PWC.Level.LevelSkateboardItemHandlerBase`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (16.781 bytes, SHA
     `033b05c95d9b5ffc0cfa46ccfe4771fb242ff8d0c99246815a2bb796d4e072f7`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (264 bytes, SHA
     `90736ca3f92f682874f43e69a6cf5dc23c55c4f196bbcd61c37ccf6d7356b78e`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (12.098 bytes, SHA
     `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d`) —
     mesmo arquivo dos filhos 020014a1–020014a3 e 020014a5–020014a6.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `105f6c51610bbd0f55bc91704b684e404baf871932430715624af1c70cf166ff`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `9efa9dff52dd0300677873b8e8432da8e405cbf6a3e0f2ea6b2b97f1dc234215`): **66/66 endereços alcançáveis, 9/9 calls,
   10/10 taken edges idênticos**. Janela `0x2253e84..0x2253f8c`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Três estados (0, 1, 2): despacho `cmp #2` → estado 2, `cmp #1` →
     estado 1, resto → `false`.
   - Estado 0: `state=-1` antes de qualquer chamada; `get_transform`,
     `get_position`; factory `EnterRailFromRailDropArea` (`0x2253ed8`, filho
     irmão 020014a1) com a posição; `StartCoroutine`; yield: `Current` = a
     Coroutine, `state=1`, `return true`.
   - Estado 1: `state=-1`; seletor em `[..,#0x64]`: 2→w1=3, outro→w1=7
     (`csel` em `0x2253f40`); dispatch virtual `BLR` (`0x2253f44`, slot
     `[x9,#0x198]`, w2=1); factory `Slide` (`0x2253f4c`, filho irmão
     020014a6); `StartCoroutine`; yield: `Current` = a Coroutine,
     `state=2`, `return true`.
   - Estado 2: `state=-1`, `return false` imediato.
   - Detalhe estrutural: os dois caminhos de yield compartilham o write
     barrier (`0x2253f70`) e o store de estado (`0x2253f78`); o próximo
     estado viaja em w20 (1, 2 ou -1 no estado 2).
   - Nulls (`<>4__this`, transform, `[<>4__this,#0x58]`,
     `[<>4__this,#0x38]`) → helper `0x1b88980` (`0x2253f88`, última
     instrução do window).
4. **Cpp2IL** — `LevelSkateboardItemHandlerBase.cs` (12.098 bytes, SHA
   `c641094f…`): classe `d__67` nas linhas 124–158 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current` com
   `Length: 8` (linhas 133 e 139, só hint); factory `RailRouteCoroutine()`
   com `[IteratorStateMachine]` (linhas 396–397).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 66 instr., 264 B, arestas, 9 calls | `census.json` + `.bin` | `033b05c9…` / `90736ca3…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `105f6c51610bbd0f55bc91704b684e404baf871932430715624af1c70cf166ff` (capstone 5.0.7) |
| Cross-check 66/66, 9/9, 10/10 | `crosscheck.json` | `9efa9dff52dd0300677873b8e8432da8e405cbf6a3e0f2ea6b2b97f1dc234215` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c641094f…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — nomes/tipos dos campos de classes-base (`<>4__this+0x38/+0x58`,
  `[..]+0x64`): só offsets medidos.
- **U3** — semântica do scheduler Unity (yield de Coroutine, StartCoroutine,
  parada, destruição do host).
- **U4** — alvo/efeitos do dispatch virtual `BLR 0x2253f44` e significado do
  seletor w1 (3/7, w2=1).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos do helper de runtime (`0x1b88694` write barrier).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera aninhada, parada e destruição do host vivem fora deste recorte.
- Cross-check digno de nota: este MoveNext encadeia dois filhos irmãos —
  `EnterRailFromRailDropArea` (020014a1, estado 0) e `Slide` (020014a6,
  estado 1) — a revisão pode querer conferir os três contratos juntos.
