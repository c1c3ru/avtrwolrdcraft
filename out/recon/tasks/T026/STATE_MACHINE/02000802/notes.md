# Notas — T026/STATE_MACHINE/02000802 (filho 4/20 do sub-lote 3)

Máquina: `<Changing>d__20`, typedef 2048, token `0x02000802`,
dono `Game.Level.LevelItemsChangerItemHandler`. Base: fila revisão 1919, main
HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (628 bytes,
   SHA `0cceca8e1d38f3dc30a589a2825cb4f01b59055c26f6f059d2e8718196b915fe`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `bf55c6004c33c053c2bfb994a608637ff799488e19ed5c51b1bb804b7391e430`).
   Cruzamento com o censo: **157/157 endereços alcançáveis, 23/23 calls,
   19/19 taken edges idênticos** ao `census.json` (SHA
   `6d21788220d85c38c2480bdf21e705fe3ff009ea69808ffb0d9ce6439b257178`).
   Janela `0x1e2576c..0x1e259e0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x1e257d0`, `cmp #1`, `b.eq 0x1e25824`
     (estado 1), `cbnz -> 0x1e259c4` (qualquer outro estado → `false`).
     Um local de pilha em `[sp,#8]` é zerado no prólogo (`0x1e257cc`) e
     depois recebe o out-parameter da chamada `0x24f17fc`.
   - Estado 0: `state=-1` em `0x1e257e4`; `WaitForSeconds(10.0f)` —
     literal `10.0f` (`fmov` em `0x1e257f8`, igual à constante
     `CHANGING_TIME = 10` do .cs, linha 54) — em `Current +0x18`,
     `state = 1`, `return true`. Único yield da máquina.
   - Estado 1: `state=-1` em `0x1e2582c`; `DestroyGeneric(_changingItem)`;
     índice `_changingItemIndex` com **bounds check** (`cmp` + `b.hs`
     para o helper `0x1b88988`, segundo wrapper da faixa `0x1b88980`);
     `Spawn(_resultItemsReference[índice])`; chamada virtual em
     `_changingItem` (`BLR 0x1e258b4`, `w1=1`, alvo desconhecido);
     `op_Inequality(resultado do Spawn, null)` falso → `return false`;
     chamada não resolvida `0x24f17fc` (estilo TryGet, out `[sp,#8]`,
     ponteiro de tipo) falso → `return false`.
   - Continuação: chamada virtual no objeto out (`BLR 0x1e25924`,
     `x1=_dropArea`); `PlayVanishEffect(objeto, null, null, 0, 0, 0, 0, 0, 0, 0)`;
     `IsNullOrWhiteSpace(_changedItemSound)`; se o nome for nulo/branco,
     pula o bloco de som; senão `SoundManager.Play(manager, nome, 1.0f,
     1.0f, 0, 0, 0, 0, null)`.
   - Final: se `_finishChangingEvent` for nulo → MoveNext retorna `w0`
     **como está** (o bool de `IsNullOrWhiteSpace` ou de
     `SoundManager.Play`) — com `state=-1`, o que significa um tick extra
     do scheduler; a intenção não está estabelecida (U4). Se não for
     nulo → `UnityEvent.Invoke` e `return false`.
   - Guardas de nulo: todos os `cbz` convergem para o helper `0x1b88980`
     (`0x1e259d8`); o bounds check usa `0x1b88988` (`0x1e259dc`).
   - Checagem de flag de tipo: 3 sites chamam `0x1b8885c`
     (`0x1e2584c`, `0x1e258cc`, `0x1e25938`).
3. **Cpp2IL** — `LevelItemsChangerItemHandler.cs` (2.774 bytes, SHA
   `defa5a02cf543e7d6b9fb92f1fecb3d8d50c407e5eaa1c0124195874d59a2351`,
   re-verificado): classe `d__20` nas linhas 17–52 (só 3 campos, sem
   display class); factory `Changing` linhas 79–80; `CHANGING_TIME = 10`
   linha 54; campos do dono nas linhas 56–73. Todos os offsets conferem
   com os acessos medidos; números de linha medidos diretamente.
   `_startChangingEvent`, `_stopChangingEvent`, `_changingItemsReference`
   e `_door` são declarados mas nunca tocados em MoveNext.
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
| MoveNext: 157 instr., 628 B, arestas, 23 calls | `02000802/census.json` + `.bin` | `6d217882…` / `0cceca8e…` |
| Desassembly MoveNext (esta rodada) | `02000802/move-next.asm.txt` | `bf55c600…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelItemsChangerItemHandler.cs` | `defa5a02…` |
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

Como nos filhos 1–3, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helpers `0x1b88980` (nulos) e `0x1b88988` (bounds check, segundo
  wrapper da mesma faixa).
- **U2** — helper `0x1b8885c` nos 3 sites de checagem de flag de tipo.
- **U3** — semântica do scheduler Unity; espera de 10s com escala.
- **U4** — alvos/efeitos da chamada `0x24f17fc`, das duas chamadas
  virtuais, de `Spawn`/`PlayVanishEffect`/`SoundManager.Play`, e a
  semântica do retorno `w0` como está com `state=-1`.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — tipo/valor de retorno de `SoundManager.Play`.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (157/157, 23/23, 19/19) e offsets Cpp2IL == acessos
observados.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- Ponto de atenção para a revisão: o retorno condicional `w0` como está
  (T5) quando `_finishChangingEvent` é nulo — o valor retornado pode ser
  `true` com `state=-1`; o efeito observável (um tick extra do scheduler)
  está registrado, mas a intenção não foi estabelecida.
