# Notas — T026/STATE_MACHINE/020008ef (filho 11/20 do sub-lote 3)

Máquina: `<UpdatePositionCoroutine>d__21`, typedef 2285, token `0x020008ef`,
dono `Game.Level.LevelSpineRoombaItemHandler`. Base: fila revisão 1919, main
HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (312 bytes,
   SHA `337b7b0b30a029c586702e3e3c89ff71d2b3c5afea33808d9dc896fca3077104`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `ca869ea5990ab7541a14398439dfb81dd75909b685a1eadf8bc5eb854fdc630b`).
   Cruzamento com o censo: **78/78 endereços alcançáveis, 7/7 calls,
   10/10 taken edges idênticos** ao `census.json` (SHA
   `f5e8195feca4011a5b9cc802d4602ca986b2e13920085e4c35b37db853d39f2b`).
   Janela `0x1e66268..0x1e663a0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho `cbz #0 / cmp #1 / b.ne` — dois estados.
   - Estado 0: só guarda (nenhum movimento) e a cauda compartilhada.
   - Estado 1: `get_transform` **duas vezes** no mesmo receptor
     (a primeira salva em x21 e só é checada para nulo depois do
     `get_localPosition`; a segunda alimenta o `get_localPosition`);
     guarda de init lazy **no meio do corpo** (um byte de flag, uma
     chamada de init, tipo GOT `0xb98`) imediatamente antes da
     leitura do triple estático; matemática do deslocamento
     (0x1e66300–0x1e66344); `set_localPosition(x21, novo)`.
   - Cauda compartilhada: `_isOn (+0x3c)` limpo → `return false`;
     setado → yield nulo, `state = 1`.
   - Deslocamento por tick (estado 1): `novaPos = posLocal +
     _speed * (float)_moveDir * tripleEstático`, com x de
     `[x8,#0x3c]`, y de `[x8,#0x40]`, z de `[x8,#0x44]`.
     **Sem `deltaTime`**: o deslocamento é constante por tick, logo
     a velocidade medida é dependente de frame-rate (U4).
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e6639c`), que é a **última instrução da janela**
     — não há `ret` depois dele no trecho medido.
3. **Cpp2IL** — `LevelSpineRoombaItemHandler.cs` (2.778 bytes, SHA
   `ed1e5a36b590aed07e44ca4a5dbbf2c6b2b18319e5eaba83f23ba74ec7069d65`,
   re-verificado): classe `d__21` nas linhas 6–40 (**só 3 campos, sem
   display class**); factory `UpdatePositionCoroutine` linhas 86–87;
   campos tocados: `_speed (+0x38)` linha 49, `_isOn (+0x3c)` linha 50,
   `_moveDir (+0x40)` linha 51. Todos os offsets conferem; números de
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
| MoveNext: 78 instr., 312 B, arestas, 7 calls | `020008ef/census.json` + `.bin` | `f5e8195f…` / `337b7b0b…` |
| Desassembly MoveNext (esta rodada) | `020008ef/move-next.asm.txt` | `ca869ea5…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelSpineRoombaItemHandler.cs` | `ed1e5a36…` |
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

Como nos filhos 1–10, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield nulo é comportamento do
  engine, não observado.
- **U4** — corpos de `get_transform`/`get_localPosition`/`set_localPosition`;
  identidade do tipo GOT `0xb98` e do triple estático; por que
  `get_transform` é chamado duas vezes; mutabilidade das guardas entre
  retomadas; dependência de frame-rate (sem `deltaTime`).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — layout de `Vector3` nos registradores (`v0/v1/v2`).
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (78/78, 7/7, 10/10) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): guarda de
init lazy no meio do corpo (não no prólogo); `get_transform` duas vezes;
o triple estático lido do mesmo tipo do init; yield único nulo; sem
`WaitForSeconds` e sem `deltaTime` nesta máquina.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e26268`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e5xxxx` (02000880, 020008bd,
  020008ca); o censo não registra `file_offset` para MoveNext.
