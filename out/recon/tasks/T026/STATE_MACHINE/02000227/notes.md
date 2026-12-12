# Notas — T026/STATE_MACHINE/02000227 (sub-lote 15 do lote 4, T026)

Máquina: `<CheckForChange>d__32`, typedef 549, token `0x02000227`,
dono `PazuCore.ScreenOrientationManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (612 bytes, SHA `dd7c8b9cb98c1356c97b81f321851cb2bf9f3412c9e1502924851dfa1510f901`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **153/153 endereços alcançáveis, 24/24 calls, arestas taken idênticas (18/18)**, RET 1/1, ao `census.json` (SHA `82f835159287135e57d1b2287d1efe31a13c145523bfd0b9eaaaa50b9e41a8d2`). Janela `0x1cad570..0x1cad7d4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cad5dc`, `cmp #2` → estado 2 (`0x1cad610`), `cmp #1` → estado 1 (`0x1cad74c`), `cbnz -> 0x1cad7bc` (qualquer outro estado → `false`). Guarda lazy-init de 6 classes antes do despacho (`0x1cad594-0x1cad5d0`, flag byte `[x20,#0xd45]`).

   - Estado 0 (`0x1cad5f8`): `state=-1`; `CurrentScreenOrientation = GameScreenOrientation` (+0x2c = +0x28 de `<>4__this`); cai no teste de orientação.

   - Estado 2 (`0x1cad610`): `state=-1`; sem snapshot; cai no mesmo teste de orientação.

   - Teste de orientação (`0x1cad618`): `Input.get_deviceOrientation`; se `> 6`, pula o teste de bitmask; senão testa o bit `(1<<orientação)` contra `0x61` (bits 0, 5, 6 — Unknown, FaceUp, FaceDown): se algum estiver setado, yield estado 2. Senão, helper `0x2f05aa0` com `_ignoreOrientations` (presumido Contains): se ignorada, yield estado 2. Senão, compara `Screen.get_orientation` com `Input.get_deviceOrientation`: se iguais, yield estado 2. Senão, carrega ou cria o `Func<bool>` cacheado `<>c.<>9__32_0` (ponteiro de método do slot `[0x41af000+0xb38]`, presumido `b__32_0`), aloca `WaitUntil`, `Current = WaitUntil`, `state=1`, `return true`.

   - Estado 1 (`0x1cad74c`): `state=-1`; `CurrentScreenOrientation = Screen.get_orientation()`; invoca `OnOrientationChange?.Invoke(deviceOrientation)` via `blr x9` (se o evento for nulo, pula); yield null, estado 2, `return true`.

   - Yield estado 2 (`0x1cad79c`): `Current = null` (com write barrier); `state=2`; `return true`. Alcançado pelos três testes de espera, pelo evento nulo e após o callback do estado 1.

   - Sumidouros: 3 `cbz` → `BL 0x1b88980` em `0x1cad7d0` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 45–59; getters com hint `//Length: 8` nas linhas 35/41 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__32` nas linhas 26–61 (3 campos: `<>4__this` +0x20), factory `CheckForChange` nas linhas 188–189 com `[IteratorStateMachine]`; classe `<>c` (linhas 6–23: `<>9` +0x0, `<>9__32_0` +0x8, `<>9__36_1` +0x10, `<>9__37_1` +0x18; `b__32_0` linha 17); `ScreenOrientationManager` tem `OnOrientationChange` +0x0 e `_ignoreOrientations` +0x10 (estáticos), `GameScreenOrientation` +0x28 e `CurrentScreenOrientation` +0x2C.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 153 instr. (censo), 612 B, arestas, 24 calls (censo) | `census.json` + `census.bin` | `82f83515…` / `dd7c8b9c…` |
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

Observação (não é divergência): esta máquina **nunca se auto-termina** no recorte medido — todos os caminhos dos estados 0, 1 e 2 voltam a yield (estado 1 ou 2); o único `return false` é o despacho de outro estado (T1). A parada depende de StopCoroutine/destruição do host, externos ao recorte (U7).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 3 caminhos de null desta máquina.

- **U2** — Alvos sem metadados 0x2f05aa0 (presumido Contains da lista de ignorados) e 0x2b2b114 (construtor de delegate), o ponteiro de método do slot `[0x41af000+0xb38]` (presumido `b__32_0`), os assinantes do `blr` OnOrientationChange e as identidades das 6 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity para `yield return new WaitUntil(predicate)`, `yield return null` e StartCoroutine — duração, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (get_deviceOrientation, get_orientation, WaitUntil..ctor, predicado b__32_0, assinantes de OnOrientationChange); em particular o que b__32_0 verifica — presumido sinal de mudança relevante de orientação, NÃO provado.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier) e 0x1b8885c (guarda pré-chamada).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. Como a máquina nunca se auto-termina, pará-la depende inteiramente de StopCoroutine/destruição do host, cujo despacho não foi observado.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se limpar), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (blocker do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, generics, contratos de scheduler) está fora deste recorte.

- **U10** — Identidades estáticas e significados de enum: qual classe o slot `[0x41ae000+0xeb8]` guarda (presumido ScreenOrientationManager), se a máscara `0x61` denota mesmo Unknown/FaceUp/FaceDown, e o que o terceiro argumento do helper 0x2f05aa0 (slot `[0x41af000+0xb30]`) é.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
