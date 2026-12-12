# Notas — T026/STATE_MACHINE/02000228 (sub-lote 15 do lote 4, T026)

Máquina: `<WaitForOrientationIfNeeded>d__38`, typedef 550, token `0x02000228`,
dono `PazuCore.ScreenOrientationManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (432 bytes, SHA `a3e8d0be84d8d015b4d566329464af663db0730aa3c311fa39037455ffee016a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **108/108 endereços alcançáveis, 14/14 calls, arestas taken idênticas (20/20)**, RET 1/1, ao `census.json` (SHA `50512a52da6c5801f9096af029e34eae600924bfd43bb2cb4b92d53036497b9b`). Janela `0x1cad820..0x1cad9d0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cad850`, `cmp #1` → estado 1 (`0x1cad8b4`), `cbnz -> 0x1cad99c` (qualquer outro estado → `false`). Guarda lazy-init de 1 classe antes do despacho (`0x1cad844`, flag byte `[x20,#0xd46]`).

   - Estado 0 (`0x1cad864`): `state=-1`; `Screen.get_width` vs `Screen.get_height` → `isPortrait` (`width < height`); se o campo `portrait` (+0x20) for igual, a orientação já está certa → caminho de sucesso (T5); senão mostra o cover (`SetActive(true)`), zera `<safeTimer>5__2` (+0x3c) e cai no re-check (T3).

   - Re-check (`0x1cad924`): releitura de width/height; se ainda houver mismatch, yield estado 1 (T6); senão, sucesso (T5).

   - Estado 1 (`0x1cad8b4`): `state=-1`; `<safeTimer>5__2 += Time.deltaTime`; se `<= 3.0s`, re-check (T3); senão timeout: `SystemLogError` (mensagem do slot `[0x41af000+0xb48]`), cover `SetActive(false)`, `onFinish(false)` via `blr x9`, `return false`.

   - Sucesso (`0x1cad94c`): cover escondido só se estiver ativo e `keepCover` (+0x38) for falso; `onFinish(true)` via `blr x9` (mesmo `blr` do timeout, em `0x1cad998`); `return false`.

   - Yield estado 1 (`0x1cad9b0`): `Current = null` (com write barrier); `state=1` (via `stur [x19,#-8]` após o writeback pré-indexado de `+0x18`); `return true`.

   - Sumidouros: 9 `cbz` → `BL 0x1b88980` em `0x1cad9cc` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 87–101; getters com hint `//Length: 8` nas linhas 77/83 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__38` nas linhas 64–103 (6 campos: `portrait` +0x20, `<>4__this` +0x28, `onFinish` +0x30, `keepCover` +0x38, `<safeTimer>5__2` +0x3C), factory `WaitForOrientationIfNeeded` nas linhas 234–235 com `[IteratorStateMachine]`. Não há closure nem `WaitUntil` nesta máquina: todos os yields são `yield return null`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 108 instr. (censo), 432 B, arestas, 14 calls (censo) | `census.json` + `census.bin` | `50512a52…` / `a3e8d0be…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `_evidence.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `8cac2a72…` |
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

Observação (não é divergência): o mesmo slot estático `[0x41af000+0xb48]` fornece o argumento do guarda lazy-init em `0x1cad844` e, com double-deref, a mensagem do `SystemLogError` em `0x1cad8ec` — o que o slot guarda não está provado (U2/U10). Além disso o teste de orientação é feito duas vezes no estado 0 (antes e depois de mostrar o cover), e o `blr` do `onFinish` em `0x1cad998` é compartilhado pelos caminhos de sucesso (`w1 = 1`) e de timeout (`w1 = 0`).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 9 caminhos de null desta máquina.

- **U2** — A identidade do slot `[0x41af000+0xb48]` (argumento do lazy-init e fonte da mensagem de log) e da classe inicializada por 0x1b886e8. Não há alvo sem metadados além dos helpers nesta janela.

- **U3** — Semântica do scheduler Unity para `yield return null` e StartCoroutine — duração, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (get_width/get_height, SetActive/get_activeSelf, get_deltaTime, SystemLogError, assinante de onFinish); em particular o texto da mensagem de timeout e o que onFinish faz com o flag de sucesso.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. Se o host for destruído durante a espera, o cover fica como estava e onFinish nunca dispara.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se limpar), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (blocker do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, generics, contratos de scheduler) está fora deste recorte.

- **U10** — Identidades estáticas e significados de literais: o que o slot `[0x41af000+0xb48]` guarda, o que a mensagem de timeout diz, e se 3.0s é um safety timeout ou outro limite.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
