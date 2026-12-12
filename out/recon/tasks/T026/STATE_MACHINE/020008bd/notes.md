# Notas — T026/STATE_MACHINE/020008bd (filho 9/20 do sub-lote 3)

Máquina: `<RandomLightsCoroutine>d__9`, typedef 2235, token `0x020008bd`,
dono `Game.Level.LevelDanceCarpet`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (388 bytes,
   SHA `3dc7246c69bc5743a4a7054309ceb307f95c1a9dad25df98102fddf385862a08`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `7a3b5097c6f6fb63c87ac7e7fe25f417add96ab77c1bf637b893ef3766e1f83c`).
   Cruzamento com o censo: **97/97 endereços alcançáveis, 15/15 calls,
   13/13 taken edges idênticos** ao `census.json` (SHA
   `70efe5f17b94d1627d8fbde203a2133fc53a8f0686f77ad5b7b87bba46f300b0`).
   Janela `0x1e57d68..0x1e57eec`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Prólogo: guarda de init lazy com **um** byte de flag para
     **quatro** chamadas de init (GOT `0xc88`, `0xcf0`, `0xbf0`,
     `0xf80`).
   - Despacho `cmp #1 / b.eq + cbnz` (padrão dos gêmeos): estado 0 →
     trabalho compartilhado direto; estado 1 → desativa a luz
     anterior (índice em `<randomIndex>5__2 (+0x28)`) e depois o
     mesmo trabalho; outros → `return false` direto.
   - Trabalho compartilhado: `count = [_randomLights,#0x18]`;
     checagem de flag de tipo (`0x1b8885c`, GOT `0xbf0`);
     `GetRandomNumberInRange(0, count)` → novo índice, guardado em
     `+0x28`; indexer não resolvido `0x2cf044c` → GameObject;
     `SetActive(nova luz, true)`; `GetRandomNumberInRange(float
     estático, 0.5f)` → duração; yield `WaitForSeconds(duração
     aleatória)` com `state = 1`, `return true`.
   - **Na janela medida a coroutine nunca completa sozinha**: só o
     despacho de estado != 0/1 retorna `false`; o fim depende de
     StopCoroutine/destruição do host (externo, U3/U7).
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e57ee8`).
3. **Cpp2IL** — `LevelDanceCarpet.cs` (2.642 bytes, SHA
   `df1d912410871092414a2577cf6b0a2d40520e640b97af326ec7eed51509e5d9`,
   re-verificado): classe `d__9` nas linhas 31–67 (**4 campos, sem
   display class**); factory `RandomLightsCoroutine` linhas 95–96;
   o campo tocado em MoveNext é `_randomLights (+0x3a0)` (linha 76).
   Todos os offsets conferem com os acessos medidos; números de
   linha medidos diretamente.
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
| MoveNext: 97 instr., 388 B, arestas, 15 calls | `020008bd/census.json` + `.bin` | `70efe5f1…` / `3dc7246c…` |
| Desassembly MoveNext (esta rodada) | `020008bd/move-next.asm.txt` | `7a3b5097…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelDanceCarpet.cs` | `df1d9124…` |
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

Como nos filhos 1–8, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo).
- **U2** — helper `0x1b8885c` no site de checagem de flag de tipo
  (GOT `0xbf0`).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds`
  aleatório é comportamento do engine, não observado.
- **U4** — indexer `0x2cf044c` sem identidade (mesmo endereço e forma
  do 020007e4); corpos de `SetActive`/`GetRandomNumberInRange`;
  registradores extras; float estático sem valor lido; mutabilidade
  de `_randomLights` entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido; a coroutine não completa sozinha.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do float estático (um dos limites do intervalo
  aleatório) e sua ordem (min/max); sem questão `Vector3` aqui.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (97/97, 15/15, 13/13) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): o prólogo
usa **uma** flag para **quatro** chamadas de init; o indexer
`0x2cf044c` é o mesmo endereço e a mesma forma do 020007e4; a coroutine
nunca completa sozinha na janela medida; o estado 0 não desativa
nenhuma luz (só o estado 1 desativa a anterior).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
