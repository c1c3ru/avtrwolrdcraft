# Notas — T026/STATE_MACHINE/02000391 (sub-lote 16 do lote 4, T026)

Máquina: `<GetDeviceTime>d__39`, typedef 911, token `0x02000391`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (680 bytes, SHA `292bc3eb7b0f196e8c20308cf0d31a6051317b9bad65b9ae0d475b8eadd9e9fc`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **170/170 endereços alcançáveis, 26/26 calls, arestas taken idênticas (22/22)** ao `census.json` (SHA `6473d28b53c62639dcfc094662329218a15bdf0deb13460553d85e5dd83a23c2`). Janela `0x1cf606c..0x1cf6314`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cf60e8`, `cmp #2` → estado 2 (`0x1cf6150`), `cmp #1` → estado 1 (`0x1cf615c`), `cbnz -> 0x1cf62d8` (qualquer outro estado → `false`). Guarda lazy-init de 7 classes antes do despacho (`0x1cf6094-0x1cf60dc`).

   - Estado 0 (`0x1cf6100`): `state=-1`; aloca `<>8__1` (`<>c__DisplayClass39_0`, +0x28) e copia `<>4__this` (+0x20) para `closure+0x18`; junta a continuação compartilhada em `0x1cf6164`.

   - Continuação (`0x1cf6164`, estados 0/1): guarda `0x1b8885c` + lazy-init; flag booleana não identificada (`0x1cf61b0-0x1cf61b8`) — se setada, yield estado 1 (`Current=null`, `state=1`, `return true`); se limpa, `CanUseCloud` em `0x1cf61e8` — se falso, conclusão (`return false`); se verdadeiro, monta o request, chama `SendOperation` em `0x1cf62c4` e checa `isDone`.

   - Estado 2 (`0x1cf6150`): `state=-1`; re-check de `closure.isDone` (+0x20) em `0x1cf62c8`: `== 0` → yield estado 2 (`Current=null`, `state=2`); `!= 0` → conclusão (`return false`).

   - Sumidouro: 6 `cbz` → `BL 0x1b88980` em `0x1cf6310` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 52, 57, 60, 63, 66; getters com hint `//Length: 8` nas linhas 42/48 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__39` nas linhas 32–68 (4 campos: `<>4__this` +0x20, `<>8__1` +0x28), factory `GetDeviceTime` nas linhas 371–372 com `[IteratorStateMachine]`; display class `<>c__DisplayClass39_0` (linhas 19–29: `op` +0x10, `<>4__this` +0x18, `isDone` +0x20; `b__0` linha 27).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 170 instr. (censo), 680 B, arestas, 26 calls (censo) | `census.json` + `census.bin` | `6473d28b…` / `292bc3eb…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `86c48ee3…` (capstone 5.0.7) |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Alvos de chamada sem metadados (0x28f8fa8, 0x28802a0), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8, do objeto da flag de gate e da string `op`.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (CanUseCloud, SendOperation, helpers não identificados, callback `b__0`); em particular o que seta `isDone` — o loop de espera só termina se esse callback (ou outro escritor) o setar, o que é presumido pelo nome do campo e pela lógica de espera, NÃO provado.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. A closure alocada e o request em voo ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: o que a string `op` diz, qual classe de request é alocada e qual é seu argumento de factory, para qual método o delegate de callback aponta, e a que objeto pertence a flag de gate.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
