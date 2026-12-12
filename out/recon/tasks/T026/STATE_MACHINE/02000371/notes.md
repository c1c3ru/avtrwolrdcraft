# Notas — T026/STATE_MACHINE/02000371 (sub-lote 16 do lote 4, T026)

Máquina: `<OfflineTimer>d__10`, typedef 879, token `0x02000371`,
dono `PazuCore.PazuCloud.PazuCloudOfflineManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (248 bytes, SHA `c0c1d775fb78…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **62/62 endereços alcançáveis, 10/10 calls, arestas taken idênticas (7/7)** ao `census.json` (SHA `8cd5ac6ae6fc…`). Nenhuma instrução, call ou aresta extra no desassembly linear. Janela `0x1cee3e8..0x1cee4e0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Entrada + guarda lazy-init (`0x1cee3e8-0x1cee414`): `x19 = x0`; flag byte em `[x20,#0x34]` (`x20` = adrp `0x44fa000`); se setado, `tbnz` em `0x1cee3fc` pula a guarda; senão 1 `BL 0x1b886e8` (classe de `[0x41ac000+0xf80]`) e flag setada.

   - Despacho (`0x1cee414-0x1cee42c`): `state` em `0x1cee414`, `<>4__this` em `0x1cee418`; `cmp #2` → estado 2 (`0x1cee49c`), `cmp #1` → estado 1 (`0x1cee49c`), `cbnz -> 0x1cee4cc` (qualquer outro estado, incl. -1, → `false`). Estado 0 cai em `0x1cee430`.

   - Estado 0 (`0x1cee430-0x1cee498`): `state=-1`; aloca e constrói `WaitForSeconds(60.0)` (`BL 0x1b88970` em `0x1cee444`, `BL 0x3cd11cc` em `0x1cee458`, `s0 = 60.0f`) e guarda em `Current` (+0x18) com write barrier em `0x1cee468`; aloca e constrói `WaitForSeconds(3.0)` (`BL 0x1b88970` em `0x1cee470`, `BL 0x3cd11cc` em `0x1cee480`) e guarda em `<wait>5__2` (+0x28) com write barrier em `0x1cee490`; `w8 = 1`, yield pela cauda compartilhada.

   - Retomada, estados 1 e 2 (`0x1cee49c-0x1cee4bc`): `state=-1`; `cbz x0, 0x1cee4dc` (se `<>4__this` nulo → sumidouro `BL 0x1b88980`); `CheckOffline` (`BL 0x1cedce4` em `0x1cee4a8`); `Current = <wait>5__2` (o `WaitForSeconds(3.0)`) com write barrier em `0x1cee4b8`; `w8 = 2`, yield pela cauda compartilhada. **Cada retomada re-executa `CheckOffline` e re-entrega o mesmo objeto de 3s — o estado 2 é um self-loop: após a primeira espera de 60s, a máquina verifica offline a cada 3s indefinidamente; não há caminho de auto-conclusão dentro de MoveNext.**

   - Cauda de yield compartilhada (`0x1cee4c0-0x1cee4d8`): `mov w0,#1`; `str w8,[x19,#0x10]` (estado 1 ou 2); epílogo; `ret` em `0x1cee4d8`; `return true`.

   - Fora de faixa (`0x1cee4cc`): `mov w0,wzr` → epílogo → `return false`. Único caminho de término; nenhum campo é escrito nele.

   - Sumidouro: 1 `cbz` → `BL 0x1b88980` em `0x1cee4dc` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` nas linhas 28 e 34 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `<OfflineTimer>d__10` na linha 18, campos nas linhas 20-23 (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<wait>5__2` +0x28); factory `OfflineTimer` nas linhas 125-126 com `[IteratorStateMachine]`; constantes do dono `OFFLINE_DURATION_LIMIT = 43200` (linha 95) e `TIMER_INTERVAL = 60` (linha 96); `CheckOffline()` na linha 115. O valor 60.0f é igual a `TIMER_INTERVAL`; essa identificação é consistente, não provada (U10). O 3.0f não tem constante nomeada no .cs.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 62 instr. (censo), 248 B, arestas, 10 calls (censo) | `census.json` + `census.bin` | `8cd5ac6ae6fc…` / `c0c1d775fb78…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `886f0f91c91f…` (capstone 5.0.7) |
| Cruzamento censo × desassembly (esta rodada) | `crosscheck.json` | `165d7d5764a0…` |
| Classe/campos/factory/constantes Cpp2IL | `owner.cs` | `fec2b4778a6e…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f1964…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c1695398c0…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145d1b4…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2e099…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null <>4__this path.
- **U2** — Identidade da classe do lazy-init guard (slot estático [0x41ac000+0xf80]).
- **U3** — Unity scheduler semantics dos yields WaitForSeconds e StartCoroutine — sem duração de frame medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Bodies dos callees gerenciados (WaitForSeconds..ctor ×2, CheckOffline).
- **U5** — Full exception regions e complete method bodies (só MoveNext medido, dentro da janela).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale e cancellation — externos a esta máquina. Dispose NÃO pode ser afirmado como single RET aqui. A máquina nunca se completa sozinha (estado 2 em self-loop); a parada depende do scheduler/host externo.
- **U8** — Internal structure da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependency unknowns T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Static identities e float meanings: 60.0f vs TIMER_INTERVAL (consistente, não provado), 3.0f sem constante nomeada, OFFLINE_DURATION_LIMIT não referenciado nesta janela.
- **U11** — Global async/event/coroutine coverage — este contrato cobre exatamente uma máquina.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c1695398c0…`, cópia local verificada da main HEAD `91983211`).
