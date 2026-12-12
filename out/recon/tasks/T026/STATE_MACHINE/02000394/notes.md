# Notas — T026/STATE_MACHINE/02000394 (sub-lote 16 do lote 4, T026)

Máquina: `<OnTimeLimitReachedNotGameplay>d__54`, typedef 914, token `0x02000394`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (152 bytes, SHA `c4943b49e0f5ca3b2286f6e49511b99cbf88806b9fe8f13af93d799075d3ea9a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **38/38 endereços alcançáveis, 6/6 calls, arestas taken idênticas (7/7)** ao `census.json` (SHA `94b16008ae1a8c9c945f4fed77950ed2e873443de32dd94117306f23239f4fea`). Janela `0x1cf67c8..0x1cf6860`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cf67d0`, `cmp #1` → estado 1 (`0x1cf6818`), `cbnz -> 0x1cf684c` (qualquer outro estado → `false`). Não há estado 2 e não há guarda lazy-init antes do despacho.

   - Estado 0 (`0x1cf67e8`): `state=-1`; chama `GetDeviceTime()` em `0x1cf67f8` e entrega o `IEnumerator` retornado como `Current` (0x1cf67fc, write barrier em 0x1cf6808); `state=1`, `return true` — yield estado 1 com o enumerador aninhado.

   - Estado 1 (`0x1cf6818`): `state=-1`; `IsDayPassed()` em `0x1cf6828`: se verdadeiro, `_timer = 0` (`0x1cf6834`) e `SaveTimer()` em `0x1cf6838`. Depois, se `IsConnectionError` não estiver setado, `SaveDeviceTime()` em `0x1cf6848`; conclusão (`return false`, `state` fica -1, `Current` nunca limpo). Não há invoke de delegate, `StartTimer` ou `StopCoroutine` nesta máquina (diferença medida contra a irmã 02000393).

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cf685c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 167, 172, 175, 178, 181; getters com hint `//Length: 8` nas linhas 157/163 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__54` nas linhas 148–183 (3 campos, sem `<>8__1`: `<>4__this` +0x20), factory `OnTimeLimitReachedNotGameplay` nas linhas 402–403 com `[IteratorStateMachine]`; campos do dono usados: `_timer` +0x34 (linha 287), `<IsConnectionError>k__BackingField` +0x20 (linha 282).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 38 instr. (censo), 152 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `94b16008…` / `c4943b49…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `b8bcc3f2…` (capstone 5.0.7) |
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

Nenhuma contra o censo: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Referência cruzada medida: o alvo `GetDeviceTime` (vaddr `0x1cf55d8`) é o método-factory da máquina irmã 02000391 (`<GetDeviceTime>d__39`), cujo MoveNext é coberto pelo contrato daquele filho, não por este. Ausências medidas (não são divergências): nenhum lazy-init, alocador, guard helper, invoke de delegate ou chamada `StopCoroutine`/`StartTimer` nesta janela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Nenhum alvo de chamada sem metadados nesta janela — todos os 6 alvos de `BL` têm metadados no censo ou são helpers de runtime conhecidos (U1/U6). Registrado explicitamente para que a ausência seja verificável; as identidades que restam desconhecidas são as internas aos callees (U4) e os valores que eles comparam/persistem (U10).

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados; em particular, como a Unity conduz o enumerador aninhado `GetDeviceTime` entregue como `Current`.

- **U4** — Corpos dos callees gerenciados (GetDeviceTime, IsDayPassed, SaveTimer, SaveDeviceTime); em particular o que `IsDayPassed` compara e o que `SaveTimer`/`SaveDeviceTime` persistem.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b88694 (write barrier). Não há chamada a lazy-init (0x1b886e8), alocador (0x1b88970) ou guard helper (0x1b8885c) nesta janela.

- **U7** — Efeito de Dispose, StopCoroutine DESTA máquina, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O enumerador `GetDeviceTime` entregue fica como `Current` em todos os caminhos de saída; se algo o limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: o que `IsDayPassed` compara e o que `SaveTimer`/`SaveDeviceTime` persistem ou agendam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure. O enumerador `GetDeviceTime` entregue em T2 pertence ao filho irmão 02000391 e é coberto pelo contrato dele, não por este.
