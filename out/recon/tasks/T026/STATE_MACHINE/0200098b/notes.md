# Notas — T026/STATE_MACHINE/0200098b (filho 17/20 do sub-lote 3)

Máquina: `<PeriodicSpawnCoroutine>d__15`, typedef 2441, token `0x0200098b`,
dono `Game.Level.LevelMultiPrefabPeriodicSpawner`. Base: fila revisão 1919,
main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (208 bytes,
   SHA `fb9bc393bc1632fa294e96b31732e318deb6f2607ebe958f0db625547395be13`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `71cbeb30724e3e451a664d72be3f070d065e8bd9328b6ea70471798863b74cc9`).
   Cruzamento com o censo: **52/52 endereços alcançáveis, 7/7 calls,
   7/7 taken edges idênticos** ao `census.json` (SHA
   `3ee2a0ed23e9f73e6dc5205e1bdb9b7026130c1432388d6ef78d06e99bcb2400`).
   Janela `0x1ebd7fc..0x1ebd8cc`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Dois estados compartilhando um yield: estado 0 espera SEM spawnar
     (só o primeiro tick); estado 1 chama `Spawn(this)` e então o
     trabalho compartilhado.
   - Trabalho compartilhado: `Next(_random, _minTimePeriod, _maxTimePeriod)`
     (limites lidos dos campos `+0x30/+0x34` por um único `ldp s0, s1`)
     → yield `WaitForSeconds(duração aleatória)`, estado 1, para sempre.
   - Guardas de nulo: `<>4__this` nos dois estados convergem para o
     helper `0x1b88980` (`0x1ebd8c8`), última instrução da janela.
   - Mesma forma do irmão 02000918 (`FireworkEffectManager.
     PeriodicSpawnCoroutine`), com `Spawn()` no lugar de
     `TryInstantiate` e `SystemRandomExtensionMethods.Next` no lugar de
     `Random.Range`.
3. **Cpp2IL** — `LevelMultiPrefabPeriodicSpawner.cs` (2.298 bytes, SHA
   `f881643ad16eefae82fdc80511f26272975a052922f9ffcf02dfb2650d60909b`,
   re-verificado): classe `d__15` nas linhas 6–40 (**só 3 campos, sem
   display class**); factory `PeriodicSpawnCoroutine` linhas 74–75;
   campos tocados: `_minTimePeriod (+0x30)` linha 48, `_maxTimePeriod
   (+0x34)` linha 50, `_random (+0x60)` linha 61; `Spawn` linha 77.
   Todos os offsets conferem; números de linha medidos diretamente.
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
| MoveNext: 52 instr., 208 B, arestas, 7 calls | `0200098b/census.json` + `.bin` | `3ee2a0ed…` / `fb9bc393…` |
| Desassembly MoveNext (esta rodada) | `0200098b/move-next.asm.txt` | `71cbeb30…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelMultiPrefabPeriodicSpawner.cs` | `f881643a…` |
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

Como nos filhos 1–16, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds` é
  comportamento do engine, não observado.
- **U4** — corpos de `Spawn`/`Next`; registrador extra `x1` antes de
  `Next`; mutabilidade dos campos entre retomadas; papel dos helpers
  irmãos (não chamados).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só os floats `_minTimePeriod`/`_maxTimePeriod` em s0/s1); questão
  `LeanTween.move` só para o revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (52/52, 7/7, 7/7) e offsets Cpp2IL == acessos
observados. Observação estrutural (não é divergência): o primeiro tick
espera sem spawnar; o spawn só acontece a partir do segundo tick.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e7d7fc`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b, 0200095e); o censo não
  registra `file_offset` para MoveNext.
