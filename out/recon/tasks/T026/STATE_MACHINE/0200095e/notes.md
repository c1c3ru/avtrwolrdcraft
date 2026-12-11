# Notas — T026/STATE_MACHINE/0200095e (filho 16/20 do sub-lote 3)

Máquina: `<RaveLights>d__27`, typedef 2396, token `0x0200095e`,
dono `Game.Level.LevelDJLightsMachine`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (624 bytes,
   SHA `ec4a60f5b178a0fa3da3ce6ac8e4a80c0ceb640389c8ca8d4e67288ab057d943`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `c29a0dbf28d32b0bdc631dd7489008446179db8675acaef4c547a67da40ecb8d`).
   Cruzamento com o censo: **152/152 endereços alcançáveis, 28/28 calls,
   20/20 taken edges idênticos** ao `census.json` (SHA
   `2f72addbb956de9594bb8ce70605d192e8facd184cdfa3b28cdd9cefc8afe37a`).
   **Divergência D1**: o desassembly tem 156 instruções contra 152 do
   censo — 4 extras, todas na região de tratamento de exceção
   `0x1e8b17c..0x1e8b1fc`: três `b #0x1e8b18c` em `0x1e8b180/0x1e8b184/
   0x1e8b188` (puladas pelo `b #0x1e8b18c` em `0x1e8b17c`) e um
   `mov x21, x0` em `0x1e8b1d0` (pulado pelo `b #0x1e8b1d4` em
   `0x1e8b1cc`). Nenhuma aresta tomada as atinge; nenhuma call extra.
   Forma consistente com entradas de landing pad de exceção (o censo
   modela só fluxo normal), mas sem tabela de exceções recuperada essa
   leitura é interpretação, não prova. Janela `0x1e8af90..0x1e8b200`,
   status `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
2. **Tabela de transições T0–T12** construída sobre esse desassembly:
   - Três estados: estado 0 roda um foreach completo (desliga cada luz:
     `SetStateSilent(light, 1)` + `set_enabled(componente, 0)`) e cai
     na cauda compartilhada; estado 1 vai direto à cauda; estado 2
     retorna false (terminal).
   - Cauda compartilhada: se `_isOn (+0x68) != 0` → `RandomColors` +
     yield `WaitForSeconds(_beatTiming)` (duração lida do campo
     `+0x40`, não literal), estado 1; se `_isOn == 0` → yield null
     **de uso único** (estado 2), e o próximo MoveNext completa.
   - Região de exceção/finally `0x1e8b17c..0x1e8b1fc`: Dispose do
     enumerador + helpers de rethrow, com uma aresta de retomada de
     volta ao corpo normal (`0x1e8b1bc -> 0x1e8b0f0`).
   - Guardas de nulo: `<>4__this`, `_allDJLights`, Current do foreach e
     resultado da call não resolvida convergem para o helper `0x1b88980`.
3. **Cpp2IL** — `LevelDJLightsMachine.cs` (5.163 bytes, SHA
   `36ffe3da3e9c1fb2d506d124ab509286c0b9b7b82f081718549c4d25b6272955`,
   re-verificado): classe `d__27` nas linhas 66–100 (**só 3 campos, sem
   display class**); factory `RaveLights` linhas 167–168; campos
   tocados: `_allDJLights (+0x30)` linha 108, `_beatTiming (+0x40)`
   linha 112, `_isOn (+0x68)` linha 122; `RandomColors` linha 165. As
   display classes `<>c__DisplayClass28_0/30_0/30_1/31_0` (linhas 6–64)
   pertencem a métodos irmãos e não são referenciadas por MoveNext.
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
| MoveNext: 152 instr., 624 B, arestas, 28 calls | `0200095e/census.json` + `.bin` | `2f72addb…` / `ec4a60f5…` |
| Desassembly MoveNext (esta rodada) | `0200095e/move-next.asm.txt` | `c29a0dbf…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelDJLightsMachine.cs` | `36ffe3da…` |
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

Como nos filhos 1–15, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); três call sites
  consecutivos.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yields `WaitForSeconds` e null
  são comportamento do engine, não observado.
- **U4** — corpos de `SetStateSilent`/`set_enabled`/`RandomColors`,
  enumerador (`0x2cf12b4`/`0x29c0b20`/`0x29c0b1c`), call não resolvida
  `0x24f0700`; registrador extra `x2` antes de `SetStateSilent` e
  `set_enabled`; quem escreve `_isOn`; papel das display classes
  irmãs (não referenciadas).
- **U5** — região de exceção/finally: entradas, tipos, swallow vs
  rethrow; D1 como interpretação.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só o float `_beatTiming` em s0); questão `LeanTween.move` só para o
  revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

**D1** — 4 instruções a mais no desassembly que no censo alcançável
(156 vs 152): três stubs `b #0x1e8b18c` (`0x1e8b180/0x1e8b184/0x1e8b188`)
e um `mov x21, x0` (`0x1e8b1d0`), todas na região de exceção/finally
`0x1e8b17c..0x1e8b1fc`, sem aresta tomada as atingindo e sem call extra.
É o segundo filho do sub-lote com extras (o outro é 0200092b, com 30);
a forma aqui é diferente (landing pads, não jump table). Não há
contrato prévio para divergir; censo == desassembly em todas as
contagens de fluxo normal (152/152, 28/28, 20/20) e offsets Cpp2IL ==
acessos observados. Observação estrutural (não é divergência): a
região de exceção contém uma aresta de retomada para o corpo normal
(`0x1e8b1bc -> 0x1e8b0f0`).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e4af90`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b); o censo não registra
  `file_offset` para MoveNext.
