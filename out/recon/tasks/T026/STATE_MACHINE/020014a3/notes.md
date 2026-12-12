# Notas — T026/STATE_MACHINE/020014a3 (filho 4/20 do sub-lote 8)

Máquina: `<EnterRampFromRampDropArea>d__61`, typedef 5281, token `0x020014a3`,
dono `PWC.Level.LevelSkateboardItemHandlerBase`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (12.933 bytes, SHA
     `68aac037bf352be4057e26de7034367e5e130636ca10b3dffa452eb99e684195`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (212 bytes, SHA
     `c9680ef24de82df89672b7421edbc9883ae8a2858d0e60425f3f1fc4e0f48c8c`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (12.098 bytes, SHA
     `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d`) —
     mesmo arquivo dos filhos 020014a1–020014a2 e 020014a4–020014a6.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `6826f93fa9e5e2e2632bc7e9f9cd9e170bf0a7bac6e2c7405fd44949ba8e6dd2`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `c5c09bfcdc5d3040e35f041e42d950ac7e55d9b4635fd51bf174c8a5c574b2dd`): **53/53 endereços alcançáveis, 7/7 calls, 7/7
   taken edges idênticos**. Janela `0x2253d64..0x2253e38`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Três estados (0, 1, 2): despacho `cmp #2` → estado 2, `cmp #1` →
     estado 1, resto → `false`.
   - Estado 0: `state=-1` antes de qualquer chamada; dispatch virtual
     `BLR` (`0x2253dac`, slot `[vtable,#0x208]`); `ExitFromRampDropAreaIfNeeded`;
     yield null (`Current=null`, write barrier, `state=1`, `return true`).
   - Estado 1: `state=-1`; factory `EnterRamp` (`0x2253df0`, filho irmão
     020014a2) com `position` (`+0x28`) e float em `0xb30110` — endereço
     **diferente** do `0xb2fdfc` usado pelos irmãos 02001495/020014a1 para a
     mesma factory; `StartCoroutine`; yield: `Current` = a Coroutine,
     `state=2`, `return true`.
   - Estado 2: `state=-1`, `return false` imediato.
   - Null de `<>4__this` (estado 0 e estado 1) → helper `0x1b88980`
     (`0x2253e34`, última instrução do window).
4. **Cpp2IL** — `LevelSkateboardItemHandlerBase.cs` (12.098 bytes, SHA
   `c641094f…`): classe `d__61` nas linhas 85–120 (4 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `position` Vector2
   `+0x28`); `get_Current` com `Length: 8` (linhas 95 e 101, só hint);
   factory `EnterRampFromRampDropArea(Vector2 position)` com
   `[IteratorStateMachine]` (linhas 341–342).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 53 instr., 212 B, arestas, 7 calls | `census.json` + `.bin` | `68aac037…` / `c9680ef2…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6826f93fa9e5e2e2632bc7e9f9cd9e170bf0a7bac6e2c7405fd44949ba8e6dd2` (capstone 5.0.7) |
| Cross-check 53/53, 7/7, 7/7 | `crosscheck.json` | `c5c09bfcdc5d3040e35f041e42d950ac7e55d9b4635fd51bf174c8a5c574b2dd` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c641094f…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente. Ressalva: o
float passado ao `EnterRamp` vem de `0xb30110`, endereço diferente do
`0xb2fdfc` dos irmãos — valor não medido em nenhum dos dois casos (U10).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (null de `<>4__this`, estados 0 e 1).
- **U3** — semântica do scheduler Unity (yield null, yield de Coroutine,
  StartCoroutine, parada, destruição do host).
- **U4** — alvo/efeitos do dispatch virtual `BLR 0x2253dac`.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos do helper de runtime (`0x1b88694` write barrier).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do literal float em `0xb30110` (argumento do EnterRamp).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera aninhada, parada e destruição do host vivem fora deste recorte.
- Cross-check digno de nota: este MoveNext é chamado (como factory) pelo
  filho 020014a5 estado 0, e chama a factory `EnterRamp` (filho 020014a2)
  no estado 1 — a revisão pode querer conferir os três contratos juntos.
