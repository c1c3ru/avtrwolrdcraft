# Notas — T026/STATE_MACHINE/02000fba (filho 6/20 do sub-lote 7)

Máquina: `<PreviewControllerCoroutine>d__41`, typedef 4024, token `0x02000fba`,
dono `PWC.LevelScreenRecording.ScreenRecordingManager`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (276 bytes,
   SHA `8bb4d8742e7bfa8755ffa3ec2a6a9c1c94509b82b7f5907adf8bac9cfb7a5eb2`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **69/69 endereços alcançáveis, 9/9 calls,
   9/9 taken edges idênticos** ao `flow-census/02000fba.json` (SHA
   `614ac67b72373c14e565d564de71de83c228cb80fae95a9a4753df1c0e7d5286`).
   Janela `0x20ae578..0x20ae68c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho: `cmp #2`, `b.eq` estado 2 (`0x20ae604`), `cmp #1`, `b.eq`
     estado 1 (`0x20ae634`), `cbnz` → `false` (outros estados).
   - Estado 0: `timer = 0.0f`, `state=-1`, e cai no caminho compartilhado:
     `timer += Time.get_deltaTime()` (`0x20ae644`, metadados do censo:
     `UnityEngine.Time.get_deltaTime`, token `0x06000819`, mdi 87153);
     `fcmp` com 5.0f; abaixo → yield null, estado 1; >= 5.0 → `false`.
     O primeiro `MoveNext` acumula um frame de deltaTime antes do
     primeiro yield.
   - Estado 2: `state=-1`, guarda lazy (`0x1b8885c`) e
     `PWCUtils.SetGameSoundMute(false)` em `0x20ae62c` (metadados do
     censo: token `0x0600582a`, mdi 22569), depois `false`.
   - NaN em deltaTime → `timer` vira NaN e o `fcmp` desordenado nunca
     toma `b.ge`: yields para sempre. +Inf → termina no frame.
3. **Cpp2IL** — `ScreenRecordingManager.cs` (9.550 bytes, SHA
   `6d095dab…`, verificado no `fetch_log.json`): classe `d__41` nas
   linhas 73–108 com **apenas 3 campos** (`<>1__state` 0x10,
   `<>2__current` 0x18, `<timer>5__2` 0x20) — **não existe `<>4__this`**
   nesta máquina; `get_Current` Length 8 (linhas 82 e 88);
   `PreviewControllerCoroutine()` com `[IteratorStateMachine]` nas
   linhas 325–326.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 69 instr., 276 B, arestas, 9 calls | `flow-census/02000fba.json` + `.bin` | `614ac67b…` / `8bb4d874…` |
| Desassembly MoveNext (esta rodada) | `02000fba/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/LevelScreenRecording/ScreenRecordingManager.cs` | `6d095dab…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks_rev1919.json` (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 7 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`; mais os 4 `input_refs` da fila, também
ausentes localmente e não usados.

## O que NÃO foi reaproveitado

Não existe contrato anterior para este filho. Primeiro contrato temporal da
máquina, construído nesta rodada. Os nomes dos callees gerenciados
(`get_deltaTime`, `SetGameSoundMute`) vêm dos `metadata_targets` do próprio
censo desta rodada, não de inferência.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (não chamado nesta janela).
- **U2** — helper `0x1b8885c` (guarda de `PWCUtils`, `0x20ae620`).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (só guards de init; nenhum objeto resolvido).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `SetGameSoundMute`.
- **U11** — como o estado 2 é alcançado (sem transição de entrada medida).

## Divergências encontradas

**Estado 2 sem transição de entrada.** Nenhum store no desassembly escreve
o valor 2 em `<>1__state` (só -1 e 1). O código de estado 2
(`SetGameSoundMute(false)`) está medido como código, mas sua alcançabilidade
é desconhecida — pode ser código morto neste recorte ou alcançável por um
caminho fora da janela medida. O contrato registra o comportamento do estado
2 sem afirmar que ele é alcançável.

## Ressalvas para a revisão

- A função `PreviewControllerCoroutine` sozinha **não** certifica a
  coroutine; o done depende de revisão independente e de T024/T025 (U7).
- Esta máquina não tem `<>4__this`: não há dono a dereferenciar em
  `MoveNext` e não existe caminho de null-this na janela.
