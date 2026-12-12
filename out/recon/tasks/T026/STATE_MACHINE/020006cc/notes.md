# Notas — T026/STATE_MACHINE/020006cc (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__5`, typedef 1738, token `0x020006cc`,
dono `Game.Level.GeneralSecretsManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (344 bytes, SHA `dc4b4cdd96250315ed0dd38eac164200167ec0dc6f1b2e543797303c746e1cd1`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `fdbba67afc0722c2e97a48a477888b7833f9c8a334482659ab92b235ff8be0ad`). Cruzamento com o censo: **86/86 endereços alcançáveis, 14/14 calls, 8/8 taken edges idênticos** ao `census.json` (SHA `65d91d52ff69911b44f07ee4662cb0f39f9175ad57c92fc47251199e99b04e69`). Janela `0x1dc0968..0x1dc0ac0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dc09b8`, `cmp #1` → estado 1 (`0x1dc0a6c`), `cbnz -> 0x1dc0aa8` (qualquer outro estado → `false`, com `w20 = 0`). Só há 2 estados (0/1).

   - Estado 0 (`0x1dc09cc`): `state=-1`; `PazuCore.Utils.get_IsEditor`; se NÃO editor → Init tail (T3); se editor E o objeto estático (GOT `0x41ac000+0xbb8`, tipo não resolvido) for nulo (`Object.op_Equality`) → `SceneManager.LoadScene(nome, 1)` + yield null estado 1; senão → Init tail. O nome da cena (GOT `0x41ac000+0xc98`) NÃO foi lido (U10).

   - Estado 1 (`0x1dc0a6c`): `state=-1`; `SceneManager.UnloadSceneAsync(nome)`; cai no Init tail (T3).

   - Init tail (T3, `0x1dc0aa0`): null-check `<>4__this`, `BL Init`, `false`. **DIVERGÊNCIA D1 (registrada em `divergences`)**: o receiver do `Init` NÃO é estabelecido por esta janela — `x0` não contém `<>4__this` em nenhum caminho que alcança a chamada (0 no caminho não-editor, o objeto estático no caminho editor não-nulo, o nome da cena no estado 1), e não há `mov x0, x21` antes do `BL`, embora o .cs declare `private void Init()` (método de instância, linha 61). A explicação mais provável é que o corpo do `Init` nunca usa `this`, mas isso NÃO foi verificado — o corpo não foi medido. O contrato NÃO certifica que o `Init` roda sobre `<>4__this`.

   - Não há `StoreManager.IsDataReady`/`GetStoreData` nem `WaitForSeconds` nesta máquina — diferente do irmão 0200063e, que compartilha o padrão editor/cena.

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo em `0x1dc0aa0`) → `BL 0x1b88980` em `0x1dc0abc` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 3 vezes (`0x1dc0a08`, `0x1dc0a34`, `0x1dc0a88`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`Init`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39 e 61; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1880 bytes, SHA `6065ae0e85cd598c0a62eb79a49352c96fb385a2f76ebf7463c425accd198401`, re-verificado): classe `d__5` nas linhas 6–39 (3 campos), factory `Start()` na linha 73, `Init()` (instância) na linha 61.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 86 instr., 344 B, arestas, 14 calls | `census.json` + `census.bin` | `65d91d52…` / `dc4b4cdd…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `fdbba67a…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `6065ae0e…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918, cópia local) | lido, não modificado |
| Aceite do filho / escopo do lote 1 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **D1** — 

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this path.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the yield-return-null resume and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the type of the static object checked in editor mode; the body/effects of GeneralSecretsManager.Init; and — via D1 — whether Init receives <>4__this as its receiver at all (the call shape leaves x0 stale on every reaching path).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The content of the scene-name string literal (GOT 0x41ac000+0xc98) used by both LoadScene and UnloadSceneAsync.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.