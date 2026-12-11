# Notas — T026/STATE_MACHINE/0200092b (filho 14/20 do sub-lote 3)

Máquina: `<MakeFishEatFood>d__16`, typedef 2345, token `0x0200092b`,
dono `Game.Level.LevelAquariumContainer`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1.232 bytes,
   SHA `e3a99400937e7ac38bd041d28ffdb496ca836050010680464f15221369bcca8c`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `f169af3534b91953975005228fce93cb8a1dc86fc803f3acc4a72f9b0e408b9f`).
   Cruzamento com o censo: **278/278 endereços alcançáveis, 61/61 calls,
   31/31 taken edges idênticos** ao `census.json` (SHA
   `b1e328b3290336dcc17bdc5b423a191cc6e7010d0936df976e162be5a104bf74`).
   Janela `0x1e7ae44..0x1e7b314`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   É a maior janela do sub-lote (1.232 bytes, 61 calls).
2. **Divergência D1 — 30 instruções fora do censo**: o desassembly tem
   **308** instruções; o censo, 278. As 30 extras são **29 `b #0x1e7b2b0`
   consecutivos** em `0x1e7b23c–0x1e7b2ac` (uma jump table cujas entradas
   apontam todas para o mesmo bloco de limpeza em `0x1e7b2b0`) e um
   **`mov x19, x0`** em `0x1e7b2e4` (pulado pelo `b #0x1e7b2e8` em
   `0x1e7b2e0`). Todas as 30 são **inalcançáveis**: nada desvia para
   elas (a entrada `0x1e7b238`, que está no censo, desvia para longe).
   Nenhuma call extra, nenhuma taken edge ruim. É código morto — mas o
   conjunto alcançável do censo **não** é o conteúdo total do `.bin`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo: guarda de init lazy com **um** byte de flag para
     **doze** chamadas de init.
   - Despacho `cbz #0 / cmp #1 / b.ne` — dois estados.
   - Estado 0: espera sem processar peixes.
   - Estado 1, guardas: `_fishFoodInstances.Count == 0`,
     `_fishInAquarium.Count == 0` ou `_isFishEating != 0` → yield
     direto; senão `_isFishEating = 1`,
     `_fishEatingCount += nº de peixes`, e o loop.
   - Loop `foreach` sobre `_fishInAquarium` (setup `0x2cf12b4`,
     cabeça `0x29c0b20`, volta `0x1e7b160`, saída `0x1e7b1ec` →
     Dispose `0x29c0b1c` → yield). Por peixe: display class
     `<>c__DisplayClass16_0` nova (`fishBackTargetY` da chamada
     virtual em `_aquariumDropArea+0x30`, `<>4__this`); `SetFlipped`
     (peixe.x < container.x; NaN → 0); `moveY(gameObject,
     container.y + float estático, 1.0f)` + `setSpeed 0.5`;
     delegate onComplete (alvo = display class) + `setOnComplete`;
     peixe guardado em `[descr+0xe8]+0xd0`; `(peixe → tween id)`
     em `_fishInAquariumTweenId`.
   - Yield único (compartilhado): `WaitForSeconds(Next(_random,
     4.0f, 7.0f))` com `state = 1`.
   - **Sem guarda de término**: o único `return false` é o despacho
     para estados diferentes de 0 e 1.
   - `_isFishEating` é setado para 1 e **nunca limpo** nesta janela —
     o reset deve estar no callback onComplete não medido (U4).
   - Bloco finally/limpeza `0x1e7b2b0–0x1e7b310` (8 calls, no censo):
     papel desconhecido (U5).
   - Guardas de nulo: 16 guardas → 13 sites do helper `0x1b88980`.
4. **Cpp2IL** — `LevelAquariumContainer.cs` (4.670 bytes, SHA
   `0e9ad514743ccfeaa58c739069f564ae1c5f3ec631c9db345cbd31cfdeaf4b58`,
   re-verificado): classe `d__16` nas linhas 97–132 (**só 3 campos, sem
   display class**); factory `MakeFishEatFood` linhas 161–162; campos
   tocados: `_fishFoodInstances (+0x70)` linha 140,
   `_fishInAquarium (+0x78)` linha 141, `_aquariumDropArea (+0x68)`
   linha 139, `_fishInAquariumTweenId (+0x80)` linha 142,
   `_fishEatingCount (+0x88)` linha 143, `_isFishEating (+0x8c)`
   linha 144, `_random (+0x90)` linha 145; display class
   `<>c__DisplayClass16_0` (`fishBackTargetY +0x10` linha 25,
   `<>4__this +0x18` linha 26). Todos os offsets conferem; números de
   linha medidos diretamente. O mesmo arquivo contém a máquina irmã
   `<Fill>d__14` (filho 13).
5. **Fila (rev 1919)** — registro do filho lido em
   `batch-01/sub-batch-3/tasks_rev1919.json`: estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do piloto como conhecidos-porém-externos.
   Nenhum call site de StartCoroutine foi medido para esta máquina (U8).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 278 instr., 1.232 B, arestas, 61 calls | `0200092b/census.json` + `.bin` | `b1e328b3…` / `e3a99400…` |
| Desassembly MoveNext (esta rodada) | `0200092b/move-next.asm.txt` | `f169af35…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelAquariumContainer.cs` | `0e9ad514…` |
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

Como nos filhos 1–13, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (16 guardas de nulo, 13 sites).
- **U2** — helper `0x1b8885c` no site de checagem de flag de tipo
  (GOT `0xb90`, antes do `moveY`).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds` com
  duração aleatória 4–7 s é comportamento do engine, não observado.
- **U4** — cinco chamadas sem identidade (`0x2cf12b4`, `0x29c0b20`,
  `0x29c0b1c`, `0x28802a0`, `0x28f36fc`); chamada virtual `blr`
  (método, `x1`, layout do out struct); corpos LeanTween/`SetFlipped`
  (registradores extras `w2/w3`); **valor** do float estático em
  `[0xb30000,#0xc8]`; campo do store aninhado do peixe; se o onComplete
  limpa `_isFishEating`; mutabilidade dos campos entre retomadas.
- **U5** — bloco finally/limpeza `0x1e7b2b0–0x1e7b310` e regiões de
  exceção; as 30 instruções mortas (D1) fazem parte do mesmo quadro.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido. Sem guarda de término, a parada externa é
  a única forma de encerrar esta coroutine.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — layout de `Vector2`/`Vector3` nos registradores; `moveY`
  com dois floats em `s0/s1` apoia a leitura de registradores
  sucessivos, sem fechar o caso `LeanTween.move`.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

**D1** — 30 instruções no `.bin` fora do conjunto alcançável do censo
(29 `b #0x1e7b2b0` mortos + 1 `mov x19, x0` morto). Detalhe no
result.json (`divergences[0]`). Não há contrato prévio para divergir;
censo == desassembly em todas as contagens alcançáveis (278/278, 61/61,
31/31) e offsets Cpp2IL == acessos observados. Observações estruturais
(não são divergências): 12 inits sob uma flag; loop `foreach` completo
num único tick; `_isFishEating` sem reset na janela; bloco finally
presente no censo; chamada virtual `blr` sem alvo de metadados.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e3ae44`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a); o censo não registra
  `file_offset` para MoveNext.
