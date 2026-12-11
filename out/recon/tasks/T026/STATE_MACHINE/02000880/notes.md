# Notas — T026/STATE_MACHINE/02000880 (filho 6/20 do sub-lote 3)

Máquina: `<SyncWaterDeep>d__22`, typedef 2174, token `0x02000880`,
dono `Game.Level.LevelRoundConveyorDropAreaHandler`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (332 bytes,
   SHA `2ae2d23c60d6979c46b353ac5f8d96203df985ac79472a8064d261a18493ec57`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `ff88c05cabadcfe65f8853b8959b94a8e0fe9d0be5ba4792c4840d8af5bb4976`).
   Cruzamento com o censo: **83/83 endereços alcançáveis, 12/12 calls,
   14/14 taken edges idênticos** ao `census.json` (SHA
   `e248d9105bc42137b7daa3c7f0b62bed81de37fa54a21f545ff649cf735e9be9`).
   Janela `0x1e43388..0x1e434d4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Prólogo: guarda de init lazy com **um** byte de flag
     (`[0x44fa000,#0xf0b]`) para **duas** chamadas de init
     (tipos em GOT `0xd70` e `0xbb8`).
   - Despacho `cmp #1 / b.hi` — estados 0 **e** 1 caem no **mesmo**
     corpo (`0x1e433d0`); só estado > 1 (unsigned, incluindo -1)
     retorna `false` direto.
   - Corpo compartilhado: `state=-1` em `0x1e433d8` **antes** de
     qualquer guarda; `get_WaterLineTransform(handler)`;
     checagem de flag de tipo (`0x1b8885c`, GOT `0xbb8` — o mesmo
     slot do 020007f5); `op_Equality(transform, null)` verdadeiro
     → `return false`.
   - Trabalho: `get_WaterLineTransform(handler)` de novo;
     `get_position` → y (v1.s0) salvo em v8; chamada não resolvida
     `0x24f13a8(handler, [tipo GOT 0xd70])` → array (contagem em
     `+0x18`, elementos em `+0x20 + i*8`); para cada elemento,
     `SetWaterYPosition(elemento, y)`; a contagem é relida a cada
     iteração e o bounds check vai para o helper `0x1b88988`.
   - Yield: `Current = null` (`0x1e434a4`) com write barrier,
     `state = 1`, `return true`. A próxima retomada re-executa o
     mesmo corpo — é um loop por frame que só termina quando a
     guarda falha.
   - Não há `WaitForSeconds` nem objeto de espera nesta janela.
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e434cc`); o bounds check vai para o segundo
     wrapper `0x1b88988` (`0x1e434d0`).
3. **Cpp2IL** — `LevelRoundConveyorDropAreaHandler.cs` (4.690 bytes, SHA
   `7110a8ad5e94f11e589cb119de155df3708539a152e6c498d94658d746956013`,
   re-verificado): classe `d__22` nas linhas 73–108 (**só 3 campos,
   sem display class e SEM campo `<>4__this`** — a máquina captura
   só o parâmetro `handler` em `+0x20`); factory `SyncWaterDeep`
   linhas 167–168 (recebe `handler`); campos do dono nas linhas
   122–141, nenhum tocado em MoveNext. Todos os offsets conferem
   com os acessos medidos; números de linha medidos diretamente.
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
| MoveNext: 83 instr., 332 B, arestas, 12 calls | `02000880/census.json` + `.bin` | `e248d910…` / `2ae2d23c…` |
| Desassembly MoveNext (esta rodada) | `02000880/move-next.asm.txt` | `ff88c05c…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelRoundConveyorDropAreaHandler.cs` | `7110a8ad…` |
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

Como nos filhos 1–5, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helpers `0x1b88980` (nulo) e `0x1b88988` (bounds, segundo
  wrapper do mesmo range).
- **U2** — helper `0x1b8885c` no site de checagem de flag de tipo
  (GOT `0xbb8`, mesmo slot do 020007f5).
- **U3** — semântica do scheduler Unity; yield nulo = próximo frame é
  comportamento do engine, não observado.
- **U4** — chamada `0x24f13a8` sem identidade; corpos de
  `SetWaterYPosition`/`get_WaterLineTransform`; papel do `x2` em
  `op_Equality`; mutabilidade do handler entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — convenção de layout de `Vector3` nos registradores (v0/v1/v2).
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (83/83, 12/12, 14/14) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): a máquina
**não tem campo `<>4__this`** — captura só o parâmetro `handler`; o
prólogo usa **uma** flag para **duas** chamadas de init; o getter
`get_WaterLineTransform` é chamado **duas vezes** por resume (uma para
a guarda, outra para a posição); o loop relê a contagem do array a cada
iteração e usa o helper `0x1b88988` no bounds check.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
