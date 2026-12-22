# Notas — T026/STATE_MACHINE/0200104e (sub-lote 19 do lote 4, T026)

Máquina: `<WaitingForPlayers>d__89`, typedef 4172, token `0x0200104e`,
dono `PWC.Multiplayer.MPManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma **coroutine `IEnumerator` real** (classe selada que implementa
`IEnumerator<Object>`, `IEnumerator`, `IDisposable`), não uma máquina async
Task/void: a conclusão é `MoveNext` retornando `false`, o valor de yield é
sempre `null` (`Current` limpo no yield) e não há builder, `SetResult`/
`SetException` nem await. Ela espera jogadores: seta
`_isWaitingForPlayersRunning`, faz `yield return null` enquanto
`_waitingForPlayers` não está vazio (avisando + removendo, uma vez por
`MoveNext`, o primeiro id que falha na checagem por elemento) e chama
`MPManager.ContinueGame` + limpa a flag quando a contagem chega a 0.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (708 bytes, SHA `3df8b266…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **177 instruções** (`0x20d96bc..0x20d9980`), **32 calls, 26 arestas taken strict lineares, 1 RET** (`0x20d98e4`). Cruzamento com o censo: **171/171 endereços alcançáveis, 32/32 calls, 21/21 taken strict, RET idêntico** ao `census.json` (SHA `db758755…`). Janela `0x20d96bc..0x20d9980`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 6 instruções a mais no desassembly linear são 5 entradas da tabela de branches `0x20d98f8–0x20d9908` (6 entradas de `b #0x20d990c`; só a primeira é alcançável no censo) + um `mov x20,x0` morto em `0x20d9950` sem aresta no censo.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x10]` — o campo de estado fica em **+0x10, não +0x0**, porque a máquina é uma CLASSE (o header do objeto ocupa +0x0..+0x10). 1 → resume (`0x20d9798`), 0 → entrada (`0x20d9780`), outro → retorno `false` imediato (`0x20d98d4`, w0=0). A direção foi **re-medida** neste filho. Sem jump table no despacho.
   - Entrada (T2): estado -1, `_isWaitingForPlayersRunning` = 1 (owner.cs linha 157), salto direto para o wait check — a primeira `MoveNext` NÃO executa o corpo do foreach.
   - Resume (T3): estado -1, enumerador de 24 bytes construído na pilha via helper `0x2b53d74` (forma apenas, sem metadados) sobre `_waitingForPlayers`.
   - Foreach (T4): `MoveNext` 0x29bb66c (forma apenas); checagem por elemento 0x2b538e0 (forma apenas, semântica exata não provada — `true` → próximo elemento); `false` → `Int32.ToString` + `String.Concat` (3 params, com metadados) + `Debug.LogWarning` (com metadados) + `Remove` 0x2b53ab4 (forma apenas) → saída do loop. Só o PRIMEIRO elemento que falha é avisado/removido por `MoveNext`.
   - Saída do loop (T5): `Dispose` 0x29bb668 (forma apenas) no enumerador — o finally do foreach, inline. Isso dispõe o enumerador DO FOREACH, não a máquina `d__89` (cujo `Dispose` não foi medido, U7).
   - Wait check (T6): contagem em `[_waitingForPlayers+0x20]` (consistente com `Count`, nome não provado); > 0 → yield: `<>2__current` (+0x18) = `null` com write barrier, estado = 1, retorno `true`; == 0 → `ContinueGame` (com metadados) + flag = 0 + retorno `false`; < 0 → pula `ContinueGame` mas limpa a flag e retorna `false`.
   - Exceção (T7): landing pad `0x20d990c–0x20d997c` com try/finally: dispõe o enumerador e — diferente dos irmãos async — **pode RETOMAR a execução normal** no wait check (`cbz x21 → 0x20d9894`, aresta no censo) quando o valor salvo é nulo; senão rethrow via `0x1b88978`. O significado dessa condição é desconhecido (U1).
   - Sumidouros (T8): 6 `cbz` → `BL 0x1b88980` (3 instruções, 4 sites compartilham um sumidouro); efeitos desconhecidos (U1). Não há sumidouros de bounds.
   - Epílogo (T9): único `RET` em `0x20d98e4`; aqui o valor de retorno de `MoveNext` (w0) **é** significativo — é o bool do `IEnumerator.MoveNext` consumido pelo driver da coroutine.

3. **Cpp2IL** — `owner.cs` (re-verificado): classe selada `d__89` nas linhas 96–131 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20; `.ctor` linha 115, `MoveNext` linha 117, `get_Current` linhas 120, 123, `Reset` linha 126, `Dispose` linha 129 — todos stubs `[DebuggerHidden]`); campos de `MPManager`: `_waitingForPlayers` +0x38 (linha 152), `_isWaitingForPlayersRunning` +0x60 (linha 157), `_players` +0x68 (linha 159); factory `WaitingForPlayers` nas linhas 452–453 com `[IteratorStateMachine]` — método **de instância** que retorna `IEnumerator`.

4. **File offset** — o delta 16384 foi fixado pelos `metadata_targets` **do próprio filho** (4 alvos, todos com vaddr − file_offset = 16384): `Int32.ToString` 0x3354594 → 0x3350594, `String.Concat` 0x31dfa68 → 0x31dba68, `Debug.LogWarning` 0x3ca60f0 → 0x3ca20f0, `MPManager.ContinueGame` 0x20d370c → 0x20cf70c. MoveNext: 0x20d96bc − 16384 = 0x20d56bc.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **aplicam-se em princípio** a esta máquina coroutine (ao contrário dos irmãos async), mas o call site `StartCoroutine` deste filho **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 171 instr. (censo), 708 B, 21 taken, 32 calls, 1 RET; 177 instr. lineares | `census.json` + `census.bin` | `db758755…` / `3df8b266…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `4cb725f4…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `db865b7d…` |
| Wrappers Start/Stop, guards, icalls (externos, não medidos aqui) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `9f761dc8…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Unknowns (resumo)

