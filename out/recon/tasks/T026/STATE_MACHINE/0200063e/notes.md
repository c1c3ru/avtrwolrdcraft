# Notas — T026/STATE_MACHINE/0200063e (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__33`, typedef 1596, token `0x0200063e`,
dono `Game.Store.StoreViewManagerBase`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (808 bytes, SHA `7454d9646f170dd3f42c473f547e751fbb87211cfdeb1a15da371d5b2a2de3c2`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `a45534313dd6dad7e0ec1f32078c4959dfad77e914b2a071104ad5c2d9fb116d`). Cruzamento com o censo: **202/202 endereços alcançáveis, 31/31 calls, 18/18 taken edges idênticos** ao `census.json` (SHA `48c0b39de9b6f90e463772134800054b55b17a49c9895f2a359a346e420f4444`). Janela `0x1dae864..0x1daeb8c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dae8d0`, `cmp #2` → estado 2 (`0x1dae98c`), `cmp #1` → estado 1 (`0x1dae998`), `cbnz -> 0x1daeb50` (qualquer outro estado → `false`, com `w20 = 0`). 3 estados (0/1/2).

   - Estado 0 (`0x1dae8ec`): `state=-1`; `PazuCore.Utils.get_IsEditor`; se NÃO editor → checagem #1; se editor E o objeto estático (GOT `0x41ac000+0xbb8`, tipo não resolvido) for nulo (`Object.op_Equality`) → `SceneManager.LoadScene(nome, 1)` + yield null estado 1; senão → checagem #1. O nome da cena (GOT `0x41ac000+0xc98`) NÃO foi lido (U10).

   - Estado 1 (`0x1dae998`): `state=-1`; `SceneManager.UnloadSceneAsync(nome)`; cai na checagem #1.

   - Checagem #1 (`0x1dae9cc`): `StoreManager.IsDataReady`; se pronto → completude (T6); se não → `GetStoreData` (salvo se o flag `[instance,#0x40]` estiver setado) → re-check.

   - Re-check (`0x1daea50`): `IsDataReady` de novo; se não pronto → yield null estado 2 (T4, sem limite temporal — repete a cada frame até os dados ficarem prontos); se pronto → completude (T6).

   - Estado 2 (`0x1dae98c`): `state=-1`; vai direto ao re-check, pulando a checagem #1 e o `GetStoreData`.

   - Completude (T6, `0x1daea94`): `TryFinishTransaction` na instância estática do StoreManager; call virtual no `<>4__this` (vtable `+0x198`/`+0x1a0`, método exato não resolvido); carrega um campo estático (tipo GOT `0x41b4000+0xe60`, `#0x20`, identidade não resolvida); se nulo → `false` (NÃO é o sumidouro); se `StoreUtils.IsStoreScene(valor)` → `false` (sem `PlayMusic`); senão `PlayMusic(valor)` — forma da chamada consistente com `static PlayMusic(scene)`, mas static-ness/assinatura NÃO certificadas — e `false`. O retorno É explicitamente setado em todos os caminhos de completude aqui (`w20 = 0`), diferente dos caminhos de evento nulo do 020005cd (U10 lá).

   - Ambos os yields são yield-return-null (`Current = null`); não há `WaitForSeconds` nesta máquina.

   - Sumidouro de nulo: 5 `cbz` convergem para `BL 0x1b88980` em `0x1daeb88` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 5 vezes (`0x1dae928`, `0x1dae954`, `0x1dae9b4`, `0x1daeafc`, `0x1daeb18`, `0x1daeb3c`) — U2; contagem recontada aqui: são 6 ocorrências, não 5.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 72–86; getters com hint `//Length: 8` nas linhas 62/68 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (6332 bytes, SHA `9be890f1115f83e8f8e3f4e2ccd1bda9412bf85f1ef4f1fc8884e796d5acbf89`, re-verificado): classe `d__33` nas linhas 50–86 (3 campos), factory `Start()` na linha 239.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 202 instr., 808 B, arestas, 30 calls | `census.json` + `census.bin` | `48c0b39d…` / `7454d964…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a4553431…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `9be890f1…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-static-instance / null-<>4__this paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the yield-return-null resumes and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the type of the static object checked in editor mode; the exact virtual method behind the vtable +0x198/+0x1a0 call; the type/value of the static field at [type GOT 0x41b4000+0xe60, #0x20]; the static-ness/signature of StoreViewManagerBase.PlayMusic; the bodies/effects of TryFinishTransaction, IsStoreScene and PlayMusic.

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