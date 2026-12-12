# Notas — T026/STATE_MACHINE/020005b9 (sub-lote 1 do lote 1, T026)

Máquina: `<WaitForData>d__10`, typedef 1463, token `0x020005b9`,
dono `Game.Store.StoreAvatarPassStatusViewer`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (360 bytes, SHA `af562d7e33cd38cfedd1c3d91d3f58bdf26efc69a69ebfdea9a706fd87ac869b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `0f57290a16fc9a762002074a888846b53804293c79906aed775abb58d8d3256d`). Cruzamento com o censo: **90/90 endereços alcançáveis, 14/14 calls, 9/9 taken edges idênticos** ao `census.json` (SHA `e4dd4597a5c08610cf9bc6317173a8d6db53f3c64b1e2d3ae16b447164f34930`). Janela `0x1d70f90..0x1d710f8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d70fe0`, `cmp #1` → estado 1 (`0x1d71048`), `cbnz -> 0x1d710e4` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d70ff4`): `state=-1`; `WaitForSeconds(1.0f)` criado e guardado em `+0x28`; `<text>` inicializado com o literal de GOT `0x41ac000+0xba0`; cai no bloco compartilhado.

   - Estado 1 (`0x1d71048`): `state=-1`; cai no bloco compartilhado.

   - Bloco compartilhado (`0x1d71050`): `<text> == literal A` (`String.op_Equality`, `0x1d71068`) → `<text> = literal B`; senão `<text> = String.Concat(<text>, literal C)` (`0x1d71094`); escrita virtual no componente de texto `[<>4__this,#0x20]` via vtable `+0x558`/`+0x560` (`BLR`, `0x1d710c4`, método exato não resolvido); `Current = wait`, `state = 1`, `return true`. Os CONTEÚDOS dos 3 literais não foram lidos (ponteiros GOT; metadata ausente).

   - **Sem condição de término na janela**: estados 0 e 1 sempre chegam ao yield e retornam `true`; o único `return false` é o despacho para outros estados. A máquina só para por mecanismo externo (StopCoroutine / destruição do host / Dispose).

   - Sumidouro de nulo: 2 `cbz` convergem para `BL 0x1b88980` em `0x1d710f4` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 90–104; getters com hint `//Length: 8` nas linhas 80/86 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (4349 bytes, SHA `65eed58eb9ce97ef3cfd4bdf05772935504314c4e8b360bfb6e0e726dc280d16`, re-verificado — mesmo arquivo do filho anterior): classe `d__10` nas linhas 69–106 (5 campos), factory `WaitForData()` na linha 138.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 90 instr., 360 B, arestas, 14 calls | `census.json` + `census.bin` | `e4dd4597…` / `af562d7e…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `0f57290a…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `65eed58e…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this / null-text-component paths.

- **U3** — Unity scheduler semantics of the WaitForSeconds(1.0f) yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved. How this never-terminating machine is stopped in the original app was NOT observed.

- **U4** — Callback target/side effects: the exact virtual method called to set the UI text, the field name/type at [<>4__this,#0x20], and the contents of string literals A (GOT 0x41b4000+0x678), B (GOT 0x41ac000+0xba0) and C (GOT 0x41af000+0x80).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The contents of string literals A, B and C, and the exact virtual method behind the text-set call (vtable slots +0x558/+0x560).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.