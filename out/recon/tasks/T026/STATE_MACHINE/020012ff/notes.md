# Notas — T026/STATE_MACHINE/020012ff (sub-lote 11 do lote 2, T026)

Máquina: `<Start>d__9`, typedef 4861, token `0x020012ff`,
dono `PWC.AvatarSpineAnimationsPreview.AvatarSpineAnimationsPreviewManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (144 bytes, SHA `7caa5a529a26475adf16c0f3edc447a81c3d9ad4f2d172718403ea4460a07dde`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **36/36 endereços alcançáveis, 6/6 calls (contando `bl` e `blr`, como o censo faz), 6/6 taken edges idênticos** ao `census.json` (SHA `375d5cfe97b419feaef4d2b8cd101fc0e25678edf0c04d68d022081279131097`). Janela `0x21d1d1c..0x21d1dac`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x21d1d24`, `cmp #1` → estado 1 (`0x21d1d78`), `cbnz -> 0x21d1d98` (qualquer outro estado → `false`).

   - Estado 0 (`0x21d1d3c`): `state=-1` em `0x21d1d40` **antes** de qualquer chamada; `SetSpineProperties` em `0x21d1d4c`; `AvatarMakerManager.Start` em `0x21d1d58` retorna um `IEnumerator` que vira `Current` (`0x21d1d5c`), `state = 1`, `return true`. O yield é um enumerador aninhado, não um `WaitForSeconds`.

   - Estado 1 (`0x21d1d78`): `state=-1`; `Init` no `_dropdownMenu` (`+0xb0`) em `0x21d1d8c`; `CreateGreenScreen` em `0x21d1d94`; `return false` (término, sem yield).

   - Sem lazy class-init guard nesta janela (nenhum `bl 0x1b886e8`, nenhum flag byte) e sem alocação — o valor do yield vem do retorno de uma chamada.

   - Sumidouro de nulo: 3 `cbz` (`<>4__this` nulo nos estados 0/1, `_dropdownMenu` nulo no estado 1) → `BL 0x1b88980` em `0x21d1da8` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2426 bytes, SHA `3bc7858b3e1ad734141bfc88365391a0a76dfc6f56750dce5f69edf24e04e055`, re-verificado): classe `d__9` nas linhas 6–41 (3 campos), `_dropdownMenu` em `+0xb0` (linha 44), factory `Start` nas linhas 89–90 com `[IteratorStateMachine]`. O nome do owner confere com a spec: `PWC.AvatarSpineAnimationsPreview.AvatarSpineAnimationsPreviewManager`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 36 instr., 144 B, arestas, 6 calls | `census.json` + `census.bin` | `375d5cfe…` / `7caa5a52…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `cbe8e92e…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `3bc7858b…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` (rev 2087, baixado da main) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas (contando `blr` como call, como o censo faz).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this on states 0/1, null _dropdownMenu on state 1).

- **U2** — NOT APPLICABLE in this window: no 0x1b8885c guard call exists here, so no unknown of this kind arises for this child.

- **U3** — Unity scheduler semantics of the single nested-enumerator yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback/nested-coroutine target and callee effects: when and how Unity runs the nested enumerator returned by AvatarMakerManager.Start, and the side effects/exceptions of SetSpineProperties, Init and CreateGreenScreen, are outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper write-barrier internals (0x1b88694). No init/allocation helper unknown arises here (neither is called).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — NOT APPLICABLE in this window: no unmeasured .rodata literal is read here.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
