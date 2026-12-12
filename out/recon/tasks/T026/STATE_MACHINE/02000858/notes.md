# Notas — T026/STATE_MACHINE/02000858 (filho 5/20 do sub-lote 3)

Máquina: `<SyncPosition>d__5`, typedef 2134, token `0x02000858`,
dono `Game.Level.LevelZiplineSeat`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (924 bytes,
   SHA `7dca7da23f846249255c908f50c436a756213000dc0796b73119c41d6e808b37`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `3f1e7398e6886cd12d60fba32a9007c98c5933c5ea7aafc6f9dfcf656a746520`).
   Cruzamento com o censo: **231/231 endereços alcançáveis, 20/20 calls,
   31/31 taken edges idênticos** ao `census.json` (SHA
   `40cd979323c57779b229ac0622bc41fe7af60fc2256c881f6e1f492bc7742cb9`).
   Janela `0x1e39f0c..0x1e3a2a8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Despacho `sub #1 / cmp #2 / b.hs` — estados 1 e 2 caem no **mesmo**
     corpo (`0x1e39f3c`); estado 0 vai ao bloco de init (`0x1e3a0c4`,
     `cbnz` não ramifica); estado >= 3 retorna `false` direto.
   - Init (estado 0): `state=-1`; byte `+0x39 = 1`; guarda de init
     lazy (GOT `0xb98`, flag `0xacf`); `<worldSpaceOffset>5__2 (+0x28)` =
     Vector2 estático dos static fields do tipo; se o byte `+0x61`
     estiver setado, o offset é recalculado
     (`GetPointerPositionForDrag` − `get_position` do transform
     `+0x68`), com x zerado se o byte `+0x100` estiver setado e y
     zerado se o byte `+0x101` estiver setado; depois cai no corpo
     compartilhado.
   - Corpo compartilhado: `state=-1` em `0x1e39f40` **antes** de
     qualquer guarda; se o byte `+0xb0 == 0`, yield antecipado com
     `state = 1` (T4). Senão: `GetPointerPositionForDrag` → v8/v9;
     subtrai `<worldSpaceOffset>5__2` se o byte `+0x61` estiver
     setado; call virtual vtable `+0x2c8` com (ponteiro + campo
     `+0x58`); se o byte `+0x60` estiver setado, suavização
     `v0 = atual + (alvo − atual) * clamp(deltaTime * 15, 0, 1)`;
     se o float `+0x70 > 0` e a distância ao Vector2 `+0x3c`
     exceder o limite, `s0 -= fator * (distância − limite)` (o
     fator é `diff.x / distância` ou um float estático; a correção
     vale só para `s0`); duas chamadas `get_position` com resultado
     descartado (bytes `+0x74`/`+0x75`); clamp de x em
     `[_minXPosition, _maxXPosition]` — **NaN medido: propaga para
     `s10 = NaN`** (o clamp não sanitiza NaN); `EvaluateYPosition`
     (`_moveArea`, x clampado) → y; call virtual `+0x2d8`;
     `set_position` com `Vector3(x clampado, eval, 0.0f)`; call
     virtual `+0x2e8` com a posição do ponteiro; yield `Current =
     null`, `state = 2`, `return true`.
   - Não há `WaitForSeconds` nem objeto de espera nesta janela.
   - Checagem de flag de tipo: 2 sites chamam `0x1b8885c` quando a
     palavra em `[type,#0xe0]` é zero (mesmo tipo, GOT `0xe80`).
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e3a2a4`).
   - **Na janela medida a coroutine nunca completa sozinha**: só o
     despacho de estado >= 3 retorna `false`; o fim depende de
     StopCoroutine/destruição do host (externo, U3/U7).
3. **Cpp2IL** — `LevelZiplineSeat.cs` (2.233 bytes, SHA
   `399af683ce81781c0ea4df3a67a9d04ff3ac66d227a76805333969b2d29943c0`,
   re-verificado): classe `d__5` nas linhas 6–41 (**4 campos, sem
   display class**); factory `SyncPosition` linhas 73–74; campos do
   dono `_moveArea`/`_soundPlayer`/`_minXPosition`/`_maxXPosition`
   nas linhas 45–49. Todos os offsets conferem com os acessos
   medidos; números de linha medidos diretamente.
   `_soundPlayer (+0x118)` é declarado mas nunca tocado em MoveNext.
   Os campos de base (`+0x39`/`+0x3c`/`+0x58`/`+0x60`/`+0x61`/`+0x68`/
   `+0x70`/`+0x74`/`+0x75`/`+0xb0`/`+0x100`/`+0x101`) **não** estão
   neste `.cs` — pertencem a `DragDropItemBase`, cujo `.cs` não faz
   parte da evidência deste filho; seus nomes são unknowns (U4),
   não foram adivinhados.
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
| MoveNext: 231 instr., 924 B, arestas, 20 calls | `02000858/census.json` + `.bin` | `40cd9793…` / `7dca7da2…` |
| Desassembly MoveNext (esta rodada) | `02000858/move-next.asm.txt` | `3f1e7398…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelZiplineSeat.cs` | `399af683…` |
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

Como nos filhos 1–4, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (todos os guardas de nulo).
- **U2** — helper `0x1b8885c` em 2 sites de checagem de flag de tipo
  (mesmo tipo, GOT `0xe80`).
- **U3** — semântica do scheduler Unity; yield nulo = próximo frame é
  comportamento do engine, não observado.
- **U4** — 3 calls virtuais sem alvo, `EvaluateYPosition` e
  `GetPointerPositionForDrag` sem corpo, 2 `get_position` com
  resultado descartado, floats estáticos sem valor lido, 11 campos
  de base sem nome.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido; a coroutine não completa sozinha.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — convenção de layout de `Vector3` nos registradores (v0/v1/v2);
  NaN do `fmin` na suavização não modelado; valores estáticos não lidos.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (231/231, 20/20, 31/31) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): o despacho usa
`sub #1 / cmp #2 / b.hs` com estados 1 e 2 no mesmo corpo e init no
estado 0 — como o 020007f5; há **dois** estados de yield (1 antecipado,
2 completo); duas chamadas `get_position` têm o resultado descartado
na janela medida; a correção de overshoot vale só para `s0`; o clamp
de x **não sanitiza NaN** (medido instrução por instrução).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
