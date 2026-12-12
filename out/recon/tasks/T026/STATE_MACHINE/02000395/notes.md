# Notas — T026/STATE_MACHINE/02000395 (sub-lote 16 do lote 4, T026)

Máquina: `<Start>d__35`, typedef 915, token `0x02000395`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (300 bytes, SHA `9f4cdaa53aa6babee580050b9a76a6936fdb2a682942c468c41ff6a391ee249b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **75/75 endereços alcançáveis, 12/12 calls, arestas taken idênticas (13/13)** ao `census.json` (SHA `8757434a7a9629e0064a115e0d7076b85ebb69547c6ec973bd411534966846b2`). Janela `0x1cf68ac..0x1cf69d8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cf68d8`, `cmp #2` → estado 2 (`0x1cf6964`), `cmp #1` → estado 1 (`0x1cf6998`), `cbnz -> 0x1cf6990` (qualquer outro estado → `false`). É a única das cinco máquinas do sub-lote com TRÊS estados. Há uma guarda lazy-init (1 call, `0x1cf68cc`) antes do despacho.

   - Estado 0 (`0x1cf68f4`): `state=-1`; cadeia de deref a partir do estático `[0x41ae000+0x5d0]` (`0x1cf68fc`–`0x1cf6914`: `[x8]`, `[x8,#0xb8]`, `[x8]`, `[x8,#0x28]`) até um objeto não identificado cujo flag byte em `+0x73` é lido em `0x1cf691c`; se o flag é 0, `return false` sem fazer nada; se é 1, chama `LoadTimerDurationLimit()` em `0x1cf692c`, `LoadTimerLimitInterval()` em `0x1cf6934`, `LoadTimer()` em `0x1cf693c` e `GetTimeLimitData()` em `0x1cf6944`, e entrega o `IEnumerator` retornado como `Current` (0x1cf6948, write barrier em 0x1cf6954); `state=1`, `return true` — yield estado 1 com o enumerador aninhado.

   - Estado 1 (`0x1cf6998`): `state=-1`; chama `GetDeviceTime()` em `0x1cf69a8` e entrega o `IEnumerator` retornado como `Current` (0x1cf69ac, write barrier em 0x1cf69b8); `state=2`, `return true` — yield estado 2 com o enumerador aninhado.

   - Estado 2 (`0x1cf6964`): `state=-1`; `IsDayPassed()` em `0x1cf6974`: se falso, `return false` sem mais trabalho; se verdadeiro, `_timer = 0` (`0x1cf6980`), `SaveTimer()` em `0x1cf6984` e `SaveDeviceTime()` em `0x1cf698c`; conclusão (`return false`, `state` fica -1, `Current` nunca limpo). Não há invoke de delegate, `StartTimer` ou `StopCoroutine` neste estado, nem checagem de `IsConnectionError`.

   - Sumidouro: 5 `cbz` → `BL 0x1b88980` em `0x1cf69d4` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 205, 210, 213, 216, 219).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__35` nas linhas 186–221 (3 campos, sem `<>8__1`: `<>4__this` +0x20), factory `Start` nas linhas 430–431 com `[IteratorStateMachine]`; campo do dono usado: `_timer` +0x34 (linha 287).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 75 instr. (censo), 300 B, arestas, 12 calls (censo) | `census.json` + `census.bin` | `8757434a…` / `9f4cdaa5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `3aa3e038…` (capstone 5.0.7) |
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

Nenhuma contra o censo: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Referências cruzadas medidas: o alvo `GetTimeLimitData` (vaddr `0x1cf52f0`) é o método-factory da máquina irmã 02000392 (`<GetTimeLimitData>d__37`), e o alvo `GetDeviceTime` (vaddr `0x1cf55d8`) é o método-factory da máquina irmã 02000391 (`<GetDeviceTime>d__39`), cujos MoveNext são cobertos pelos contratos daqueles filhos, não por este. Ausências medidas (não são divergências): nenhum alocador, guard helper ou invoke de delegate nesta janela; só 1 lazy-init e 2 write barriers.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Objeto de gate e flag não identificados: o objeto alcançado a partir do estático `[0x41ae000+0x5d0]` e o significado do seu flag byte em `+0x73`, mais a classe inicializada por 0x1b886e8. Não há alvo de chamada `BL`/`BLR` sem metadados nesta janela.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados; em particular, como a Unity conduz os dois enumeradores aninhados entregues como `Current` (GetTimeLimitData em T2, GetDeviceTime em T3).

- **U4** — Corpos dos callees gerenciados (LoadTimerDurationLimit, LoadTimerLimitInterval, LoadTimer, GetTimeLimitData, GetDeviceTime, IsDayPassed, SaveTimer, SaveDeviceTime); em particular o que os três métodos Load* carregam, o que `IsDayPassed` compara e o que `SaveTimer`/`SaveDeviceTime` persistem.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init) e 0x1b88694 (write barrier). Não há chamada a alocador (0x1b88970) ou guard helper (0x1b8885c) nesta janela.

- **U7** — Efeito de Dispose, StopCoroutine DESTA máquina, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. Os enumeradores aninhados entregues ficam como `Current` em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: a que objeto pertence o flag de gate e o que ele significa, o que os três métodos Load* carregam, o que `IsDayPassed` compara e o que `SaveTimer`/`SaveDeviceTime` persistem ou agendam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure. Os enumeradores aninhados entregues em T2/T3 pertencem aos filhos irmãos 02000392 (GetTimeLimitData) e 02000391 (GetDeviceTime) e são cobertos pelos contratos deles, não por este.
