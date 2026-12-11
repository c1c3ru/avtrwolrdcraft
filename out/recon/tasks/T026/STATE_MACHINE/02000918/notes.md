# Notas — T026/STATE_MACHINE/02000918 (filho 12/20 do sub-lote 3)

Máquina: `<PeriodicSpawnCoroutine>d__9`, typedef 2326, token `0x02000918`,
dono `Game.Level.FireworkEffectManager`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (284 bytes,
   SHA `5f769c5a82d05bdae128f951ed50d6cb254941ddf5dd52078b7a15cf065e8682`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `456d8121e6f22a21cd68670f5e7d59e66d9ade31b23abb82d104ce93d894d7c3`).
   Cruzamento com o censo: **71/71 endereços alcançáveis, 9/9 calls,
   8/8 taken edges idênticos** ao `census.json` (SHA
   `40311bd2aa36582fdbeef889f8b9e0093f1777c0bb5d6b5cb17d52928ac4cb17`).
   Janela `0x1e73a90..0x1e73bac`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho `cmp #1 / b.eq / cbnz` — dois estados.
   - Estado 0: **espera sem spawn** — vai direto ao yield.
   - Estado 1: `GetPrefabToSpawn` → `RandomizeVector2` → `TryInstantiate`
     (`_spawner`, prefab, null, 20, 0, out, 0, null, 0; `Vector2` em
     `v0/v1`) → yield. O retorno de `TryInstantiate` não é checado e
     o slot out (`[sp,#8]`, zerado no prólogo) nunca é lido depois.
   - Yield único (compartilhado): `WaitForSeconds(Random.Range(
     _minTimePeriod (+0x30), _maxTimePeriod (+0x34)))` com `state = 1`.
   - **Sem guarda de término**: o único `return false` é o despacho
     para estados diferentes de 0 e 1 — a coroutine repete para sempre
     até parada externa.
   - Guardas de nulo: todos convergem para o helper `0x1b88980`
     (`0x1e73ba8`), última instrução da janela. A checagem de
     `_spawner` (0x1e73b14) só acontece **depois** de
     `GetPrefabToSpawn` e `RandomizeVector2` já terem rodado.
3. **Cpp2IL** — `FireworkEffectManager.cs` (1.916 bytes, SHA
   `bdc8f234b3485dc694b5ae87fd32528fa84b5020adddc44d88abf6455a000f86`,
   re-verificado): classe `d__9` nas linhas 6–40 (**só 3 campos, sem
   display class**); factory `PeriodicSpawnCoroutine` linhas 66–67;
   campos tocados: `_spawner (+0x20)` linha 44, `_minTimePeriod (+0x30)`
   linha 48, `_maxTimePeriod (+0x34)` linha 50. Todos os offsets
   conferem; números de linha medidos diretamente.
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
| MoveNext: 71 instr., 284 B, arestas, 9 calls | `02000918/census.json` + `.bin` | `40311bd2…` / `5f769c5a…` |
| Desassembly MoveNext (esta rodada) | `02000918/move-next.asm.txt` | `456d8121…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/FireworkEffectManager.cs` | `bdc8f234…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-01/sub-batch-3/tasks_rev1919.json` | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` (filho 2 do piloto) | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Diferença estrutural em relação ao piloto

Como nos filhos 1–11, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds` com
  duração aleatória é comportamento do engine, não observado.
- **U4** — corpos de `GetPrefabToSpawn`/`RandomizeVector2`/`TryInstantiate`/
  `Random.Range`; nomes/papéis dos 8 parâmetros de `TryInstantiate`
  (o `20`, os nulos, os zeros, o slot out); retorno não checado e slot
  out nunca lido; se o `Vector2` em `v0/v1` é a posição do spawn;
  mutabilidade dos campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido. Sem guarda de término, a parada externa é
  a única forma de encerrar esta coroutine.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — layout de `Vector2` nos registradores (`v0/v1`).
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (71/71, 9/9, 8/8) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): estado 0
espera sem spawn; yield único com duração aleatória; sem guarda de
término; checagem de `_spawner` após as duas chamadas auxiliares;
retorno de `TryInstantiate` ignorado.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e33a90`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef); o censo não registra `file_offset` para MoveNext.
