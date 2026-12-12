# Notas — T026/STATE_MACHINE/02000427 (sub-lote 17 do lote 4, T026)

Máquina: `<Start>d__1`, typedef 1061, token `0x02000427`,
dono `PazuCore.AF.Feed.FeedViewSpawner`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `0f1a5df4a4a575477f433cadd0d82ac5326dc93c1b41bbc93961adb1579099db`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **131/131 endereços alcançáveis, 20/20 calls, arestas taken idênticas (14/14)** ao `census.json` (SHA `ad0d0e7c72e067c5fe3adbf4dc474ca38062c3cc9ec5a9666932230237b35ab4`). Janela `0x1d1aac0..0x1d1accc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Um único `ret` em `0x1d1acc4`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d1ab20`, `cmp #1` → estado 1 (`0x1d1ac38`), `cbnz -> 0x1d1acb4` (qualquer outro estado → `false`). Guarda lazy-init de 5 classes antes do despacho (`0x1d1aae4-0x1d1ab14`).

   - Estado 0 (`0x1d1ab30`): `state=-1`; guarda lazy-init de `0x41b0000+0xe78`; chama `HubButtons.ShowHubWithoutHeader` em `0x1d1ab78`; lê o delegate em cache (campo +8) e, se nulo, aloca e constrói um novo via helper não identificado `0x2b2b114` em `0x1d1abe4` (alvo presumido `<>c.<Start>b__1_0`, owner.cs line 15, NÃO provado), guardando-o no campo com write barrier em `0x1d1abf8`.

   - Yield estado 1 (`0x1d1abfc`): aloca e constrói `UnityEngine.WaitWhile` com o delegate em `0x1d1ac18`; `Current = WaitWhile` em `0x1d1ac1c` (write barrier em `0x1d1ac28`); `state=1` em `0x1d1ac30`; `return true`.

   - Estado 1 (`0x1d1ac38`): `state=-1`; guarda lazy-init de `0x41b3000+0x8e8`; chama `AddressablesFeatureBase.TryLoadPreparedFeature` em `0x1d1ac84` (w1=1; retorno bool NÃO testado); chama `UnityEngine.Object.Destroy(_tempCanvas)` em `0x1d1acb0`; `return false` — terminal. O campo `_tempCanvas` nunca é zerado na janela.

   - Sumidouro: 4 `cbz` → `BL 0x1b88980` em `0x1d1acc8` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 39, 44, 47, 50, 53).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__1` nas linhas 20–55 (3 campos: `<>4__this` +0x20), classe `<>c` nas linhas 6–17 com `<>9__1_0` (Func<Boolean> estático, linha 9) e `<Start>b__1_0` (linha 15); campo `_tempCanvas` na linha 58 (offset 0x20); factory `Start` nas linhas 62–63 com `[IteratorStateMachine]`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr. (censo), 524 B, arestas, 20 calls (censo) | `census.json` + `census.bin` | `ad0d0e7c…` / `0f1a5df4…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `de15e7cf…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `88509a3e…` |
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

- **U2** — Alvo de chamada sem metadados (0x2b2b114, construtor de delegate), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8 e do método para o qual o delegate construído aponta.

- **U3** — Semântica do scheduler Unity (`yield return WaitWhile`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (ShowHubWithoutHeader, TryLoadPreparedFeature, Object.Destroy, WaitWhile..ctor, predicado `b__1_0`); em particular o que o predicado testa — o wait só termina quando ele retorna true, o que é presumido pela semântica do WaitWhile, NÃO provado a partir do corpo do predicado.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O delegate em cache e o WaitWhile ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: qual classe é dona do campo em cache do delegate (+8) e se ele é `<>c.<>9__1_0`, para qual método o delegate construído aponta, a quais classes pertencem os statics inicializados preguiçosamente, e sobre qual objeto de feature `TryLoadPreparedFeature` é chamado.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
