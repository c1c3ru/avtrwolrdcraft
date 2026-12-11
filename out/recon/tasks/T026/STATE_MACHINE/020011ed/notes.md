# Notas — T026/STATE_MACHINE/020011ed (sub-lote 11 do lote 2, T026)

Máquina: `<SyncUserPostLogin>d__4`, typedef 4587, token `0x020011ed`,
dono `PWC.AWCloud.AWCloudUserLinkMethods`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (260 bytes, SHA `5c68dec0…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **65/65 endereços alcançáveis, 8/8 calls, 11/11 taken edges idênticos** ao `census.json` (SHA `7076cb83…`), incluindo o `blr x9` em `0x2168a18` (chamada indireta, alvo nulo no censo). Janela `0x2168928..0x2168a2c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2168954`, `cmp #1` → estado 1 (`0x2168990`), `cbnz -> 0x2168a1c` (qualquer outro estado → `false`).

   - Estado 0 (`0x216896c`): `state=-1`; `PazuCore.PazuCloud.User.InitIfNeeded` em `0x2168988`; junta-se ao corpo comum de poll em `0x2168998`.

   - Corpo comum (`0x2168998`): segunda guarda de lazy-init para o mesmo slot GOT (`[0x44fa000,#0x84]`, `0x21689bc`) e guarda de tipo (`0x21689d4`); lê um booleano estático via ponteiro de tipo GOT `0x41ae000+0xf98` (`[type,#0xb8]` → byte, `0x21689dc`/`0x21689e0`): verdadeiro → yield nulo, `state = 1`; falso → caminho de término.

   - Término (`0x2168a04`): `onFinish` (+0x20) nulo → `return false` sem invocar; não nulo → invocado via `blr` (`0x2168a18`) e `return false`.

   - **Sem sumidouro de nulo**: os únicos `cbz` são o teste do booleano (`0x21689e4`) e o teste de `onFinish` nulo (`0x2168a08`) — ambos desvios normais, não sumidouros.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 64–78; getters com hint `//Length: 8` nas linhas 54/60 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2591 bytes, SHA `9f08f664…`, re-verificado): classe `d__4` nas linhas 45–80 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `onFinish` +0x20), factory `SyncUserPostLogin` nas linhas 98–99 com `[IteratorStateMachine]` (método estático).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 65 instr., 260 B, arestas, 8 calls | `census.json` + `census.bin` | `7076cb83` / `5c68dec0` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `96375d9d` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `9f08f664` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 2087, cópia em batch-02/inputs/tasks_rev2087.json, baixada da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null yields (one frame each) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — onFinish target, side effects and exceptions; whether it is ever non-null, and when, is outside this window. The identity of the static boolean polled at [type,#0xb8] (owner type/field name) is also NOT resolved — only the GOT slot (0x41ae000+0xf98) and the InitIfNeeded declaring type (PazuCore.PazuCloud.User) are known.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
