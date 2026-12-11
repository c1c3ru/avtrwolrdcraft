# Notas — T026/STATE_MACHINE/020008ca (filho 10/20 do sub-lote 3)

Máquina: `<Paint>d__41`, typedef 2248, token `0x020008ca`,
dono `Game.Level.LevelGraffitiColorSpray`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (852 bytes,
   SHA `38efb3a8416808ac84de35b2c45d9e0842d7d06a06ae888e4d2a1713822c1929`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `f606415a6e5c14d706de5f5d18f1b5579bbda75fe48693e53289028ad082dc6a`).
   Cruzamento com o censo: **213/213 endereços alcançáveis, 29/29 calls,
   36/36 taken edges idênticos** ao `census.json` (SHA
   `e22c5540d12befccb59aef3639113ac2e3c0e0d8995fbeb72c6a25f15e5897e4`).
   Janela `0x1e5ad54..0x1e5b0a8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   É a maior janela do sub-lote até aqui (213 instruções, 29 calls).
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Prólogo: guarda de init lazy com **um** byte de flag para
     **seis** chamadas de init.
   - Despacho `cbz #0 / cmp #1 / b.eq / cmp #2 / b.ne` — **três**
     estados com caminhos distintos: 0 e 2 compartilham a entrada
     de pintura/mouse; 1 corre `StopSprayEffects` + o loop de
     `EnablePainting`.
   - Estados 0/2, pintura (`_canStartPainting (+0x148)` setado):
     posição de pintura = centro do bounds de `_brushSpriteRenderer`
     (`get_bounds`, só center.x/y) ou `GetWorldPosition` do objeto
     de base `+0x48` (renderer nulo); `Paint(alvo, posição)` para
     cada alvo em `_currentTargets`; depois a pós-pintura (T5).
   - Estados 0/2, mouse (`_canStartPainting` limpo):
     `get_mousePosition` → `IsInPlaceFlag(this, mousePos)`
     (resultado descartado) → yield nulo, `state = 2`.
   - Estado 1: `StopSprayEffects`; para cada alvo:
     `EnablePainting(alvo, _brush, _sprayColor)`; checagem não
     resolvida `0x2cf0aac` e, se bit0 == 0, `List.Add` embutido
     (com grow `0x2cf071c` quando cheio); yield nulo, `state = 2`.
   - Pós-pintura (T5): `_hasShapedMask (+0x149)` limpo → yield
     nulo, `state = 2`; setado → `_canStartPainting = 0`,
     `DisablePainting` para cada alvo, yield
     `WaitForSeconds(_standStillTimeThreshold (+0x118))` com
     `state = 1`.
   - Guarda externa: `_isDragged (+0x14a) == 0` → `return false`.
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e5afe4`).
3. **Cpp2IL** — `LevelGraffitiColorSpray.cs` (4.823 bytes, SHA
   `8bb76a09a617609653822b2b2f32ce8fc40240c59ac179879e71ec19fc81a02c`,
   re-verificado): classe `d__41` nas linhas 39–74 (**só 3 campos, sem
   display class**); factory `Paint` linhas 148–149; campos tocados:
   `_sprayColor (+0xb8)`, `_brushSpriteRenderer (+0xe8)`,
   `_standStillTimeThreshold (+0x118)`, `_currentTargets (+0x120)`,
   `_brush (+0x130)`, `_canStartPainting (+0x148)`,
   `_hasShapedMask (+0x149)`, `_isDragged (+0x14a)`. O receptor
   `+0x48` de `GetWorldPosition` **não** está neste `.cs` — pertence
   à base `LevelDragActionItemHandlerBase`; nome desconhecido (U4).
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
| MoveNext: 213 instr., 852 B, arestas, 29 calls | `020008ca/census.json` + `.bin` | `e22c5540…` / `38efb3a8…` |
| Desassembly MoveNext (esta rodada) | `020008ca/move-next.asm.txt` | `f606415a…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelGraffitiColorSpray.cs` | `8bb76a09…` |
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

Como nos filhos 1–9, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo).
- **U2** — helper `0x1b8885c` no site de checagem de flag de tipo
  (GOT `0xbb8`).
- **U3** — semântica do scheduler Unity; yields `WaitForSeconds` e
  nulo são comportamento do engine, não observado.
- **U4** — indexer `0x2cf044c` (5 sites), checagem `0x2cf0aac` e grow
  `0x2cf071c` sem identidade; corpos dos métodos resolvidos; o
  receptor `+0x48` sem nome; registradores extras; mutabilidade das
  guardas entre retomadas. **Atenção**: a checagem `0x2cf0aac` é
  aplicada à mesma lista de onde o elemento acabou de ser indexado
  — numa leitura de `Contains` puro o ramo `Add` seria inalcançável;
  a identidade não foi forçada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — layout de `Vector2`/`Vector3`/`Color` nos registradores;
  `get_bounds` via `x8` (só center.x/y lidos).
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (213/213, 29/29, 36/36) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): três estados
com caminhos distintos e dois tipos de yield; prólogo com **seis**
inits sob uma flag; o indexer `0x2cf044c` é o mesmo endereço e forma
do 020007e4/020008bd; o `Add` embutido com grow; a checagem
`0x2cf0aac` sobre a mesma lista (ver U4).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
