# Notas — T026/STATE_MACHINE/02000fbb (filho 7/20 do sub-lote 7)

Máquina: `<Timer>d__34`, typedef 4025, token `0x02000fbb`,
dono `PWC.LevelScreenRecording.ScreenRecordingManager`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (940 bytes,
   SHA `e37e9053e0e266594b588e4d824661c9dc9cc6a88f7bac063e14550bd9aa25de`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **235/235 endereços alcançáveis, 28/28 calls,
   20/20 taken edges idênticos** ao `flow-census/02000fbb.json` (SHA
   `55ebb6798d7afbbefbf778e7357b106030d8ad7c7b4aaada5e95bd07b6c8d141`).
   Janela `0x20ae700..0x20aeaac`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.eq` estado 1 (`0x20ae87c`), `cbnz` → `false`;
     estado 0 cai no setup.
   - Setup (estado 0): `elapsedTime = ElapsedTimeStatic` (+0x24);
     bar x = `min(elapsed/120, 1)*110 - 110` (120 = MAX_RECORDING_TIME,
     110/-110 = BAR_FILL_INITIAL_X_ANCHORED_POSITION; `fcsel` em
     `0x20ae7d8` força -110 quando elapsed/120 < 0 ou NaN);
     `LeanTween.value(gameObject(_barFill), x, 0.0f, 120-elapsed)` em
     `0x20ae82c` + `setOnUpdate` com delegate via helper `0x2881704`.
     **O setup NÃO dá yield**: `b 0x20ae884` cai no bloco por-frame no
     mesmo `MoveNext`.
   - Por-frame (estados 0 e 1): `elapsed += Time.get_deltaTime()`
     (`0x20ae88c`) e write-back em `ElapsedTimeStatic` (`0x20ae8ac`);
     minutos = `(int)(elapsed/60.0)` e segundos =
     `floor(rem(elapsed, 60.0))` (helper `0x3f93a40`, s1 = 60.0f =
     `0x42700000`), ambos boxeados (`0x1b88864` ×2) e passados a
     `String.Format` (`0x20ae9d0`, formato em GOT #0xd0, literal não
     recuperado); `_timer.text` via chamada virtual (`blr 0x20ae9ec`).
   - Limiares, após o texto: `elapsed >= 120` → `PreformEndOfRecordingActions()`
     (`0x20aea70`) e `false`; senão `elapsed >= 1.5` **e**
     `!_didCheckRecordingState` ([this,#0x49]) → flag=1, `AnimateUI(false, false)`
     (`0x20aea30`), `ResetParameters()` (`0x20aea3c`), invoke do Action
     estático em +0x18 se não-nulo (`blr 0x20aea5c`), e `false`; senão
     yield null, estado 1.
   - NaN em elapsed → `fcmp` desordenado: nunca termina, yields para
     sempre. +Inf → termina via `PreformEndOfRecordingActions` no frame.
3. **Cpp2IL** — `ScreenRecordingManager.cs` (9.550 bytes, SHA
   `6d095dab…`, verificado no `fetch_log.json`): classe `d__34` nas
   linhas 111–147 (4 campos: `<>1__state` 0x10, `<>2__current` 0x18,
   `<>4__this` 0x20, `<elapsedTime>5__2` 0x28); `get_Current` Length 8
   (linhas 121 e 127); `Timer()` com `[IteratorStateMachine]` nas linhas
   350–351; `_barFill` 0x28 (linha 246), `_timer` 0x30 (linha 248),
   `_didCheckRecordingState` 0x49 (linha 254); estáticos
   `OnCancelRecordingAction` +0x18 (linha 240) e `ElapsedTimeStatic`
   +0x24 (linha 242); constantes -110 (linha 231) e 120 (linha 233).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 235 instr., 940 B, arestas, 28 calls | `flow-census/02000fbb.json` + `.bin` | `55ebb679…` / `e37e9053…` |
| Desassembly MoveNext (esta rodada) | `02000fbb/move-next.asm.txt` | ver `fetch_log.json` |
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
(`get_gameObject`, `LeanTween.value`, `setOnUpdate`, `get_deltaTime`,
`String.Format`, `AnimateUI`, `ResetParameters`,
`PreformEndOfRecordingActions`) vêm dos `metadata_targets` do próprio censo
desta rodada. A leitura "minutos:segundos" é a interpretação consistente
com os dois ints boxeados + `_timer.text`; o literal do formato não foi
recuperado (U11) e não é afirmado como medido.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (três sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (formato, delegate, tipo de box, estáticos).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `LeanTween.value` / `setOnUpdate`.
- **U11** — literal do formato de `String.Format`.
- **U12** — helpers `0x3f93a40` / `0x2881704` / `0x1b88970`.
- **U13** — semântica de `AnimateUI` / `ResetParameters` /
  `PreformEndOfRecordingActions` / `OnCancelRecordingAction`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext
(incluindo os estáticos +0x18/+0x24 e o campo `_didCheckRecordingState`
+0x49).

## Ressalvas para a revisão

- A função `Timer` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O caminho de 1.5s é one-shot por construção (flag medida), mas o que
  `AnimateUI`/`ResetParameters`/o Action fazem é desconhecido (U13).
