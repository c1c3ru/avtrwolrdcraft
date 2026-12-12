# Notas — T026/STATE_MACHINE/02000221 (sub-lote 15 do lote 4, T026)

Máquina: `<StartNoneAnimation>d__22`, typedef 543, token `0x02000221`,
dono `PazuCore.ScreenLoader`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (332 bytes, SHA `6ae49feb274d1be98c69010dc60cff19624ee2367eeec9a6f36d11ff12d4bc8f`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **83/83 endereços alcançáveis, 16/16 calls, arestas taken idênticas (7/7)**, RET 1/1, ao `census.json` (SHA `3eb54eb8002495d21244cf8b4feb80b069471c0fe8a658c04c9c4392de7183b3`). Janela `0x1cabbd4..0x1cabd20`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cabc24`, `cmp #1` → estado 1 (`0x1cabcd4`), `cbnz -> 0x1cabd0c` (qualquer outro estado → `false`). Guarda lazy-init de 4 classes antes do despacho (`0x1cabbf4-0x1cabc18`, flag byte `[x20,#0xd37]`).

   - Estado 0 (`0x1cabc34`): `state=-1`; aloca `<>c__DisplayClass22_0` e guarda `async` (+0x20) no campo `+0x10` da closure; aloca o delegate `Func<bool>` (helper `0x2b2b114`, ponteiro de método com double-deref do slot estático `[0x41af000+0xa70]`, presumido `b__0`, não provado); aloca `WaitUntil` e chama `WaitUntil..ctor(delegate)`; `Current = WaitUntil` (+0x18, com write barrier); `state=1` (via `stur [x19,#-8]` após o writeback pré-indexado de `+0x18`); `return true`.

   - Estado 1 (`0x1cabcd4`): `state=-1`; `<>4__this` (+0x28) com null-check; `getCurrentCanvas()` → `nextCanvas` (+0x30, com write barrier); `DidEndLoadingScreen()`; `IsLoadingScreen = false` (+0x20 de `<>4__this`); `return false`. Sem yield neste caminho; `Current` nunca é limpo.

   - Sumidouros: 2 `cbz` → `BL 0x1b88980` em `0x1cabd1c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 51–65; getters com hint `//Length: 8` nas linhas 41/47 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__22` nas linhas 31–67 (4 campos: `async` +0x20, `<>4__this` +0x28), factory `StartNoneAnimation` nas linhas 188–189 com `[IteratorStateMachine]`; display class `<>c__DisplayClass22_0` (linhas 6–14: `async` +0x10; `b__0` linha 12). `ScreenLoader` tem `nextCanvas` +0x30 e `<IsLoadingScreen>k__BackingField` +0x20 — ambos escritos pelo estado 1.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 83 instr. (censo), 332 B, arestas, 16 calls (censo) | `census.json` + `census.bin` | `3eb54eb8…` / `6ae49feb…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `_evidence.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `20620222…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

Observação (não é divergência): o estado 1 grava o resultado de `getCurrentCanvas()` no campo `nextCanvas` (+0x30 de `<>4__this`) — a gravação está medida; o sentido dessa atribuição no jogo não está (U10).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 2 caminhos de null desta máquina.

- **U2** — Alvo sem metadados 0x2b2b114 (construtor de delegate), o ponteiro de método com double-deref do slot `[0x41af000+0xa70]` (presumido `b__0`, não provado) e as identidades das 4 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity para `yield return new WaitUntil(predicate)` e StartCoroutine — duração, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (WaitUntil..ctor, getCurrentCanvas, DidEndLoadingScreen, predicado b__0); em particular o que b__0 verifica — presumido `async.isDone`, NÃO provado.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. WaitUntil, delegate e closure ficam no lugar em todos os caminhos de saída.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se limpar), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (blocker do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, generics, contratos de scheduler) está fora deste recorte.

- **U10** — Identidades estáticas e significados: qual classe cada slot estático guarda, o que o byte de flag de init guarda, e a tensão de nomes entre o callee (`getCurrentCanvas`) e o campo destino (`nextCanvas`, +0x30).

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
