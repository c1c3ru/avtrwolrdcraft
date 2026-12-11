# Notas — T026/STATE_MACHINE/020007e5 (filho 2/20 do sub-lote 3)

Máquina: `<VerifyIfLeavingParking>d__130`, typedef 2019, token `0x020007e5`,
dono `Game.Level.LevelPlayerVehicle`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (880 bytes,
   SHA `a7da7f917c8804d4ee3beaa0e542b9a8d2c99e880b5c30987d1b0f32186adc72`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `0ec08e02e0a7ab8e46fbdc9c8795f9bec1d4a4a235ca1ea595885c7c12f73fa0`).
   Cruzamento com o censo: **220/220 endereços alcançáveis, 38/38 calls,
   25/25 taken edges idênticos** ao `census.json` (SHA
   `3c40559fbfd85385903ab1fe56691f9b88aabd0f1297c5f16e8ea61f2ec4e41b`).
   Janela `0x1e15c80..0x1e15ff0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x1e15d0c`, `cmp #1`, `b.eq 0x1e15db0`
     (estado 1), `cbnz -> 0x1e15fd0` (qualquer outro estado → `false`).
   - Estado 0 (`0x1e15d20`): `state=-1` em `0x1e15d24` **antes** de qualquer
     alocação/callback; display class `<>c__DisplayClass130_0` alocada,
     guardada em `+0x28`, `<>4__this` nela em `+0x18` (**ordem trocada**
     em relação à d__129, medida no .cs, não copiada);
     `WaitForSeconds(_parkingTime)` em `Current +0x18`; `state = 1`,
     `return true`. Único yield da máquina.
   - Estado 1 (`0x1e15db0`): `state=-1` em `0x1e15db4`; `parkingSpot` obtido
     pela chamada **não resolvida** `0x2cf044c` (`0x1e15df0`, mesmo endereço
     do filho 1), guardado em `+0x10` da display class; chamada virtual
     bool no `parkingSpot` (`BLR 0x1e15e20`, vtable `+0x1e8` — diferente do
     `+0x1d8` do filho 1, alvo desconhecido): bit0 = 0 → conclusão
     (só `_parkingCoroutine = null`, `return false` — **sem** escrever
     `_currentParkingSpotIndex`); bit0 = 1 → caminho de saída.
   - Caminho de saída: `_isParked = 0` (`0x1e15e28`, oposto ao `= 1` do
     filho 1); `PreLeaving(parkingSpot, <>4__this, x2=xzr)` (`0x1e15e44`,
     método de instância, `parameter_count` 1 no censo);
     `_currentParkingSpotIndex = -1`, `_parkingCoroutine = null`;
     posição do transform de `<>4__this` lida; `_yPosition` (`+0x1f0`)
     lida; `TryCancelTween(gameObject, ref _tweenID, 0, 0, null)`;
     `LeanTween.move(gameObject, position, _parkingTime)` (`0x1e15f08`,
     v0 = posição, v1 = `_yPosition`, v2 = `_parkingTime`).
   - `LeanTween.move` nulo → fallback: `set_position` direto,
     `PostLeaving`, `ResumeDraggingAfterLeavingParking(<>4__this)`,
     `return false`.
   - `LeanTween.move` não nulo → `Action` ligando a display class ao
     callback `b__0` (corpo vazio no Cpp2IL), `LTDescr.setOnComplete`,
     `_tweenID = LTDescr.get_id()`, `return false`. Não há escrita de
     `_isTweeningIntoParkingSpot` neste caminho (diferente do filho 1).
   - Estado 1 nunca dá yield: todos os caminhos retornam `false`.
   - Guardas de nulo: todos os `cbz` convergem para o helper `0x1b88980`
     (`0x1e15fec`, mesmo helper do U1 do piloto).
   - Checagem de flag de tipo: 2 sites chamam `0x1b8885c` quando a palavra
     em `[type,#0xe0]` é zero (`0x1e15ea8`, `0x1e15ef0`).
3. **Cpp2IL** — `LevelPlayerVehicle.cs` (15.589 bytes, SHA
   `d21a30172e7f9fc4a9026cdeaa85de9756091f7a8ed0b93d480898925c504e76`,
   re-verificado): classe `d__130` nas linhas 96–132 (4 campos); display
   class `<>c__DisplayClass130_0` linhas 33–40 (`parkingSpot +0x10`,
   `<>4__this +0x18`); factory `VerifyIfLeavingParking` linhas 481–482;
   campos do dono `_tweenID`/`_isParked`/`_currentParkingSpotIndex`/
   `_parkingTime`/`_parkingCoroutine`/`_yPosition` nas linhas 198–212.
   Todos os offsets conferem com os acessos medidos; números de linha
   medidos diretamente.
4. **Fila (rev 1919)** — registro do filho lido em
   `batch-01/sub-batch-3/tasks_rev1919.json`: estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do piloto como conhecidos-porém-externos.
   Nenhum call site de StartCoroutine foi medido para esta máquina (U8).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 220 instr., 880 B, arestas, 38 calls | `020007e5/census.json` + `.bin` | `3c40559f…` / `a7da7f91…` |
| Desassembly MoveNext (esta rodada) | `020007e5/move-next.asm.txt` | `0ec08e02…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelPlayerVehicle.cs` | `d21a3017…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-01/sub-batch-3/tasks_rev1919.json` | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` (filho 2 do piloto) | `f90b96c3…` |
| Comparação com o irmão gêmeo | `batch-01/sub-batch-3/020007e4/result.json` | (SHA não fixado aqui; comparação apenas) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Diferença estrutural em relação ao piloto

Como no filho 1, não existe contrato prévio por filho para esta máquina.
Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (todos os guardas de nulo).
- **U2** — helper `0x1b8885c` nos 2 sites de checagem de flag de tipo.
- **U3** — semântica do scheduler Unity; `_parkingTime` é campo do jogo.
- **U4** — alvos/efeitos da chamada `0x2cf044c`, da chamada virtual bool,
  do callback `b__0`, do mapeamento de `LeanTween.move` e do registrador
  `x2` em `PreLeaving`/`PostLeaving`.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — mapeamento de `LeanTween.move` e papel do `x2` em
  `PreLeaving`/`PostLeaving`.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

**D1** — os dois censos registram `parameter_count` 4 para `TryCancelTween`
(alvo `0x2082868`, token `0x06005838`); o valor 5 existia só no `result.json`
do filho 1 (020007e4), não no censo dele — corrigido para 4 no fix-up
pós-revisão. O desassembly põe cinco registradores de argumento (`x0`, `x1`,
`w2`, `w3`, `x4`) antes da chamada nas duas janelas — o fato medido é a
chamada com cinco registradores; a questão aberta é 5 registradores vs
`parameter_count` 4 dos metadados (os censos concordam). Todo o resto bateu:
censo == desassembly (220/220, 38/38, 25/25), offsets Cpp2IL == acessos
observados.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
