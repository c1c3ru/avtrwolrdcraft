# Notas — T026/STATE_MACHINE/020007e4 (filho 1/20 do sub-lote 3)

Máquina: `<VerifyIfEnteringParking>d__129`, typedef 2018, token `0x020007e4`,
dono `Game.Level.LevelPlayerVehicle`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1240 bytes,
   SHA `66aea65f115970f36287347527e0ccca806c1da1b2a89c6b7e577b857220f60f`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo; o
   `objdump` do sistema não suporta aarch64). Resultado salvo em
   `move-next.asm.txt` (SHA
   `a32556b127c2c9c68e75f20bf70218bb30f88b38b7c80ba6f66ef10f0b460c27`).
   Cruzamento com o censo: **310/310 endereços alcançáveis, 52/52 calls,
   37/37 taken edges idênticos** ao `census.json` (SHA
   `2181896b263b904c231b212b4ae26858852429b70d269a3cd1b98e681b51ea4f`).
   Janela `0x1e15734..0x1e15c0c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x1e157e4`, `cmp #1`, `b.eq 0x1e15888`
     (estado 1), `cbnz -> 0x1e15b6c` (qualquer outro estado → `false`).
   - Estado 0 (`0x1e157f8`): `state=-1` em `0x1e157fc` **antes** de qualquer
     alocação/callback; display class `<>c__DisplayClass129_0` alocada
     (`0x1b88970` em `0x1e1580c`, `Object..ctor` em `0x1e15818`), guardada
     em `+0x28` com write barrier, `<>4__this` nela em `+0x10`;
     `WaitForSeconds(_parkingTime)` alocado (`0x1e15858`) e construído
     (`0x3cd11cc` em `0x1e15868`, `s0` = float de `<>4__this +0x1cc`),
     guardado em `Current +0x18` com write barrier; `state = 1`,
     `return true`. Único yield da máquina.
   - Estado 1 (`0x1e15888`): `state=-1` em `0x1e1588c`; `parkingSpot` obtido
     pela chamada **não resolvida** `0x2cf044c` (`0x1e158c8`, sem alvo de
     metadata no censo) com `x1 = _currentParkingSpotIndex`, guardado em
     `+0x18` da display class; chamada virtual bool no `parkingSpot`
     (`BLR 0x1e158f8`, vtable `+0x1d8`, alvo desconhecido): bit0 = 0 →
     caminho de conclusão (`_currentParkingSpotIndex = -1`,
     `_parkingCoroutine = null`, `return false`); bit0 = 1 → caminho do
     estacionamento.
   - Caminho do estacionamento: `_isParked = 1` (`0x1e15904`);
     `PreParking(parkingSpot, <>4__this, null)` (`0x1e15920`);
     `_parkingCoroutine = null`; posição do transform do `parkingSpot`
     lida; fix-up de `localScale` **só** se byte `+0x48` do `parkingSpot`
     for 0 **e** `localScale.x` não for ordenado-maior que 0.0 (`fcmp` +
     `b.pl`; NaN cai no fix-up); `EventSystem.current` →
     `PointerEventData` → chamada virtual em `<>4__this` (`BLR 0x1e15a48`,
     alvo desconhecido); `_canDrag = 0`; `LockEventSystemToCurrentCShape`;
     `TryCancelTween(gameObject, ref _tweenID, 0, 0, null)`;
     `LeanTween.move(gameObject, position, _parkingTime)` (`0x1e15ae4`).
   - `LeanTween.move` nulo → fallback: `set_position` direto (z = 0.0f),
     `PostParking`, dispatch estilo-interface (`BLR 0x1e15c00`, alvo
     desconhecido), `return false`.
   - `LeanTween.move` não nulo → `_isTweeningIntoParkingSpot = 1`,
     `Action` ligando a display class ao callback `b__0`
     (`0x1e15b24`, corpo vazio no Cpp2IL), `LTDescr.setOnComplete`,
     `_tweenID = LTDescr.get_id()`, `return false`.
   - Estado 1 nunca dá yield: todos os caminhos retornam `false`.
   - Guardas de nulo: todos os `cbz` da janela convergem para o helper
     `0x1b88980` (`0x1e15c08`, mesmo helper do U1 do piloto).
   - Checagem de flag de tipo: 4 sites chamam `0x1b8885c` quando a palavra
     em `[type,#0xe0]` é zero (`0x1e15a00`, `0x1e15a84`, `0x1e15acc`,
     `0x1e15bdc`); `0x1b8885c` é a segunda das **seis** branches B da faixa
     do helper `0x1b8884c` (recontada da lista `words` do
     `helpers-byte-exploration.json`, não da sua prosa que diz "four").
