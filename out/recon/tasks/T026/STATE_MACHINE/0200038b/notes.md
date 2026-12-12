# Notas — T026/STATE_MACHINE/0200038b (sub-lote 16 do lote 4, T026)

Máquina: `<CheckDownload>d__7`, typedef 905, token `0x0200038b`,
dono `PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (468 bytes, SHA `9ff87255accb…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **117/117 endereços alcançáveis, 15/15 calls, arestas taken idênticas (17/17)** ao `census.json` (SHA `944811d83130…`). Nenhuma instrução, call ou aresta extra no desassembly linear. Janela `0x1cf45c0..0x1cf4794`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T13** construída sobre esse desassembly:

   - Entrada + guarda lazy-init (`0x1cf45c0-0x1cf4610`): prólogo `sp -= 0x30`; `x19 = x0`; flag byte em `[x20,#0xa3]` (`x20` = adrp `0x44fa000`); se setado, `tbnz` em `0x1cf45d8` pula a guarda; senão 4 `BL 0x1b886e8` (classes de `[0x41af000+0x290]`, `[0x41ae000+0x5d0]`, `[0x41b2000+0x738]`, `[0x41b2000+0x740]`) e flag setada.

   - Despacho (`0x1cf4614-0x1cf4620`): `state` em `0x1cf4614`; `cmp #1` → estado 1 (`0x1cf4700`, retomada); `cbnz -> 0x1cf4760` (qualquer outro estado, incl. -1, → `false`). Estado 0 cai em `0x1cf4624`.

   - Estado 0, parte 1 (`0x1cf4624-0x1cf4680`): `state=-1`; aloca a closure `<>c__DisplayClass7_0` (`BL 0x1b88970` em `0x1cf463c`, `Object..ctor` em `0x1cf4648`) e guarda em `<>8__1` (+0x28) com write barrier; segunda guarda lazy-init no meio do corpo (flag `[x22,#0x9e]`, `BL 0x1b886e8` em `0x1cf4678`, classe de `[0x41b2000+0x710]`, o slot da chave PlayerPrefs).

   - Estado 0, parte 2 (`0x1cf4684-0x1cf46b4`): chave carregada de `[0x41b2000+0x710]` e guardada em `<>8__1.key` (+0x10) com write barrier; `PlayerPrefs.GetInt` (`BL 0x3cc5878` em `0x1cf46b4`, chave, default 0) → build armazenado em `w0`.

   - Comparação de builds (`0x1cf46b8-0x1cf470c`): cadeia estática `[[0x41ae000+0x5d0]] -> [+0xb8] -> [+0x20] -> [+0x88]` (int, build atual); guardado em `<>8__1.currentBuildNumber` (+0x18) sem write barrier (tipo valor); `cmp w0,#1`; `b.lt -> 0x1cf470c` (armazenado < 1 → `w21 = 1`, Install); `cmp w8,w0`; `b.eq -> 0x1cf4760` (iguais → `return false`, conclusão); senão `w21 = 2` (Update) → envio.

   - Envio (`0x1cf470c` + `0x1cf4710-0x1cf474c`): `<>8__1.isDone = false` (`strb wzr` em `0x1cf4710`); aloca o delegate `Action<Response>` (`BL 0x1b88970` em `0x1cf4720`, helper de construtor `BL 0x28802a0` em `0x1cf473c`, alvo `<>8__1`, ponteiro de método de `[0x41b2000+0x738]`); `SendDownloadToCloud` (`BL 0x1cf3f28` em `0x1cf474c`, `x0 = <>4__this`, `w1 = DownloadType`, `x2 = delegate`); cai na checagem de retomada.

   - Retomada, estado 1 (`0x1cf4700-0x1cf4708`): `state=-1`; `b 0x1cf4750` (entra na checagem de `isDone`).

   - Checagem de retomada + yield (`0x1cf4750-0x1cf478c`): `<>8__1.isDone` (+0x1C): verdadeiro → `return false` (envio concluído); falso → yield null (`Current = null` em `0x1cf4768`, write barrier, estado 1 via `stur` em `0x1cf477c`), `return true`. Cada retomada re-checa `isDone` uma vez por frame.

   - Conclusão / fora de faixa (`0x1cf4760`): `mov w0,wzr` → epílogo → `return false`. Alcançado por builds iguais, `isDone` verdadeiro e estado fora de faixa.

   - Sumidouros: 7 `cbz` → `BL 0x1b88980` em `0x1cf4790` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` nas linhas 104 e 110 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `<CheckDownload>d__7` na linha 94, campos nas linhas 96-99 (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<>8__1` +0x28); display class `<>c__DisplayClass7_0` nas linhas 18-28 (`key` +0x10 linha 20, `currentBuildNumber` +0x18 linha 21, `isDone` +0x1C linha 22, callback `<CheckDownload>b__0` linha 26); enum `DownloadType` nas linhas 170-175 (`None = 0`, `Install = 1`, `Update = 2`); `PLAYERPREFS_KEY_PREFIX` na linha 178; factory `CheckDownload` nas linhas 186-187 com `[IteratorStateMachine]`; `GetBuildNumberKey()` na linha 189; `SendDownloadToCloud(DownloadType, Action<Response>)` na linha 195. A chave PlayerPrefs vem do slot `[0x41b2000+0x710]` — consistente com `GetBuildNumberKey()` + prefixo, conteúdo da string não lido (U10). O delegate do envio tem como único candidato no .cs o `<CheckDownload>b__0` — não provado (U4/U10).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 117 instr. (censo), 468 B, arestas, 15 calls (censo) | `census.json` + `census.bin` | `944811d83130…` / `9ff87255accb…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d72fab034d71…` (capstone 5.0.7) |
| Cruzamento censo × desassembly (esta rodada) | `crosscheck.json` | `ec6680a7bedf…` |
| Classe/campos/factory/callback/enum Cpp2IL | `owner.cs` | `7f2d4f6c978e…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f1964…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c1695398c0…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145d1b4…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2e099…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics nos 7 caminhos de null.
- **U2** — Helper de construtor de delegate 0x28802a0, 5 classes do lazy-init e os 3 objetos da cadeia estática do build atual.
- **U3** — Unity scheduler semantics do `yield return null` e StartCoroutine — sem duração de frame medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Bodies dos callees gerenciados (PlayerPrefs.GetInt, SendDownloadToCloud) e do callback do envio (candidato `<CheckDownload>b__0`, não provado).
- **U5** — Full exception regions e complete method bodies (só MoveNext medido, dentro da janela).
- **U6** — Helper internals: 0x1b886e8, 0x1b88970, 0x1b88694.
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale e cancellation — externos a esta máquina. Dispose NÃO pode ser afirmado como single RET aqui. Parar a coroutine com o envio em voo deixa o envio e o delegate no lugar.
- **U8** — Internal structure da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependency unknowns T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Static identities e string meanings: chave PlayerPrefs (consistente com GetBuildNumberKey + prefixo, não provado), ponteiro de método do delegate (consistente com b__0, não provado), cadeia do build atual e 5 classes do lazy-init sem nome.
- **U11** — Global async/event/coroutine coverage — este contrato cobre exatamente uma máquina.
- **U12** — Quem escreve `<>8__1.isDone = true` (condição de saída do loop de estado 1): único candidato é o callback b__0, corpo não medido; se nada o escrever, o loop de yield null é infinito (só para por stop externo).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c1695398c0…`, cópia local verificada da main HEAD `91983211`).
