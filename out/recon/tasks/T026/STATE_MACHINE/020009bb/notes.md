# Notas — T026/STATE_MACHINE/020009bb (filho 18/20 do sub-lote 3)

Máquina: `<StartCountdown>d__8`, typedef 2489, token `0x020009bb`,
dono `Game.Level.LevelTextCountdown`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (392 bytes,
   SHA `0f5e36b59b097a05ba35c66bac5553987761ecb6752df2695d741aa751cd1f5e`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `6cc8c13771f63cd4af60700bfec0ee81323aafcde767ec4d6d31a0611f4585ba`).
   Cruzamento com o censo: **98/98 endereços alcançáveis, 12/12 calls,
   12/12 taken edges idênticos** ao `census.json` (SHA
   `1cf27363c8750e7a98b2a4cc847c0394d711b75637256113d7a55aa3672368a6`).
   Janela `0x1eca100..0x1eca288`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Dois estados compartilhando um corpo de contagem: estado 0
     inicializa `counter = _maxValue`; estado 1 recarrega o contador.
   - Corpo: se `counter >= 0` → `set_text(counter.ToString())`,
     `counter--`, som opcional (`IsNullOrEmpty(_soundName)` decide),
     yield `WaitForSeconds(_timeBetweenCounts)`, estado 1.
   - Se `counter < 0` (bit 31, `tbnz w8, #0x1f`) → `set_text(string
     estática)` e `return false` — a coroutine completa sozinha após
     `_maxValue+1` ticks de exibição mais um tick terminal.
   - Guardas de nulo: `<>4__this`, `_textMesh` e a instância estática
     do SoundManager convergem para o helper `0x1b88980` (`0x1eca284`),
     última instrução da janela.
   - Detalhe: o contador é um local declarado da máquina
     (`<counter>5__2`, `+0x28`, linha 11 do `.cs`) — a única máquina do
     sub-lote até aqui com o local declarado na decomposição.
3. **Cpp2IL** — `LevelTextCountdown.cs` (1.807 bytes, SHA
   `8097160214e5a115629d0122ce450b08f0658e495f9f4b3fe030cdb78879408e`,
   re-verificado): classe `d__8` nas linhas 6–41 (4 campos, incluindo
   `<counter>5__2`); factory `StartCountdown` linhas 60–61; campos
   tocados: `_maxValue (+0x20)` linha 45, `_timeBetweenCounts (+0x24)`
   linha 47, `_textMesh (+0x28)` linha 49, `_soundName (+0x30)` linha
   51. Todos os offsets conferem; números de linha medidos diretamente.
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
| MoveNext: 98 instr., 392 B, arestas, 12 calls | `020009bb/census.json` + `.bin` | `1cf27363…` / `0f5e36b5…` |
| Desassembly MoveNext (esta rodada) | `020009bb/move-next.asm.txt` | `6cc8c137…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelTextCountdown.cs` | `80971602…` |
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

Como nos filhos 1–17, não existe contrato prévio por filho para esta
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
- **U4** — corpos de `ToString`/`set_text`/`IsNullOrEmpty`/`Play`;
  registradores extras `x1` (ToString) e `x2` (set_text); VALOR da
  string terminal (não lido); mutabilidade dos campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido; `StopCountdown()` do dono não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só o float `_timeBetweenCounts` em s0); questão `LeanTween.move` só
  para o revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (98/98, 12/12, 12/12) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): o contador é
um local declarado da máquina; o som usa o padrão de 9 slots do
`SoundManager.Play` (visto também em 02000802 e 020008b6); a string
terminal vem de um campo estático cujo valor não foi lido.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e8a100`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b, 0200095e, 0200098b); o
  censo não registra `file_offset` para MoveNext.
