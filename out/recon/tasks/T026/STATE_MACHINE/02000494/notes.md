# Notas — T026/STATE_MACHINE/02000494 (sub-lote 18 do lote 4, T026)

Máquina: `<PlayVideoCoroutine>d__13`, typedef 1170, token `0x02000494`,
dono `PazuCore.PazuCoreAddressables.AFC.AFCVideoComponentBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (248 bytes, SHA `7a2565e645c6…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **62/62 endereços alcançáveis, 10/10 calls, arestas taken idênticas (6/6, strict; RET 0x1d35e94 separado)** ao `census.json` (SHA `53b186a28e5a…`). Janela `0x1d35da4..0x1d35e9c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d35de8`, `cmp #1` → estado 1 (`0x1d35e6c`), `cbnz -> 0x1d35e88` (qualquer outro estado → `false`). Só existem os estados 0 e 1 (sem `cmp #2`). Guarda lazy-init de 3 classes antes do despacho (`0x1d35dc4-0x1d35ddc`, byte `[x20,#0x33b]`).

   - Estado 0 (`0x1d35dfc`): `state=-1`; constrói o delegate `Func<bool>` (`b__13_0`, helper `0x2b2b114` em `0x1d35e2c`); `new WaitUntil(delegate)` em `0x1d35e4c`; `Current` = WaitUntil, `state=1`, `return true`. Sem conclusão condicional no estado 0.

   - Estado 1 (`0x1d35e6c`): `state=-1`; null-checks em `this` e `_videoPlayer` (+0x30); `VideoPlayer.Play` em `0x1d35e84`; `return false`. Não há segundo yield.

   - Sumidouro (T5): 2 `cbz` → `BL 0x1b88980` em `0x1d35e98` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 12–38; getters com hint `//Length: 8` nas linhas 15, 21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__13` nas linhas 6–40 (3 campos: `<>4__this` +0x20), factory `PlayVideoCoroutine` nas linhas 77–78 com `[IteratorStateMachine]`; predicado `b__13_0` na linha 61; `_videoPlayer` na linha 44 (+0x30).

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 62 instr. (censo), 248 B, arestas, 10 calls (censo) | `census.json` + `census.bin` | `53b186a28e5a…` / `7a2565e645c6…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `54f3cd280514…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c1ef3b3c1723…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos.
- **U2** — Helper de ctor do delegate 0x2b2b114, identidades das 3 classes do lazy-init e o conteúdo do slot estático compartilhado [0x41b4000+0x758].
- **U3** — Semântica do scheduler Unity do yield `WaitUntil` e do StartCoroutine.
- **U4** — Corpos de `WaitUntil..ctor`, `VideoPlayer.Play` e do predicado `b__13_0`; em particular o que o `WaitUntil` espera.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: o slot compartilhado [0x41b4000+0x758] e os statics de classe do delegate/`WaitUntil`.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
