# Notas — T026/STATE_MACHINE/020009c3 (filho 20/20 do sub-lote 3)

Máquina: `<Animate>d__4`, typedef 2497, token `0x020009c3`,
dono `Game.Level.LevelTimeBoard`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (316 bytes,
   SHA `c53d725380e5ed5dbeaf5c4ca02c914e3a10b4af7c3927c3c5152c6074553ee9`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `9565f9342124d3acb2149c6b50113d8f0dcc18a69cc88b862b3c246e1b44a95f`).
   Cruzamento com o censo: **79/79 endereços alcançáveis, 11/11 calls,
   10/10 taken edges idênticos** ao `census.json` (SHA
   `9aa72d980dfe653a63f491cc8e4a39aa631e2be38cfa87f6c6762c55baf07076`).
   Janela `0x1ecad3c..0x1ecae78`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Dois estados com caminhos distintos: estado 0 exibe
     `_sprites[_counter]`, incrementa `_counter` (volta a 0 quando
     atinge o count) e yield `WaitForSeconds(10.0f)`, estado 1.
   - Estado 1 chama `MonoBehaviour.StartCoroutine(this, methodName)` e
     retorna false — a instância completa, mas a animação continua por
     uma NOVA coroutine (self-restart; o valor do nome do método não
     foi lido — U4).
   - Guardas de nulo: `<>4__this`, `_sprites` (duas vezes — antes do
     indexer e depois do incremento) e `_row` (depois do indexer)
     convergem para o helper `0x1b88980` (`0x1ecae74`), última
     instrução da janela.
   - Detalhe de ordem: `_row` só é checado DEPOIS do indexer; o
     segundo cheque de `_sprites` acontece depois do incremento.
3. **Cpp2IL** — `LevelTimeBoard.cs` (1.443 bytes, SHA
   `8f2215a81637a4851b09bbb8aeab02f5c507d5cd8675b65aafc5c54466f166e8`,
   re-verificado): classe `d__4` nas linhas 7–41 (**só 3 campos, sem
   display class**); factory `Animate` linhas 52–53; campos tocados:
   `_row (+0x20)` linha 45, `_sprites (+0x28)` linha 47, `_counter
   (+0x30)` linha 48. Todos os offsets conferem; números de linha
   medidos diretamente.
4. **Fila (rev 1919)** — registro do filho lido em
   `batch-01/sub-batch-3/tasks_rev1919.json`: estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do piloto como conhecidos-porém-externos.
   Nenhum call site de StartCoroutine foi medido para esta máquina (U8)
   — MAS o próprio MoveNext chama `MonoBehaviour.StartCoroutine` em
   `0x1ecae60` (T3); o que ele inicia não foi lido (U4).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 79 instr., 316 B, arestas, 11 calls | `020009c3/census.json` + `.bin` | `9aa72d98…` / `c53d7253…` |
| Desassembly MoveNext (esta rodada) | `020009c3/move-next.asm.txt` | `9565f934…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelTimeBoard.cs` | `8f2215a8…` |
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

Como nos filhos 1–19, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds(10.0f)`
  é comportamento do engine, não observado; o efeito do StartCoroutine
  interno não foi observado rodando.
- **U4** — corpos do indexer/`set_sprite`/`StartCoroutine`;
  registrador extra `x2` antes de `set_sprite` e `StartCoroutine`;
  VALOR do nome do método passado ao StartCoroutine (self-restart é
  interpretação); mutabilidade dos campos entre retomadas; bounds do
  indexer (lista vazia).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só o literal 10.0f); questão `LeanTween.move` só para o revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (79/79, 11/11, 10/10) e offsets Cpp2IL == acessos
observados. Observação estrutural (não é divergência): esta é a única
máquina do sub-lote cujo MoveNext chama `StartCoroutine` — e o faz no
caminho de conclusão (estado 1), reiniciando a animação por uma nova
instância.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e8ad3c`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e8xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b, 0200095e, 0200098b,
  020009bb, 020009bd); o censo não registra `file_offset` para MoveNext.
