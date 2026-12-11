# Notas — T026/STATE_MACHINE/020008ad (filho 7/20 do sub-lote 3)

Máquina: `<OnPointerPress>d__30`, typedef 2219, token `0x020008ad`,
dono `Game.Level.LevelButton`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (192 bytes,
   SHA `3c1ff5d26e75725483d16ee3a1b0a5752e88327065e1b44db3e9f705a067668b`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `97caf427c765ef6211e20eeb5be46cffc91499b7adba2c500a1d8c5b7254dfad`).
   Cruzamento com o censo: **48/48 endereços alcançáveis, 6/6 calls,
   9/9 taken edges idênticos** ao `census.json` (SHA
   `26ccb1c1e90e479a497ffc4e93225b8ea53dd68f87092fa8ebf8c65dc2501941`).
   Janela `0x1e53788..0x1e53848`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho `cbz #0 / cmp #1 / b.ne` — estado 0 e estado 1 têm
     caminhos **distintos** (não é o corpo compartilhado das máquinas
     por frame): estado 0 pula o Invoke e vai direto à cauda;
     estado 1 invoca `_onPressEvent` (se não nulo) e depois corre
     a mesma cauda.
   - Cauda compartilhada: guarda `_isPressed (+0x8a) == 0` →
     `return false`; senão aloca um `WaitForFixedUpdate` novo a
     cada yield, `Current` = ele, `state = 1`, `return true`.
   - A sequência é: 1ª retomada (estado 0) só verifica a guarda e
     dá yield; cada retomada seguinte (estado 1) invoca o evento e
     dá yield novamente, enquanto `_isPressed` se mantiver.
   - Não há `WaitForSeconds` nem yield nulo nesta janela — o yield
     é um objeto `WaitForFixedUpdate` novo por retomada.
   - Não há site de checagem de flag de tipo (`0x1b8885c`) nesta
     janela.
   - Guardas de nulo: os dois `cbz` convergem para o helper
     `0x1b88980` (`0x1e53844`); o nulo de `_onPressEvent` NÃO vai
     para o helper — é só pulado.
3. **Cpp2IL** — `LevelButton.cs` (3.751 bytes, SHA
   `cb56a3ab8ba4edd82132ffa8fe2559f06b1fd0c898dd5488813121d5b8a0aec7`,
   re-verificado): classe `d__30` nas linhas 6–41 (**só 3 campos, sem
   display class**); factory `OnPointerPress` linhas 112–113; os dois
   campos tocados em MoveNext são `_onPressEvent (+0x58)` (linha 61)
   e `_isPressed (+0x8a)` (linha 77). Todos os offsets conferem com
   os acessos medidos; números de linha medidos diretamente.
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
| MoveNext: 48 instr., 192 B, arestas, 6 calls | `020008ad/census.json` + `.bin` | `26ccb1c1…` / `3c1ff5d2…` |
| Desassembly MoveNext (esta rodada) | `020008ad/move-next.asm.txt` | `97caf427…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelButton.cs` | `cb56a3ab…` |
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

Como nos filhos 1–6, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo).
- **U2** — helper `0x1b8885c` **não usado** por esta máquina (sem site).
- **U3** — semântica do scheduler Unity; yield `WaitForFixedUpdate` =
  próximo fixed update é comportamento do engine, não observado.
- **U4** — corpo/efeitos de `UnityEvent.Invoke` e do ctor de
  `WaitForFixedUpdate`; papel do `x1` em `Invoke`; mutabilidade de
  `_isPressed`/`_onPressEvent` entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem questão de layout `Vector3` nesta janela (sem
  `get_position`/`set_position`).
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (48/48, 6/6, 9/9) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): o despacho
usa `cbz #0 / cmp #1 / b.ne` com caminhos distintos para estado 0 e 1;
o yield é um `WaitForFixedUpdate` novo a cada retomada (primeiro do
sub-lote); o evento só é invocado a partir da segunda retomada; o nulo
de `_onPressEvent` é pulado sem helper.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