3. **Cpp2IL** — `LevelPlayerVehicle.cs` (15.589 bytes, SHA
   `d21a30172e7f9fc4a9026cdeaa85de9756091f7a8ed0b93d480898925c504e76`,
   re-verificado): classe `d__129` nas linhas 57–95 (4 campos, offsets
   iguais aos observados no desassembly); display class
   `<>c__DisplayClass129_0` linhas 21–27 (campos `+0x10`/`+0x18`); factory
   `VerifyIfEnteringParking` linhas 478–479 com
   `[IteratorStateMachine(typeof(<VerifyIfEnteringParking>d__129))]`;
   campos do dono `_canDrag`/`_tweenID`/`_isParked`/
   `_isTweeningIntoParkingSpot`/`_currentParkingSpotIndex`/`_parkingTime`/
   `_parkingCoroutine` nas linhas 194–207 (todos os offsets conferem com
   os acessos medidos; números de linha medidos diretamente, sem
   off-by-one).
4. **Fila (rev 1919)** — registro do filho lido em
   `batch-01/sub-batch-3/tasks_rev1919.json` (SHA
   `860d3e96b154e3dee48243d5f2ba1fb7e7ee00fccaf18c870c97092b6a100502`,
   baixado do main): estado `pending`, dependências `T022/T023/T024/T025`,
   0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do piloto (token `0x0600075c`, vaddr `0x3ccbf8c`,
   guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/
   StopAllCoroutines) como conhecidos-porém-externos. Nenhum call site de
   StartCoroutine foi medido para esta máquina (U8).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 310 instr., 1240 B, arestas, 52 calls | `020007e4/census.json` + `.bin` | `2181896b…` / `66aea65f…` |
| Desassembly MoveNext (esta rodada) | `020007e4/move-next.asm.txt` | `a32556b1…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelPlayerVehicle.cs` | `d21a3017…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-01/sub-batch-3/tasks_rev1919.json` | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` (filho 2 do piloto) | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Diferença estrutural em relação ao piloto

Não existe contrato prévio por filho para esta máquina (diferente do
`02000278`, que tinha o `t026_condition.json` do produtor anterior). Por
isso este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e **nenhum** comportamento deles é afirmado
(a começar por Dispose: o corpo single-RET medido no piloto **não** foi
assumido aqui). O que está certificado é o grafo local de MoveNext e seus
efeitos, com unknowns explícitos para todo o resto.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (todos os guardas de nulo). Mesmo helper do
  piloto, fora da faixa gerenciada.
- **U2** — helper `0x1b8885c` (entrada da tabela `0x1b8884c`, B →
  `0x1bbd2d8`) nos 4 sites de checagem de flag de tipo; semântica
  desconhecida.
- **U3** — semântica do scheduler Unity (`WaitForSeconds`, `StartCoroutine`,
  parada, destruição do host); `_parkingTime` é campo do jogo, não literal
  — comportamento para 0/negativo/NaN/+Infinity desconhecido.
- **U4** — alvos/efeitos/exceções da chamada `0x2cf044c`, das três
  chamadas virtuais/interface (`0x1e158f8`, `0x1e15a48`, `0x1e15c00`), do
  callback `b__0` (corpo vazio no Cpp2IL) e do mapeamento de parâmetros
  de `LeanTween.move`; nenhuma execução de alvo ou experimento de
  reentrância.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (`0x1b88694`, `0x1b886e8`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento; em
  particular, se o Dispose **desta** máquina cancela — não medido.
- **U8** — estrutura interna de factory/ctor/Dispose/Current/Reset/start
  além das assinaturas Cpp2IL.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (ambos blockers do aceite do pai); T022/T023 não examinados
  nesta rodada. A certificação final depende deles; o trabalho delimitado
  **não** esperou a conclusão deles.
- **U10** — os dois floats estáticos do fix-up de `localScale` e o
  mapeamento exato dos parâmetros de `LeanTween.move`.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (310/310, 52/52, 37/37) e offsets Cpp2IL == acessos
observados.

**D1** (registrada no fix-up pós-revisão independente, 2026-12-11): `calls[]` registrava `parameter_count` 5 e `method_definition_index` 22616 para `TryCancelTween` (alvo `0x2082868`, token `0x06005838`), mas o censo deste filho — e o do filho 020007e5 — registra `parameter_count` 4 e índice 22583; o próprio `crosscheck.json` registra 4. O desassembly põe cinco registradores de argumento (`x0`, `x1`, `w2`, `w3`, `x4`, em `0x1e15a88–0x1e15a9c`) antes do BL nas duas janelas — o fato medido é a chamada com cinco registradores; a questão aberta é 5 registradores vs `parameter_count` 4 dos metadados. Alinhamento aplicado no fix-up: 25 campos de `calls[]` corrigidos contra os `metadata_targets` do censo (19 `method_definition_index`, 4 `parameter_count`, 2 `file_offset`).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos — qualquer afirmação sobre eles precisa de uma rodada
  com os `.bin` dessas janelas (hoje indisponíveis: `libil2cpp.so` e
  `metadata_methods.jsonl` ausentes localmente).
