# Notas — T026/STATE_MACHINE/020014a5 (filho 6/20 do sub-lote 8)

Máquina: `<RampRouteCoroutine>d__66`, typedef 5283, token `0x020014a5`,
dono `PWC.Level.LevelSkateboardItemHandlerBase`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (15.756 bytes, SHA
     `69037930f6056620e486e8af98e7e9bb236d5c5e3cb956b0a68733f4efe0f1fe`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (240 bytes, SHA
     `71adf636c5ee59e750df52e0f917928a50907d80227a3aec2d7b3f5375517376`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (12.098 bytes, SHA
     `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d`) —
     mesmo arquivo dos filhos 020014a1–020014a4 e 020014a6.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `7037a0321b0b3355b751359481d7055221aa3bddb68c2c477b669e177501d985`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `3821105b9025a52c8b36e1f36d5d4832401cf0053e60d1cace7cf5fba8a41a75`): **60/60 endereços alcançáveis, 9/9 calls,
   9/9 taken edges idênticos**. Janela `0x2253fd8..0x22540c8`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Três estados (0, 1, 2): despacho `cmp #2` → estado 2, `cmp #1` →
     estado 1, resto → `false`. Mesma forma do irmão 020014a4.
   - Estado 0: `state=-1` antes de qualquer chamada; `get_transform`,
     `get_position`; factory `EnterRampFromRampDropArea` (`0x225402c`, filho
     irmão 020014a3) com a posição; `StartCoroutine`; yield: `Current` = a
     Coroutine, `state=1`, `return true`.
   - Estado 1: `state=-1`; dispatch virtual `BLR` (`0x2254078`, slot
     `[x8,#0x198]`) com **w1=4 fixo** (sem leitura de seletor — diferente
     do irmão 020014a4, que lê `[..,#0x64]` para escolher 3/7); factory
     `Slide` (`0x2254080`, filho irmão 020014a6); `StartCoroutine`; yield:
     `Current` = a Coroutine, `state=2`, `return true`.
   - Estado 2: `state=-1`, `return false` imediato.
   - Detalhe estrutural: os dois caminhos de yield compartilham o write
     barrier (`0x22540a4`) e o store de estado (`0x22540b4`); o próximo
     estado viaja em w20 (1, 2 ou -1 no estado 2).
   - Nulls (`<>4__this`, transform, `[<>4__this,#0x38]`) → helper
     `0x1b88980` (`0x22540c4`, última instrução do window).
4. **Cpp2IL** — `LevelSkateboardItemHandlerBase.cs` (12.098 bytes, SHA
   `c641094f…`): classe `d__66` nas linhas 162–196 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current` com
   `Length: 8` (linhas 171 e 177, só hint); factory `RampRouteCoroutine()`
   com `[IteratorStateMachine]` (linhas 399–400).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 60 instr., 240 B, arestas, 9 calls | `census.json` + `.bin` | `69037930…` / `71adf636…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `7037a0321b0b3355b751359481d7055221aa3bddb68c2c477b669e177501d985` (capstone 5.0.7) |
| Cross-check 60/60, 9/9, 9/9 | `crosscheck.json` | `3821105b9025a52c8b36e1f36d5d4832401cf0053e60d1cace7cf5fba8a41a75` |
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
- **U2** — nome/tipo do campo de classe-base (`<>4__this+0x38`): só offset
  medido.
- **U3** — semântica do scheduler Unity (yield de Coroutine, StartCoroutine,
  parada, destruição do host).
- **U4** — alvo/efeitos do dispatch virtual `BLR 0x2254078` (w1=4 fixo).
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
  `EnterRampFromRampDropArea` (020014a3, estado 0) e `Slide` (020014a6,
  estado 1) — a revisão pode querer conferir os três contratos juntos. O
  contraste com o irmão 020014a4 (seletor 3/7 lido vs. w1=4 fixo aqui)
  também merece conferência.