- **U1** (bloqueante): entrada no landing pad de exceção, significado do filtro `w1==1` vs `w1!=1`, por que o pad retoma no wait check quando x21 é nulo em vez de relançar, semântica do sumidouro `0x1b88980`.
- **U2**: alvos sem metadados — helpers do foreach (0x2b53d74 / 0x29bb66c / 0x29bb668 / 0x2b538e0 / 0x2b53ab4), helpers de rethrow (0x1b88978), binding do receptor de `ContinueGame` (x0 não é recarregado em nenhum caminho medido até a chamada), classes dos 10 guards.
- **U3**: semântica do scheduler de coroutine (chamador `StartCoroutine`, timing de `yield return null`, `StopCoroutine`, destruição do host, timing do `Dispose`).
- **U4**: corpos dos callees gerenciados (helpers do foreach, `ToString`, `Concat`, `LogWarning`, `ContinueGame`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b88978`, helpers do foreach, helpers de exceção).
- **U7**: `Dispose`/`Current`/`Reset` — só stubs, corpos não medidos; o que `Dispose` faz com a flag é desconhecido.
- **U8**: factory/`.ctor` além dos stubs .cs; estado inicial presumido 0, não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, incluindo 0x958/0xd30 sem uso na janela; conteúdos das 2 strings de aviso; nome do campo +0x20 de `_waitingForPlayers`; identidades da checagem e do `Remove`).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (171/177): 6 instruções extras são 5 entradas da tabela de branches `0x20d98f8–0x20d9908` + o `mov x20,x0` morto em `0x20d9950`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo); o ramo de retomada no wait check É uma aresta do censo, mas sua condição semântica é desconhecida.
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).

## Ressalvas para a revisão

- Este contrato é um **pending_candidate** (U1 bloqueante): a entrada no landing pad, o significado do filtro e a retomada no wait check não estão provados; os helpers do foreach e de rethrow são identificados por forma apenas, sem metadados; o binding do receptor de `ContinueGame` não foi medido. A revisão independente decide done vs pending; **não** marcar done só com este contrato.
- A função de início sozinha **não** certifica o ciclo de vida da coroutine: `StartCoroutine`, timing dos yields, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, get_Current, Reset e Dispose NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, `Dispose` NÃO é afirmado como noop, e o `Dispose` do enumerador do foreach não deve ser confundido com o `Dispose` da máquina.
- A certificação final depende de T024/T025 (U9).
