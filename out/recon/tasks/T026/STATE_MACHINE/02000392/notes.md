# Notas — T026/STATE_MACHINE/02000392 (sub-lote 16 do lote 4, T026)

Máquina: `<GetTimeLimitData>d__37`, typedef 912, token `0x02000392`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (680 bytes, SHA `e7b5f5580197c374b40fb720297513f13dd65fd053593441c52d056f3400c41b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **170/170 endereços alcançáveis, 24/24 calls, arestas taken idênticas (22/22)** ao `census.json` (SHA `0905e815fbbae1868b7b650dc1b909462c7e5822690610cc862516c6680526aa`). Janela `0x1cf6360..0x1cf6608`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cf63dc`, `cmp #2` → estado 2 (`0x1cf645c`), `cmp #1` → estado 1 (`0x1cf6468`), `cbnz -> 0x1cf65b0` (qualquer outro estado → `false`). Guarda lazy-init de 7 classes antes do despacho (`0x1cf6388-0x1cf63d0`).

   - Estado 0 (`0x1cf63f4`): `state=-1`; aloca `<>8__1` (`<>c__DisplayClass37_0`, +0x28) e copia `<>4__this` (+0x20) para `closure+0x18`; checa a flag `_isGetTimeLimitDataRequestInProgress` (+0x44 de `<>4__this`, owner.cs linha 290): se já setada, conclusão (`return false`, sem novo request); se limpa, seta para 1 e junta a continuação em `0x1cf6470`. A flag nunca é limpa dentro da janela (U4/U10).

   - Continuação (`0x1cf6470`, estados 0/1): guarda `0x1b8885c` + lazy-init; flag booleana não identificada (`0x1cf64bc-0x1cf64c4`, byte em `[x8,#0x20]`) — se 0, yield estado 1 (`Current=null`, `state=1`, `return true`); se diferente de 0, monta o request e chama `SendOperation` em `0x1cf659c`, depois checa `isDone`.

   - Estado 2 (`0x1cf645c`): `state=-1`; re-check de `closure.isDone` (+0x20) em `0x1cf65a0`: `== 0` → yield estado 2 (`Current=null`, `state=2`); `!= 0` → conclusão (`return false`).

   - Sumidouro: 7 `cbz` → `BL 0x1b88980` em `0x1cf6604` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 91, 96, 99, 102, 105; getters com hint `//Length: 8` nas linhas 81/87 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__37` nas linhas 71–107 (4 campos: `<>4__this` +0x20, `<>8__1` +0x28), factory `GetTimeLimitData` nas linhas 374–375 com `[IteratorStateMachine]`; display class `<>c__DisplayClass37_0` (linhas 6–16: `op` +0x10, `<>4__this` +0x18, `isDone` +0x20; `b__0` linha 14). Campo do dono `_isGetTimeLimitDataRequestInProgress` +0x44 na linha 290.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 170 instr. (censo), 680 B, arestas, 24 calls (censo) | `census.json` + `census.bin` | `0905e815…` / `e7b5f558…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `95a18618…` (capstone 5.0.7) |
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

Nenhuma contra o censo: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Diferença medida contra o irmão 02000391 (não é divergência de censo): a flag de gate aqui é lida em `[x8,#0x20]` com polaridade invertida (0 → yield estado 1) e esta máquina tem a guarda de re-entrância `_isGetTimeLimitDataRequestInProgress` (+0x44) que 02000391 não tem; 02000391 tem a chamada `CanUseCloud` que esta máquina não tem.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Alvos de chamada sem metadados (0x28f8fa8, 0x28802a0), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8, do objeto da flag de gate e da string `op`.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (SendOperation, helpers não identificados, callback `b__0`); em particular o que seta `isDone` e o que limpa `_isGetTimeLimitDataRequestInProgress` — o loop de espera só termina se o callback (ou outro escritor) setar `isDone`, e uma chamada posterior a `GetTimeLimitData` só prossegue se algo limpar a flag de in-progress, ambos presumidos pelos nomes dos campos e pela lógica de espera, NÃO provados.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. A closure alocada, a flag de in-progress e o request em voo ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: o que a string `op` diz, qual classe de request é alocada e qual é seu argumento de factory, para qual método o delegate de callback aponta, a que objeto pertence a flag de gate, e onde `_isGetTimeLimitDataRequestInProgress` é limpa.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
