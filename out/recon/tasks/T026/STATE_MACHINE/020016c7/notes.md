# Notas — T026/STATE_MACHINE/020016c7 (filho 19/20 do sub-lote 8)

Máquina: `<PlaySoundWithIntervals>d__13`, typedef 5829, token `0x020016c7`,
dono `PWC.Level.LevelSoundOnDragItemHandler`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (24.955 bytes, SHA
     `8f30347c404be9f8cbe83d6ba06d532d34d15a88ac5739955f0b192b20e8cefd`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (448 bytes, SHA
     `eef4b574cb97769ad5a0150945c75873834c8817ce4219b5df575b1acfc93c09`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.217 bytes, SHA
     `7894fc2123ce65275fc3e3bc9c71345746ee054cf2a8db62ce2c161e21980060`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `c7c208d1578dfcc0c035f171719541683d32c377c4ce2a5ef759ddaa6cc6e01a`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `84b244cbb468ad10a390d30f160e3949bd04ba8f03d6cb11cbe64d0c96197f30`): **112/112 endereços alcançáveis, 15/15 calls,
   15/15 taken edges idênticos**. Janela `0x22e7f18..0x22e80d8`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Três estados (0, 1, 2): despacho `cmp #2` → estado 2, `cmp #1` →
     estado 1, resto (exceto 0) → `false`. Sem dispatch virtual (`BLR`)
     e sem `StartCoroutine`.
   - Estado 0: `state=-1`; `WaitForSeconds(_firstInterval)` → yield,
     `state=1`.
   - Estado 1: `state=-1`; aloca `WaitForSeconds(_interval)` e o guarda
     em `<wait>5__2` (`+0x28` — **não** em `Current` ainda); toca o som;
     yield do `<wait>5__2` guardado, `state=2`.
   - Estado 2: `state=-1`; retoca o som e **re-yielda o mesmo**
     `<wait>5__2` (alocado uma só vez), `state=2` — loop infinito.
   - O som vai pelo `GameSoundPlayer` do dono quando ele existe
     (`op_Inequality`), senão pelo singleton `SoundManager` (mesmo
     padrão do irmão `02001622`).
   - Nulls → helper `0x1b88980` (`0x22e80d4`, última instrução).
4. **Cpp2IL** — `LevelSoundOnDragItemHandler.cs` (2.217 bytes, SHA
   `7894fc21…`): classe `d__13` nas linhas 6–42 (4 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<wait>5__2`
   `+0x28`); `get_Current` com `Length: 8` (linhas 15 e 21, só hint);
   factory `PlaySoundWithIntervals()` com `[IteratorStateMachine]`
   (linhas 69–70). Campos do dono usados, todos nomeados: `_soundPlayer`
   `+0x20`, `_soundName` `+0x28`, `_interval` `+0x34`, `_firstInterval`
   `+0x38`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 112 instr., 448 B, arestas, 15 calls | `census.json` + `.bin` | `8f30347c…` / `eef4b574…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c7c208d1578dfcc0c035f171719541683d32c377c4ce2a5ef759ddaa6cc6e01a` (capstone 5.0.7) |
| Cross-check 112/112, 15/15, 15/15 | `crosscheck.json` | `84b244cbb468ad10a390d30f160e3949bd04ba8f03d6cb11cbe64d0c96197f30` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `7894fc21…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U14)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — nome do campo estático do singleton `SoundManager`
  (`[type, #0xb8]`); campos do dono nomeados no `.cs`.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×3, `0x1b88694`
  ×3, `0x1b88970` ×2).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido). Relevante aqui: a máquina nunca completa sozinha.
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b8885c` (quinto filho do sub-lote a usá-lo);
  mapeamentos de parâmetros de `GameSoundPlayer.Play` (4 regs / 3 params)
  e `SoundManager.Play` (8 regs / 7 params).
- **U14** — o campo `_loop` (`+0x30`) nunca é lido nesta janela: o loop
  é incondicional aqui.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: o mesmo objeto `WaitForSeconds` é re-yieldado a
  cada intervalo — a alocação acontece uma só vez (estado 1). E o `_loop`
  do dono não é consultado: o estado 2 repete para sempre.
