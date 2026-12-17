# Notas — T026/STATE_MACHINE/02000396 (sub-lote 17 do lote 4, T026)

Máquina: `<Timer>d__52`, typedef 916, token `0x02000396`,
dono `PazuCore.AF.TimeLimit.TimeLimitDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (288 bytes, SHA `b903796c94ee0bb5bb73cf6c0d9d0d36510f5def1214739c3efdbac96278ee9b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **72 instruções** (`0x1cf6a24..0x1cf6b44`), **6 calls, 11 arestas taken strict, 1 RET** (`0x1cf6b18`). Cruzamento com o censo: **18/18 endereços alcançáveis do censo presentes, 1/1 aresta taken, RET idêntico** ao `census.json` (SHA `f3dd11d89e8dcde873cfcedb5b04daf0a1a4313a36539379e720bf024d5dde40`). Janela `0x1cf6a24..0x1cf6b44`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T11** construída sobre esse desassembly (blocos observados, NÃO atribuídos a estados — o mapeamento estado→bloco é desconhecido, U1):

   - Despacho: `ldr state` em `0x1cf6a2c`, `cmp #3` → `b.hi 0x1cf6b10` (estado > 3 → `false`); jump table em `0xb558bd` (adrp `0xb55000` + `0x8bd`), base de cases `0x1cf6a60`, `ldrb table[state]`, `case = base + byte*4`, `br x10` em `0x1cf6a5c`.

   - Bloco A (`0x1cf6a60`): `state=-1`; `<timerLimitCheckCounter>5__2` (+0x28) = 0.0; junta o yield estado 1.

   - Bloco B (`0x1cf6a70`) e bloco C (`0x1cf6a88`): `state=-1`; null-check de `<>4__this`; `IsTimerPaused` ([x20,#0x45]) setado → yield estado 2 (`Current=null`); limpo → bloco de acumulação. B e C são logicamente idênticos (codegen invertido).

   - Acumulação (`0x1cf6ab8`): `t = 0x3cd1b3c()`; `_timer` (+0x34) += t; counter (+0x28) += t; `counter < _timerLimitInterval` (+0x30) → yield estado 1; senão counter = 0.0 e `_timer >= _timerDurationLimit` (+0x2c) → yield estado 3 (`Current` = resultado de `0x1cf5b60(<>4__this)`); senão yield estado 1.

   - Yields: estado 1 (`0x1cf6af4`, `Current=null`), estado 2 (`0x1cf6a9c`, `Current=null`), estado 3 (`0x1cf6b1c`, `Current` = resultado de `0x1cf5b60`); estado seguinte gravado em `0x1cf6b0c`, epílogo `0x1cf6b10-0x1cf6b18`.

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cf6b40` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (MoveNext na linha 246; stubs nas linhas 244, 249, 252, 255, 258).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__52` nas linhas 224–260 (4 campos: `<>4__this` +0x20, `<timerLimitCheckCounter>5__2` +0x28), factory `Timer` nas linhas 437–438 com `[IteratorStateMachine]`; campos do manager `_timerDurationLimit` +0x2c, `_timerLimitInterval` +0x30, `_timer` +0x34, `IsTimerPaused` +0x45 (linhas 285–287, 292).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 18 instr. (censo), 288 B, 1 taken, 0 calls (censo); 72 instr., 6 calls, 11 taken (desassembly) | `census.json` + `census.bin` | `f3dd11d8…` / `b903796c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `54026f21…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ddc83c05…` |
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

- **Censo incompleto vs desassembly**: 18 instruções alcançáveis no censo contra 72 no desassembly (54 a mais nas regiões de despacho da jump table); 0 calls no censo contra 6 no desassembly; 1 aresta taken no censo contra 11 no desassembly. Limitação do censo (`bounded_flow_only`, `complete_body_proven=false`), não contradição: todo endereço/call/aresta do censo está no desassembly.
- **Jump table ilegível**: os 4 bytes da tabela em `0xb558bd` não estão no repo nem no `.bin` do censo; o mapeamento estado→bloco é desconhecido (U1). Este filho é **candidato a pending** por esse motivo; a revisão independente decide done vs pending. Não marcar done só com este contrato.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — (BLOQUEADOR) Mapeamento da jump table (4 bytes em `0xb558bd`, estados 0–3 → blocos de case) e semântica do helper de null `0x1b88980`.

- **U2** — Alvos de chamada sem metadados: `0x3cd1b3c` (fonte de float do timer) e `0x1cf5b60` (produtor do valor do yield estado 3).

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees `0x3cd1b3c` e `0x1cf5b60`; em particular qual fonte de tempo `0x3cd1b3c` lê e o que `0x1cf5b60` retorna como `Current` do estado 3.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b88694` (write barrier) e `0x1b88980` (null sink).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. `_timer` e o counter ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: qual fonte de tempo é `0x3cd1b3c`, o que `0x1cf5b60` retorna, e os 4 bytes da jump table em `0xb558bd`.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
