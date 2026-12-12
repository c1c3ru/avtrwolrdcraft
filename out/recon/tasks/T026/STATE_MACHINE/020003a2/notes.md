# Notas — T026/STATE_MACHINE/020003a2 (sub-lote 17 do lote 4, T026)

Máquina: `<LoadCachedOrDefaultData>d__18`, typedef 928, token `0x020003a2`,
dono `PazuCore.AF.MyGames.MyGamesManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1088 bytes, SHA `9f46c11a33f89d399aad4f3dda79671c946bcc0f45c904c525c959de39f609c9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **272/272 endereços alcançáveis, 43/43 calls, arestas taken idênticas (27/27)** ao `census.json` (SHA `495d3a9b01ebeb5c607e2bb0363159bc417f38e9f1699b8b88ea3b486fb3413d`). Janela `0x1cf8cd0..0x1cf9110`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: guardas lazy-init de 13 classes (`0x1cf8cdc-0x1cf8d8c`); `ldr state` em `0x1cf8d90`, `cmp #2` → estado 2 (`0x1cf8e70`), `cmp #1` → estado 1 (`0x1cf8e80`), `cbnz -> 0x1cf9018` (qualquer outro estado → `false`).

   - Estado 0 (`0x1cf8dac`): `state=-1`; Func<bool> #1 cacheado (campo estático +0x8; criado por `0x2b2b114` em `0x1cf8e1c` se nulo, alvo presumido `b__18_0`); `WaitUntil(Func #1)` construído em `0x1cf8e50`; yield estado 1 (`Current` = WaitUntil, `state=1`, `return true`).

   - Estado 1 (`0x1cf8e80`): `state=-1`; cadeia GOT + `PlayerPrefs.GetInt` em `0x1cf8ec0` (chave presumida `LAST_BUILD_NUMBER`); número diferente → `DeleteTextFile` em `0x1cf8efc` + `SetInt` em `0x1cf8f0c`; `TryLoadTextFile` em `0x1cf8f44` — sucesso → parse; falha → caminho default.

   - Estado 2 (`0x1cf8e70`): `state=-1`; junta o parse com `<dataString>5__2`.

   - Parse (`0x1cf8f50`): `Json.Deserialize` em `0x1cf8f54` — nulo → conclusão; type-check em `0x1cf8f5c-0x1cf8f8c` — mismatch → conclusão; `MyGamesSuggestionsData.Parse` em `0x1cf8f94`; grava `_backupSuggestionsData` (+0x88) e `_backupSuggestionsJson` (+0x90); conclusão (`return false`).

   - Default (`0x1cf8fc8`): helper `0x260d53c` em `0x1cf8fe0`; `op_Equality` em `0x1cf9010` — nulo → conclusão; não-nulo → `TextAsset.get_text` em `0x1cf9038` vira `<dataString>5__2`; Func<bool> #2 cacheado (alvo presumido `b__18_1`); `WaitUntil(Func #2)` em `0x1cf90e8`; yield estado 2 (`Current` = WaitUntil, `state=2`, `return true`).

   - Sumidouro: 6 `cbz` → `BL 0x1b88980` em `0x1cf910c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (MoveNext na linha 97; stubs nas linhas 95, 100, 103, 106, 109).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__18` nas linhas 75–111 (4 campos: `<>4__this` +0x20, `<dataString>5__2` +0x28), factory `LoadCachedOrDefaultData` nas linhas 185–186 com `[IteratorStateMachine]`; `<>c` com os Funcs cacheados `<>9__18_0`/`<>9__18_1` (linhas 9–10) e os predicados `b__18_0`/`b__18_1` (linhas 16, 18); `Keys.DATA`/`LAST_BUILD_NUMBER` nas linhas 115–116; `_backupSuggestionsData`/`_backupSuggestionsJson` nas linhas 126–127.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 272 instr. (censo), 1088 B, arestas, 43 calls (censo) | `census.json` + `census.bin` | `495d3a9b…` / `9f46c11a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `74e0e227…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `537ceb40…` |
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

- **U2** — Alvos de chamada sem metadados (construtor de delegate 0x2b2b114, helper de default-data 0x260d53c), o guard helper 0x1b8885c, as identidades das 13 classes inicializadas por 0x1b886e8 e do objeto GOT do estado 1.

- **U3** — Semântica do scheduler Unity (`yield return new WaitUntil(...)`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (WaitUntil..ctor, PlayerPrefs, FileManager, Json.Deserialize, Parse, get_text, op_Equality) e dos predicados de espera `b__18_0`/`b__18_1`; em particular o que os dois waits aguardam, o que Parse retorna em x1, e o que o helper `0x260d53c` produz.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier) e 0x1b8885c (pre-call guard).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. Os Funcs cacheados, os backups e o estado do arquivo ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: quais chaves PlayerPrefs/arquivo são usadas (presumidas `LAST_BUILD_NUMBER`/`DATA`, NÃO provadas), a que objeto pertence a cadeia GOT do estado 1 e o que seu int +0x88 significa, e para quais métodos os dois Funcs apontam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
