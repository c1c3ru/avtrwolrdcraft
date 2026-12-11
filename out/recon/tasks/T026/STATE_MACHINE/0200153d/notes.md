# Notas — T026/STATE_MACHINE/0200153d (filho 10/20 do sub-lote 8)

Máquina: `<Move>d__38`, typedef 5435, token `0x0200153d`,
dono `PWC.Level.LevelConveyorDropArea`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (35.129 bytes, SHA
     `046aeed8d824c11cf2cd6470ed1dc712c884653a8c62f59298cec9a494c15ba5`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (664 bytes, SHA
     `f621cf5a5916e41a8730102caa67a5029c5363e84a6574edaa0be5002b29cfb4`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.631 bytes, SHA
     `252956acfaae040fa5c4077f25d94132ad19693821005d46e3cd76ebb539e224`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `1f8dfbdbaabfc056970e39f4473e8e7687b211cd8f717102dfbf1e4511bc18b0`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `38e2c4e240705f82f40974e253268baa164e9b04465fa63f86a0d7db4b3e3836`): **166/166 endereços alcançáveis, 17/17 calls,
   20/20 taken edges idênticos**. Janela `0x227bffc..0x227c294`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Todo yield é `Current=null` (sem `StartCoroutine`, sem
     `WaitForSeconds`).
   - Estado 0: `state=-1`; dispatch virtual `BLR` (slot `+0x1c8`) sobre o
     objeto de classe-base em `[<>4__this,#0x30]` com out-param em
     `sp+0x50`; guarda o `Bounds` (24 bytes) em `<areaBounds>5__2`
     (`+0x28`/`+0x38`); yield null, `state=1`.
   - Estado 1: `state=-1`; `Time.get_deltaTime`; `_currentOffset -=
     _movementDirection * _movementSpeed * deltaTime` (vetor 2-lane
     medido); `UpdateTextureOffset`; loop sobre `_movingItems` do índice
     `Length-1` até `1` (o índice 0 nunca é processado): por item,
     `ShouldMoveRenderer` decide mover (get_transform → get_localPosition
     → `+= (s8, s9, 0)` → set_localPosition) ou parar (helpers genéricos +
     `Invoke` do delegate `OnItemStopMovingAction`); yield null,
     `state=1` (self-loop por frame).
   - Conclusão só quando `_movingItems` esvazia (`Length < 1`) E
     `_tileMovementType == 0` (`WhenObjectsMoving`) — aí `StopMovement` e
     `return false`. Se o tipo for diferente de 0, a lista vazia dá yield
     null de novo (a máquina fica esperando).
   - Nulls → helper `0x1b88980` (`0x227c254`).
4. **Cpp2IL** — `LevelConveyorDropArea.cs` (4.631 bytes, SHA `252956ac…`):
   classe `d__38` nas linhas 6–42 (4 campos: `<>1__state` `+0x10`,
   `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<areaBounds>5__2`
   `Bounds` `+0x28`); `get_Current` com `Length: 8` (linhas 15 e 21, só
   hint); factory `Move()` com `[IteratorStateMachine]` (linhas 126–127).
   Campos do dono nomeados no mesmo arquivo: `_movementDirection` `+0xe8`,
   `_movementSpeed` `+0xf0`, `_tileMovementType` `+0xf4`, `_currentOffset`
   `+0x108`, `_baseMovementVector` `+0x120`, `_movingItems` `+0x128`,
   `OnItemStopMovingAction` `+0x140`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 166 instr., 664 B, arestas, 17 calls | `census.json` + `.bin` | `046aeed8…` / `f621cf5a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `1f8dfbdbaabfc056970e39f4473e8e7687b211cd8f717102dfbf1e4511bc18b0` (capstone 5.0.7) |
| Cross-check 166/166, 17/17, 20/20 | `crosscheck.json` | `38e2c4e240705f82f40974e253268baa164e9b04465fa63f86a0d7db4b3e3836` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `252956ac…` |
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
- **U2** — nome/tipo do campo de classe-base (`<>4__this+0x30`, objeto do
  `BLR` do estado 0): só offset medido.
- **U3** — semântica do scheduler Unity (yield null por frame, parada,
  destruição do host).
- **U4** — alvos/efeitos dos 2 dispatches `BLR` (slot `+0x1c8` do estado 0;
  `Invoke` do delegate `OnItemStopMovingAction`).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valores de `_movementSpeed`, `_movementDirection`,
  `_baseMovementVector` em runtime (campos, não literais).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helpers genéricos `0x2cf044c` / `0x2cf1f90` (provável acesso /
  remoção em `List<T>`, não provado; `0x2cf1f90` pode mutar a lista).
- **U13** — forma de chamada de `ShouldMoveRenderer` (x0 = elemento, não
  o dono; `Vector2` dividido em v0/v1) — mapeamento de parâmetros não
  certificado.
- **U14** — escalar de movimento é a lane 3 do q0 salvo de
  `get_deltaTime` (bytes re-verificados: `fmul s8, s3, s0` /
  `fmul s9, s3, s1`); se a lane 3 é deltaTime, zero ou lixo, não foi
  medido — o movimento por frame não é certificado como escalado por
  deltaTime.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  movimento por frame, parada e destruição do host vivem fora deste
  recorte.
- Três pontos merecem atenção do revisor: (1) a lane s3 do escalar de
  movimento (U14) — verificar contra o wrapper do icall de
  `get_deltaTime` ou o fonte; (2) a forma de chamada de
  `ShouldMoveRenderer` (U13); (3) o índice 0 de `_movingItems` nunca é
  processado pelo loop (índices `Length-1..1`) — verificar se é intencional.
