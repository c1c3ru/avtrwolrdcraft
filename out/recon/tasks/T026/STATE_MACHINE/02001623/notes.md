# Notas — T026/STATE_MACHINE/02001623 (filho 14/20 do sub-lote 8)

Máquina: `<ToggleSprites>d__23`, typedef 5665, token `0x02001623`,
dono `PWC.Level.LevelToggleableSpriteOverTime`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (11.126 bytes, SHA
     `43db589af9e662953e9083fb18c67e6b5d94d6dbdd81360209d9b114678325c4`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (196 bytes, SHA
     `ff44706d5360f040548afc27d69616a97865d2c08282e1e64e0f8f3f4b0fe8f3`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.312 bytes, SHA
     `10ab1cd746389a39a2e16055b500547f96f0d11ea6109c045539212bc8588403`) —
     mesmo arquivo do irmão `02001622`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `c87d64c79f3ff8e0a6fb6f807beef34b6944cbc1a3b49d6a9843fa8656274b10`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `f49a0484e5a4bcb71c0a544f277dfba457d93a24e4ef15adcba4046056d5f225`): **49/49 endereços alcançáveis, 4/4 calls,
   9/9 taken edges idênticos**. Janela `0x22c1e8c..0x22c1f50`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Dois estados (0, 1) com **um corpo compartilhado**: despacho `cmp #1`
     → estado 1, resto (exceto 0) → `false`. Sem dispatch virtual (`BLR`)
     e sem `StartCoroutine`.
   - Estado 0: `state=-1`, `<index>5__2 = 0`; estado 1: `state=-1` (índice
     preservado). Corpo: `set_sprite(_sprites[<index>5__2])`,
     `<index>5__2 = (<index>5__2 + 1) % Length` (`sdiv`/`msub` medidos),
     yield de `_timeBetweenToggling` (campo do dono, `WaitForSeconds`
     pré-existente — **nenhum `WaitForSeconds` é alocado aqui**),
     `state=1`.
   - Não há caminho de conclusão a partir dos estados 0 ou 1 — a máquina
     cicla os sprites para sempre (só para por StopCoroutine/destruição
     do host, fora deste recorte, U7).
   - **Sem lazy-init guard**: entrada é só `str`/`stp` + despacho — a
     menor janela do sub-lote (49 instruções, 4 calls).
   - Nulls → helper `0x1b88980` (`0x22c1f48`); índice >= Length →
     helper `0x1b88988` (`0x22c1f4c`, última instrução).
4. **Cpp2IL** — `LevelToggleableSpriteOverTime.cs` (4.312 bytes, SHA
   `10ab1cd7…`): classe `d__23` nas linhas 44–80 (4 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<index>5__2`
   `+0x28`); `get_Current` com `Length: 8` (linhas 54 e 60, só hint);
   factory `ToggleSprites()` com `[IteratorStateMachine]` (linhas
   147–148). Campos do dono usados, todos nomeados: `_spriteRenderer`
   `+0x20`, `_sprites` `+0x50`, `_timeBetweenToggling` `+0x60`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 49 instr., 196 B, arestas, 4 calls | `census.json` + `.bin` | `43db589a…` / `ff44706d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c87d64c79f3ff8e0a6fb6f807beef34b6944cbc1a3b49d6a9843fa8656274b10` (capstone 5.0.7) |
| Cross-check 49/49, 4/4, 9/9 | `crosscheck.json` | `f49a0484e5a4bcb71c0a544f277dfba457d93a24e4ef15adcba4046056d5f225` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `10ab1cd7…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para os campos usados (todos nomeados no `.cs`);
  setup do `_timeBetweenToggling` (duração, alocador) fora deste recorte.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b88694` apenas — sem
  lazy-init e sem alocação nesta janela).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido). Relevante aqui: a máquina nunca completa sozinha.
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido (o irmão `02001622`
  provavelmente a inicia por nome — U13 dele).
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b88988` (índice >= Length).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: o `Current` aqui é o campo `_timeBetweenToggling`
  do dono — **não** um `WaitForSeconds` alocado no `MoveNext`. A duração
  da espera vive no dono, fora desta janela.
