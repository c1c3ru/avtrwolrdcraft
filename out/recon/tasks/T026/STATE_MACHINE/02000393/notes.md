# Notas — T026/STATE_MACHINE/02000393 (sub-lote 16 do lote 4, T026)

Máquina: `<OnTimeLimitReachedGameplay>d__53`, typedef 913, token `0x02000393`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (296 bytes, SHA `de4847c436880def4a371223c38100b9cfca109ac8d41ca7ffb23feb2d0896b9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **74/74 endereços alcançáveis, 11/11 calls, arestas taken idênticas (12/12)** ao `census.json` (SHA `a1f91b69ca7080e0c8543cad100afe6aee0571e546652d15176fe5288ca7904d`). Janela `0x1cf6654..0x1cf677c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cf6680`, `cmp #1` → estado 1 (`0x1cf66c4`), `cbnz -> 0x1cf6768` (qualquer outro estado → `false`). Não há estado 2 nesta máquina. Guarda lazy-init de 1 classe antes do despacho (`0x1cf6674`).

   - Estado 0 (`0x1cf6694`): `state=-1`; chama `GetDeviceTime()` em `0x1cf66a4` e entrega o `IEnumerator` retornado como `Current` (0x1cf66a8, write barrier em 0x1cf66b4); `state=1`, `return true` — yield estado 1 com o enumerador aninhado.

   - Estado 1 (`0x1cf66c4`): `state=-1`; `IsDayPassed()` em `0x1cf66d4`: se verdadeiro, invoke indireto de delegate (slot +0x10, `0x1cf6700`), `_timer = 0` (`0x1cf6708`), `SaveTimer()` e `StartTimer()`; se falso, `StopCoroutine(_timerCoroutine)` em `0x1cf672c` (se não nulo) e invoke indireto (slot +0x8, `0x1cf6754`). Depois, se `IsConnectionError` não estiver setado, `SaveDeviceTime()` em `0x1cf6764`; conclusão (`return false`, `state` fica -1, `Current` nunca limpo).

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cf6778` (última instrução da janela); efeitos desconhecidos (U1). Os dois checks de null dos delegates (0x1cf66f0, 0x1cf6744) apenas pulam o invoke e continuam — não são sumidouros.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 129, 134, 137, 140, 143; getters com hint `//Length: 8` nas linhas 119/125 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__53` nas linhas 110–145 (3 campos, sem `<>8__1`: `<>4__this` +0x20), factory `OnTimeLimitReachedGameplay` nas linhas 399–400 com `[IteratorStateMachine]`; campos do dono usados: `_timer` +0x34 (linha 287), `_timerCoroutine` +0x38 (linha 288), `<IsConnectionError>k__BackingField` +0x20 (linha 282); eventos estáticos `OnTimeLimitReachedAction` +0x8 (linha 278) e `OnDayPassedGameplayAction` +0x10 (linha 280) — offsets iguais aos slots dos invokes, mas a correspondência NÃO é provada (U10).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido. Note que esta máquina CHAMA `StopCoroutine(Coroutine)` (0x1cf672c) sobre `_timerCoroutine` — parar outra coroutine, não esta.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 74 instr. (censo), 296 B, arestas, 11 calls (censo) | `census.json` + `census.bin` | `a1f91b69…` / `de4847c4…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c093d336…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ddc83c05…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma contra o censo: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Referência cruzada medida: o alvo `GetDeviceTime` (vaddr `0x1cf55d8`) é o método-factory da máquina irmã 02000391 (`<GetDeviceTime>d__39`), cujo MoveNext é coberto pelo contrato daquele filho, não por este.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Alvos dos dois invokes indiretos (`blr x9` em 0x1cf6700 e 0x1cf6754) e o objeto-base alcançado do estático `[0x41ae000+0xec0]`; a identidade da classe inicializada por 0x1b886e8.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados; em particular, como a Unity conduz o enumerador aninhado `GetDeviceTime` entregue como `Current`.

- **U4** — Corpos dos callees gerenciados (GetDeviceTime, IsDayPassed, SaveTimer, StartTimer, SaveDeviceTime, StopCoroutine) e dos dois alvos de delegate; em particular o que `IsDayPassed` compara, o que `SaveTimer`/`StartTimer`/`SaveDeviceTime` persistem ou agendam, e o que os dois invokes notificam.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init) e 0x1b88694 (write barrier). Não há chamada a alocador (0x1b88970) nem a guard helper (0x1b8885c) nesta janela.

- **U7** — Efeito de Dispose, StopCoroutine DESTA máquina, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O enumerador `GetDeviceTime` entregue fica como `Current` em todos os caminhos de saída; se algo o limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: quais delegates os dois `blr` chamam (a coincidência de offsets com os campos estáticos `Action` é sugestiva, mas NÃO provada), o que `IsDayPassed` compara, e o que `SaveTimer`/`StartTimer`/`SaveDeviceTime` persistem ou agendam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure. O enumerador `GetDeviceTime` entregue em T2 pertence ao filho irmão 02000391 e é coberto pelo contrato dele, não por este.
