# Notas — T026/STATE_MACHINE/020016b3 (filho 18/20 do sub-lote 8)

Máquina: `<UpdatePart>d__8`, typedef 5809, token `0x020016b3`,
dono `PWC.Level.LevelJigglePartItemHandler`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (26.216 bytes, SHA
     `1b970c4c85e0ac68462f0f14fecd21fc36eb7511d72972828a2c589d1c4d96bd`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (476 bytes, SHA
     `4419cec57720177ad5c236f4e0f6c5682705af65b28c84013f5cd747ba985629`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (1.990 bytes, SHA
     `3f089ae98e6fce37a3e2e0057d0a9ba4f405145c95abf41e8678b86972218fec`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `26a451517ffa3ef0677d68184ea98876757e5a040eef8f5c373e6d68f0d7d23c`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `61475c5a2e2596972c1072e335a692a50d2c51c3538c8316ddef03bf975ec068`): **119/119 endereços alcançáveis, 12/12 calls,
   14/14 taken edges idênticos**. Janela `0x22e1094..0x22e1270`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Dois estados válidos (0, 1) com **um corpo compartilhado** e **sem
     guard de entrada**: a entrada vai direto ao despacho; os dois
     lazy-inits vivem no meio da função (estado 0 e corpo).
   - Estado 0: `state=-1`; inicializa `<lastPosition>5__2`,
     `<displacedPartPosition>5__3` e `<velocity>5__4` (os três `Vector2`
     da máquina) e cai no corpo **na mesma chamada**.
   - Corpo (mola/amortecedor 2D, por frame): deslocamento no plano XZ =
     `<lastPosition> - (current.x, current.z)`; se `|deslocamento|^2` >
     literal em `0xb2fd9c`, o deslocamento é normalizado e fixado em
     magnitude **0.022** (padrão `0x3cb43958` decodificado do stream de
     instruções); `velocity += deslocamento * deltaTime`;
     `velocity = (velocity - (displaced - deslocamento*dt)*dt) *
     (1 - deltaTime)`; nova posição = `displaced + velocity`;
     `set_localPosition(_part, nova posição, z = 0)`; yield `null`,
     `state=1`.
   - Não há caminho de conclusão a partir dos estados 0 ou 1 — a máquina
     balança a cada frame para sempre (só para por StopCoroutine/
     destruição do host, fora deste recorte, U7).
   - `deltaTime` usa o lane normal (`s0`) — **diferente** da anomalia de
     lane 3 do irmão `0200153d`.
   - Nulls → helper `0x1b88980` (`0x22e126c`, última instrução).
4. **Cpp2IL** — `LevelJigglePartItemHandler.cs` (1.990 bytes, SHA
   `3f089ae9…`): classe `d__8` nas linhas 7–45 (6 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`,
   `<lastPosition>5__2` `+0x28`, `<displacedPartPosition>5__3` `+0x30`,
   `<velocity>5__4` `+0x38`); `get_Current` com `Length: 8` (linhas 19
   e 25, só hint); factory `UpdatePart()` com `[IteratorStateMachine]`
   (linhas 66–67). Campos do dono: `_part` `+0x20`,
   `_startingPartPosition` `+0x30`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 119 instr., 476 B, arestas, 12 calls | `census.json` + `.bin` | `1b970c4c…` / `4419cec5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `26a451517ffa3ef0677d68184ea98876757e5a040eef8f5c373e6d68f0d7d23c` (capstone 5.0.7) |
| Cross-check 119/119, 12/12, 14/14 | `crosscheck.json` | `61475c5a2e2596972c1072e335a692a50d2c51c3538c8316ddef03bf975ec068` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `3f089ae9…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

**Fix-up 2026-12-11 (revisão independente, `review_sub-batch-8.json`):**
`Transform.get_localPosition` em `0x22e10f0` trazia `parameter_count` 1
contra 0 do `metadata_targets` do censo (token/mdi/vaddr/file_offset já
conferiam). Corrigido para pc 0 — o x1=0 é o argumento oculto
method-pointer do IL2CPP, não um parâmetro declarado, a mesma convenção
que este contrato já usa para `get_transform` e `get_position` (pc=0)
com o setup idêntico `(x0=…, x1=0)`, re-medido no fix-up (capstone 5.0.7
sobre o `.bin`: `mov x1,xzr` em `0x22e10ec`, `bl #0x3cd3ba4` em
`0x22e10f0`). Após o fix-up, `divergences: []` volta a ser verdadeiro:
todo o `calls[]` confere com o censo (token/mdi/pc/vaddr/file_offset).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U14)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — nome e valor do `Vector2` estático que inicializa
  `<velocity>5__4`; campos do dono nomeados no `.cs`.
- **U3** — semântica do scheduler Unity (yield null por frame, parada,
  destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×2 inline,
  `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido). Relevante aqui: a máquina nunca completa sozinha.
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do literal float em `0xb2fd9c` (limiar do clamp);
  magnitude do clamp **0.022** é medida (padrão `0x3cb43958`).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b8885c` (quarto filho do sub-lote a usá-lo).
- **U14** — deslocamento espúrio `(0, y - z)` no primeiro frame
  (estado 0 grava `(x, y)` mas o corpo lê `(x, z)`); `d2 =
  _startingPartPosition` carregado e nunca usado (dead load).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: o primeiro frame calcula um deslocamento
  `(0, y - z)` — se `y != z`, o primeiro passo da mola recebe um impulso
  espúrio. A revisão deve confirmar se isso é quirk do fonte (U14) e
  não assumir que o deslocamento é sempre o plano XZ.
