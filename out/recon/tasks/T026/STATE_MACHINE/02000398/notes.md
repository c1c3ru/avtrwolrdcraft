# Notas — T026/STATE_MACHINE/02000398 (sub-lote 17 do lote 4, T026)

Máquina: `<DestroyErrorMessageIfNeeded>d__8`, typedef 918, token `0x02000398`,
dono `PazuCore.AF.TimeLimit.TimeLimitManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (364 bytes, SHA `33ace2185e4a8d62fe01fdfd518a1720d1eb2ba7e7daf04005824f76a7cf2bbf`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **91/91 endereços alcançáveis, 10/10 calls, arestas taken idênticas (16/16)** ao `census.json` (SHA `2af6078b82c27ad9a4002f629a8e0d31a09868edc2fd07dfc803ce9a81f377a3`). Janela `0x1cf7448..0x1cf75b4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: guarda lazy-init (`0x1cf7454-0x1cf7474`, classe do static `0x41ac000+0xbb8`); `ldr state` em `0x1cf7478`, `cmp #1` → estado 1 (`0x1cf74d0`), `cbnz -> 0x1cf759c` (qualquer outro estado → `false`).

   - Estado 0 (`0x1cf748c`): `state=-1`; null-check de `<>4__this`; `_errorMessage` (+0x78) via `op_Equality` em `0x1cf74c0` — nulo → conclusão (`return false`); não-nulo → `<timeoutTimer>5__2` = 0.0 e junta a continuação.

   - Estado 1 (`0x1cf74d0`): `state=-1`; junta a continuação.

   - Continuação (`0x1cf74d8`, estados 0/1): guarda lazy-init #2 (`0x1cf74d8-0x1cf74f4`, classe do static `0x41ae000+0xec0`); objeto via cadeia GOT (`0x1cf74f8-0x1cf7508`); flag em `[x8,#0x20]` — setada → caminho do timer; limpa → caminho de destruição.

   - Timer (`0x1cf7518`): `timer += Time.get_deltaTime()` (`0x1cf7520`); `timer >= 3.0f` → conclusão (`return false`); senão yield estado 1 (`Current=null`, `state=1`, `return true`).

   - Destruição (`0x1cf7554`): null-check de `<>4__this`; `_errorMessage` via `op_Inequality` em `0x1cf7580` — nulo → conclusão; não-nulo → chamada virtual `blr x9` em `0x1cf7598` (`[vtable,#0x178]`) e conclusão (`return false`).

   - Sumidouro: 4 `cbz` → `BL 0x1b88980` em `0x1cf75b0` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (MoveNext na linha 28; stubs nas linhas 26, 31, 34, 37, 40).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 6–42 (4 campos: `<>4__this` +0x20, `<timeoutTimer>5__2` +0x28), factory `DestroyErrorMessageIfNeeded` nas linhas 60–61 com `[IteratorStateMachine]`; campo `_errorMessage` +0x78 na linha 46.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 91 instr. (censo), 364 B, arestas, 10 calls (censo) | `census.json` + `census.bin` | `2af6078b…` / `33ace218…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `516aa023…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `8906c243…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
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

- **U2** — Alvos de chamada sem metadados e o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8 e do objeto da cadeia GOT cuja flag +0x20 decide o caminho de destruição.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (op_Equality, get_deltaTime, op_Inequality) e do método virtual invocado por `blr` em `0x1cf7598` ([vtable,#0x178] sobre `_errorMessage`); em particular qual método destrói a mensagem de erro — presumido pelo nome da máquina e pela forma da chamada, NÃO provado.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier) e 0x1b8885c (pre-call guard).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O timer e a mensagem de erro ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: qual objeto a cadeia GOT carrega, o que sua flag +0x20 significa, e quais classes os dois guards lazy-init inicializam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
