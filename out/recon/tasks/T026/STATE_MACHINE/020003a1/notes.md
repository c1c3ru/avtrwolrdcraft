# Notas — T026/STATE_MACHINE/020003a1 (sub-lote 17 do lote 4, T026)

Máquina: `<GetSuggestionsIfNeededCoroutine>d__25`, typedef 927, token `0x020003a1`,
dono `PazuCore.AF.MyGames.MyGamesManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (356 bytes, SHA `f0809cff8ceb1ad3077dc7b028eef8f85ada4e3efb34aa04b1fb520c951ae7cf`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **89/89 endereços alcançáveis, 11/11 calls, arestas taken idênticas (14/14)** ao `census.json` (SHA `4924762ca39a67917b67b811107321845794089a0d4af63981e81a82a6cf5e38`). Janela `0x1cf8b20..0x1cf8c84`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: guardas lazy-init de 3 classes (`0x1cf8b2c-0x1cf8b64`); `ldr state` em `0x1cf8b68`, `cmp #1` → estado 1 (`0x1cf8bac`), `cbnz -> 0x1cf8c50` (qualquer outro estado → `false`).

   - Estado 0 (`0x1cf8b7c`): `state=-1`; null-check de `<>4__this`; `CurrentSuggestionsData` (+0x78) nulo → pula o cheque de backup; presente e `_isBackupData` (+0x98) limpo → conclusão (`return false`); `_isGettingSuggestionsDataFromServer` (+0x80) setado → conclusão; senão seta a flag e junta a continuação.

   - Estado 1 (`0x1cf8bac`): `state=-1`; junta a continuação (a flag NÃO é re-checada nem setada aqui).

   - Continuação (`0x1cf8bb4`, estados 0/1): guard `0x1b8885c` + lazy-init; flag em `[x8,#0x20]` (objeto via static `0x41ae000+0xf98`) — setada → busca na nuvem; limpa → yield estado 1.

   - Busca (`0x1cf8c0c`): delegate de callback alocado (`0x1cf8c1c`) e construído por `0x28802a0` em `0x1cf8c38` (alvo presumido `b__25_0`, NÃO provado); `GetSuggestionsFromCloud(gameList, delegate)` em `0x1cf8c4c`; conclusão imediata (`return false`) — a resposta chega via callback.

   - Yield: estado 1 (`0x1cf8c64`, `Current=null`, `state=1`, `return true`).

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cf8c80` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (MoveNext na linha 58; stubs nas linhas 56, 61, 64, 67, 70).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__25` nas linhas 36–72 (4 campos: `<>4__this` +0x20, `gameList` +0x28), factory `GetSuggestionsIfNeededCoroutine` nas linhas 180–181 com `[IteratorStateMachine]`; campos do manager `CurrentSuggestionsData` +0x78, `_isGettingSuggestionsDataFromServer` +0x80, `_isBackupData` +0x98 (linhas 124–128); `b__25_0` na linha 154; `GetSuggestionsFromCloud` na linha 176.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 89 instr. (censo), 356 B, arestas, 11 calls (censo) | `census.json` + `census.bin` | `4924762c…` / `f0809cff…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `4a6f161b…` (capstone 5.0.7) |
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

- **U2** — Alvo de chamada sem metadados (construtor de delegate 0x28802a0; alvo presumido `b__25_0`, NÃO provado), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8 e do objeto da flag de gate.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (GetSuggestionsFromCloud, construtor de delegate, callback `b__25_0`); em particular quem limpa `_isGettingSuggestionsDataFromServer` (setado em `0x1cf8ba4`, nunca limpo nesta janela) e o que a resposta da nuvem muda — a busca completa de forma assíncrona e a máquina retorna `false` logo após iniciá-la.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier) e 0x1b8885c (pre-call guard).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. A flag `_isGettingSuggestionsDataFromServer` fica setada em todos os caminhos de saída após o estado 0; se algo a limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: a que objeto pertence a flag de gate e o que ela significa, para qual método o delegate de callback aponta, e quais classes os guards lazy-init inicializam.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
