# Notas — T026/STATE_MACHINE/02000eba (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__9`, typedef 3768, token `0x02000eba`,
dono `PWC.BackgroundPlanetSoundHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (284 bytes, SHA `c90fcba23ece6e4a7d727b4c00a7c45ae218919477cae85a7ee2ee11cb0d8ac0`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). O `move-next.asm.txt` já presente (SHA `ab2bca81b9c6e5795ab56a52eb0e1ca277d204715329de4a9716a2f0d07f4093`) foi comparado instrução a instrução com o desassembly fresco: **0 divergências**. Cruzamento com o censo: **71/71 endereços alcançáveis, 10/10 calls, 10/10 taken edges idênticos** ao `census.json` (SHA `7fb2f51781324f27739bc38b288bc570408a4ac4d7cace088ae0dd848942e9be`). Janela `0x2069e14..0x2069f30`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `unknown_control=[]` (sem `br` indireto, sem jump table). A única diferença aparente — o censo lista uma 11ª aresta não-fallthrough, `RET` em `0x2069f28` — é representação: o desassembly a reporta como a instrução `ret` em si; mesmo conteúdo, não é divergência.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2069e58`, `cmp #1` → estado 1 (`0x2069e84`), `cbnz -> 0x2069f1c` (qualquer outro estado → `false`).

   - Estado 0 (`0x2069e6c`): `state=-1` em `0x2069e74` **antes** de qualquer chamada; `get_IsEditor` em `0x2069e78`; se falso, desvia direto para o caminho PlayAmbient (`0x2069ee8`) e termina com `false` sem nenhum yield; se verdadeiro, vai ao bloco de checagem de nulo (`0x2069e8c`).

   - Bloco de checagem (`0x2069e8c`): objeto carregado por cadeia GOT (`0x41ac000+0xb88` → `[x8]` → `[x8,#0xb8]` → `[x8]`), guard helper `0x1b8885c` em `0x2069eb4` (só quando `[x0,#0xe0]==0`), `op_Equality` em `0x2069ec4`; objeto não-nulo → PlayAmbient → `false`; objeto nulo → **único yield da janela**: `Current = null` (`0x2069ecc`), write barrier (`0x2069ed8`), `state = 1` (`0x2069ee0`), `return true`. Não há nenhum `WaitForSeconds` nesta janela — o yield é `yield return null` (um frame).

   - Estado 1 (`0x2069e84`): `state=-1`, re-entra direto no bloco de checagem **sem** re-testar `IsEditor`; objeto ainda nulo → yield null de novo (`state` fica 1); objeto presente → PlayAmbient → `false`. É um laço de espera por frame sem contador nem timeout.

   - Caminho PlayAmbient (`0x2069ee8`): fonte do time-of-day no slot GOT `0x41b8000+0x220` (o mesmo slot do primeiro init — coincidência medida, identidade não certificada); guard helper `0x1b8885c` em `0x2069efc`; `cbz <>4__this` em `0x2069f00` → sumidouro `BL 0x1b88980` em `0x2069f2c` (última instrução da janela); senão `PlayAmbient(<>4__this, w1=[x8,#0x14], w2=0)` em `0x2069f18` e `return false`.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 43–57; getters com hint `//Length: 8` nas linhas 33/39 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2601 bytes, SHA `d69fa484dc5495f90f9537402695fbd35a05ec2a001964a9fab1850d5037e6a2`, re-verificado): classe `d__9` nas linhas 24–59 (3 campos: `<>1__state` +0x10 linha 26, `<>2__current` +0x18 linha 27, `<>4__this` +0x20 linha 28), `<>c__DisplayClass13_0` nas linhas 6–21 (4 campos, inclui `audioSource` +0x20 e `Action<Single>` +0x28), `PlayAmbient(TimeOfDay, bool)` na linha 87, factory `Start` nas linhas 91–92 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, base do lote)** — registro do filho lido em `batch-02/tasks-main.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`, re-verificado): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 71 instr., 284 B, arestas, 10 calls | `census.json` + `census.bin` | `7fb2f517…` / `c90fcba2…` |
| Desassembly MoveNext (verificado nesta rodada) | `move-next.asm.txt` | `ab2bca81…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d69fa484…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/tasks-main.json` (rev 2087) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. (A aresta `RET` do censo é só representação — ver item 1.)

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null <>4__this path in this machine.

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the null check and before the PlayAmbient-path deref (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Effect identities: which object is null-tested at 0x2069e8c, which value feeds PlayAmbient's TimeOfDay argument (w1), PlayAmbient's internals and audible effects, and which branch (editor vs player) the original APK executed.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O único yield é `null` (um frame), sem `WaitForSeconds`; em build player (`IsEditor` falso) a coroutine roda uma vez, chama PlayAmbient e termina sem yield.
