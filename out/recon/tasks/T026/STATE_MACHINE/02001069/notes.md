# Notas — T026/STATE_MACHINE/02001069 (sub-lote 19 do lote 4, T026)

Máquina: `<Start>d__2`, typedef 4199, token `0x02001069`,
dono `PWC.Multiplayer.MultiplayerExample`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (328 bytes, SHA `{BIN_SHA[:12]}…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **82/82 endereços alcançáveis, 12/12 calls, arestas taken idênticas (9/9, strict; RET 0x20e2584 separado)** ao `census.json` (SHA `{CENSUS_JSON_SHA[:12]}…`). Janela `0x20e2440..0x20e2588`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Guarda one-time-init: byte `[0x44fc000+0xb7e]` (`tbnz` em `0x20e2454`); 4 chamadas `BL 0x1b886e8` em `0x20e2460-0x20e2484` com class pointers de `[0x41ac000+0xbb8]`, `[+0xc90]`, `[+0xb88]`, `[+0xc98]`; byte setado em `0x20e248c`.

   - Despacho: `ldr state` em `0x20e2490`, `cmp #1`, `b.eq 0x20e2540` (estado 1); `cbnz w8 -> 0x20e2574` (qualquer outro estado diferente de 0 → `false`). Estado 0 segue o caminho inicial.

   - Estado 0 (`0x20e24a0`): `state=-1`; `PazuCore.Utils.get_IsEditor()` em `0x20e24ac`; falso → `return false` imediato (T2, sem yield, sem carregar cena). Verdadeiro → null check (T3).

   - Null check (`0x20e24b4`): objeto carregado pela cadeia do slot `0xb88`; `UnityEngine.Object.op_Equality(objeto, null, null)` em `0x20e24ec`; não-nulo → `return false` imediato (T3). Nulo → `LoadScene` (T4).

   - LoadScene + yield (`0x20e24f4`): `SceneManager.LoadScene(valor do slot 0xc98, modo 1)` em `0x20e2524`; `Current = null` em `0x20e2528` (write barrier em `0x20e2534`); `state = 1` em `0x20e2538`; `return true` (T4, único yield).

   - Estado 1 (`0x20e2540`): `state=-1`; `SceneManager.UnloadSceneAsync(valor do slot 0xc98)` em `0x20e2570` com o `AsyncOperation` descartado (não armazenado, não aguardado); `return false` (T5, terminal).

   - Epílogo compartilhado (`0x20e2574-0x20e2584`): `true` só no caminho T4; `false` em T1/T2/T3/T5; único RET em `0x20e2584`.

   - Sem sumidouro de null: não há `BL 0x1b88980` nem null checks nesta janela (U1) — diferente dos irmãos.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 20–54; cada getter precedido por um atributo `[DebuggerHidden]`).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__2` nas linhas 20–54 (2 campos: `<>1__state` +0x10, `<>2__current` +0x18 — sem campo `<>4__this`: a máquina não captura o `this`), factory `Start` nas linhas 75–76 com `[IteratorStateMachine]`; `GetSceneNameToLoad` na linha 69 (stub, **não chamado** nesta janela); `_joinCodeField` linha 57, `_canvas` linha 59 (campos do dono, não da máquina, não referenciados por MoveNext).

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **file_offset** — MoveNext `0x20de440` = vaddr `0x20e2440` menos 0x4000, delta pinado pelos metadata_targets DO PRÓPRIO filho: `get_IsEditor` vaddr `0x1ca6610` → file_offset `0x1ca2610` (call em `0x20e24ac`); `op_Equality` `0x3ccb8d8` → `0x3cc78d8` (`0x20e24ec`); `LoadScene` `0x3cdc214` → `0x3cd8214` (`0x20e2524`); `UnloadSceneAsync` `0x3cdc65c` → `0x3cd865c` (`0x20e2570`). Não copiado de irmão; não provado por ELF header (libil2cpp.so ausente).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 82 instr. (censo), 328 B, arestas, 12 calls (censo) | `census.json` + `census.bin` | `{CENSUS_JSON_SHA[:12]}…` / `{BIN_SHA[:12]}…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `{ASM_SHA[:12]}…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `{OWNER_SHA[:12]}…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `{SPEC_SHA[:12]}…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Sem sumidouro de null nesta janela: a máquina não faz null checks; comportamento com receiver nulo vive dentro dos callees, não medido.
- **U2** — Identidades dos statics: as 4 classes do lazy-init, o objeto comparado por `op_Equality` (cadeia do slot `0xb88`) e o nome de cena passado a `LoadScene`/`UnloadSceneAsync` (slot `0xc98`). `GetSceneNameToLoad()` não é chamado aqui — nenhuma ligação com o slot `0xc98` é provada.
- **U3** — Semântica do scheduler Unity do yield null (um frame) e do StartCoroutine.
- **U4** — Corpos de `get_IsEditor`, `op_Equality`, `LoadScene`, `UnloadSceneAsync`; identidades exatas do nome de cena e do objeto comparado.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b8885c (class-init check), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; corpo de `GetSceneNameToLoad()` também não medido.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: os 4 slots ([0x41ac000+0xbb8], [0x41ac000+0xc90], [0x41ac000+0xb88], [0x41ac000+0xc98]) lidos como class pointers e, dereferenciados, como valores.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- O `AsyncOperation` de `UnloadSceneAsync` é descartado na mesma chamada que inicia o unload: a máquina não aguarda nem observa o término do unload.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
