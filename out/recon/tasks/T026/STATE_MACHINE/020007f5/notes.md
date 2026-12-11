# Notas — T026/STATE_MACHINE/020007f5 (filho 3/20 do sub-lote 3)

Máquina: `<FollowCamera>d__11`, typedef 2035, token `0x020007f5`,
dono `Game.Level.LevelCameraFollowSking`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (284 bytes,
   SHA `bb2ba46cfb0f5acde4c1a3882e985abcf4cda2bfed99c96e5755567e1f1ecdca`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `300c6ebb89325f456eeef78fbdfa09c854e7b29862933ae5d0614a9552baecee`).
   Cruzamento com o censo: **71/71 endereços alcançáveis, 10/10 calls,
   12/12 taken edges idênticos** ao `census.json` (SHA
   `c0f5952aa929dada4863ba1941643f8514ba5e7420d24c4f11a21e861d7f5dd7`).
   Janela `0x1e20418..0x1e20534`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho **diferente** dos gêmeos: `ldr state` em `0x1e20448`,
     `cmp #2`, `b.hs 0x1e2051c` — estados 0 **e** 1 caem no **mesmo** corpo
     (`0x1e20454`); só estado >= 2 (unsigned, incluindo -1) retorna
     `false` direto.
   - Corpo compartilhado: `state=-1` em `0x1e2045c` **antes** de qualquer
     leitura/guarda; guardas: `<>4__this` nulo → helper `0x1b88980`;
     `_isFollowing (+0x3c) == 0` → `return false`;
     `op_Inequality(_levelItem, null)` falso → `return false`.
   - Trabalho: `get_position` no transform de `_levelItem`;
     `s8 = position.x + _offsetX (+0x38)`; `EvaluateYPosition`
     (`_cameraScrollArea`, `s8`) → resultado em `v0`; `set_position` no
     transform de `_camera` com `Vector3(s8, resultado, -10.0f)`.
   - Yield: `Current = null` (`0x1e20500`) com write barrier, `state = 1`,
     `return true`. A próxima retomada re-executa o mesmo corpo — é um
     loop por frame que só termina quando uma guarda falha.
   - Não há `WaitForSeconds` nem objeto de espera nesta janela.
   - Checagem de flag de tipo: 1 site chama `0x1b8885c` quando a palavra
     em `[type,#0xe0]` é zero (`0x1e20484`).
   - Guardas de nulo: todos os `cbz` convergem para o helper `0x1b88980`
     (`0x1e20530`).
3. **Cpp2IL** — `LevelCameraFollowSking.cs` (1.869 bytes, SHA
   `f52f424177c5818c005db9213be95aa76399c21bf5c2ddfd7eeba710d45f3953`,
   re-verificado): classe `d__11` nas linhas 6–41 (**só 3 campos, sem
   display class**); factory `FollowCamera` linhas 59–60; campos do dono
   `_skiDropArea`/`_camera`/`_cameraScrollArea`/`_offsetX`/`_isFollowing`/
   `_levelItem`/`followCoroutine` nas linhas 44–53. Todos os offsets
   conferem com os acessos medidos; números de linha medidos diretamente.
   `_skiDropArea (+0x20)` e `followCoroutine (+0x48)` são declarados mas
   nunca tocados em MoveNext.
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
| MoveNext: 71 instr., 284 B, arestas, 10 calls | `020007f5/census.json` + `.bin` | `c0f5952a…` / `bb2ba46c…` |
| Desassembly MoveNext (esta rodada) | `020007f5/move-next.asm.txt` | `300c6ebb…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelCameraFollowSking.cs` | `f52f4241…` |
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

Como nos filhos 1–2, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (todos os guardas de nulo).
- **U2** — helper `0x1b8885c` no site de checagem de flag de tipo.
- **U3** — semântica do scheduler Unity; yield nulo = próximo frame é
  comportamento do engine, não observado.
- **U4** — corpo/efeitos de `EvaluateYPosition`; papel do registrador `x2`
  em `op_Inequality`; mutabilidade das guardas entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — convenção de layout de `Vector3` nos registradores (v0/v1/v2)
  e sua consistência com o layout de `LeanTween.move` nos contratos
  irmãos.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (71/71, 10/10, 12/12) e offsets Cpp2IL == acessos
observados. Observação estrutural (não é divergência): o despacho usa
`cmp #2 / b.hs` e os estados 0 e 1 compartilham o corpo — diferente do
padrão `cmp #1 / b.eq + cbnz` dos gêmeos 020007e4/020007e5.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
