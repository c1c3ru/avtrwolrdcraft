# Notas — T026/STATE_MACHINE/020001f1 (sub-lote 14, grupo C, lote 4 do T026)

Máquina: `<TransitAfterAnimationEnd>d__8`, typedef 495, token `0x020001f1`,
dono `PazuCore.CompanySplashManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone,
nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (SHA `632d5b49df96b636e1c0defa7e7891a74ae1dc64f9c4b9c9689863c31ae79b17`) —
     confere com a spec em `specs_sub-batch-14.json` (o campo `bytes` da spec, 404, é o
     tamanho do `.bin`, mesma convenção do modelo).
   - `census.bin` (404 bytes, SHA
     `ab7e415dbcf9a53ebbb2f84b0e84c07b56bb4369246b4f5265fee2eaac076ae4`) — confere com
     `inspection.sha256` do censo e com o `bytes` da spec.
   - `owner.cs` — `CompanySplashManager.cs`, baixado da main (SHA em `_evidence.json`).

2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em `move-next.asm.txt`
   (desassembly linear da janela inteira, 101 instruções). Cruzamento com o censo (ver
   `_evidence.json`): **32/32 endereços alcançáveis, 3/3 calls, 2/2 taken edges idênticas
   (strict taken; o RET em `0x1c939e4` é contado separadamente, nunca como taken)** no
   conjunto alcançável do censo. Janela `0x1c93858..0x1c939ec`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.

3. **O censo é INCOMPLETO para este filho (achado principal).** O conjunto alcançável do censo
   tem só 32 instruções numa janela de 404 bytes porque o censo não conseguiu seguir o
   `br x10` indireto (jump table) em `0x1c938c0` — a aresta desse site tem `target: null,
   inside: false`. O desassembly linear independente do mesmo `.bin` verificado encontra
   **101 instruções**: as 69 além do conjunto do censo são os 4 corpos de `case` do switch
   (estados 0..3), código real (não dados): stores de `state=-1` na entrada de cada corpo,
   3 stores de `Current` com write barrier, 3 saídas de yield (próximos estados 1, 2, 3) e
   1 corpo de conclusão. Os 10 BLs adicionais e as 6 arestas taken adicionais estão no
   `_evidence.json` (`linear_calls`, `linear_taken_edges`).

4. **Despacho certificado (recorte):** guarda lazy-init com 3 BLs `0x1b886e8` (flag em
   `[x20,#0xc2e]`, base `0x44f9000`); `ldr state` em `0x1c9389c`, `cmp w8,#3`, `b.hi 0x1c939d4`
   — estado fora de 0..3 (incluindo -1, unsigned) retorna `false`; estado em 0..3 vai para a
   jump table: `x9 = 0xb3218c` (4 entradas uint8 na .rodata de `libil2cpp.so`, ausente),
   `x10 = 0x1c938c4 + (byte << 2)`, `br x10` em `0x1c938c0`. O despacho também carrega
   `<>4__this` (+0x20) em `x0`, consumido pelos corpos C e D (`cbz`/`strb` em `0x1c9397c`/
   `0x1c93984` e `BL 0x1c936ac` em `0x1c939d0`). Caminho de retorno compartilhado em
   `0x1c939d4`–`0x1c939e4` (`w20` = 1 yield, 0 conclusão/fora de alcance; `ret` em
   `0x1c939e4`). Sumidouro de null `0x1b88980` em `0x1c939e8` (última instrução da janela,
   fora do conjunto do censo).

5. **Corpos de case SEM atribuição de estado (U12 — lacuna principal).** Os 4 corpos estão em
   `unassigned_case_bodies` no `result.json`, com conteúdo e saídas medidos, mas NENHUM número
   de estado é atribuído a nenhum corpo: a tabela em `0xb3218c` vive em `libil2cpp.so` (ausente
   localmente). Entradas: `0x1c938c4` (índice 0), `0x1c938e8` (9), `0x1c93974` (44),
   `0x1c939c4` (64). O corpo A dá yield null com próximo estado 1 (limpando `Current` antes);
   o corpo B chama o método não identificado `0x1caea7c` (8 argumentos, `s0 = s1 = 1.0`) e dá
   yield com o objeto de `0x3cd11cc` (argumento float 2.0), próximo estado 2; o corpo C seta
   `<>4__this._isSaidPazu` (+0x31, `owner.cs` linha 49) e dá yield com o objeto de `0x3cd11cc`
   (float 3.0), próximo estado 3; o corpo D chama o método in-binary `0x1c936ac` e retorna
   `false`. A cadeia de próximos estados (1, 2, 3, conclusão, em ordem de entrada) é
   consistente com — mas NÃO prova — o mapeamento sequencial estado 0→`0x1c938c4`,
   1→`0x1c938e8`, 2→`0x1c93974`, 3→`0x1c939c4` (bytes da tabela `[0, 9, 44, 64]`). Um revisor
   com os bytes da tabela resolve U12 por `target = 0x1c938c4 + (table[state] << 2)`.

6. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 6–41 (3 campos:
   `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20); factory
   `TransitAfterAnimationEnd` nas linhas 63–64 com `[IteratorStateMachine]`; campos do dono
   `_banner` +0x20, `_skeletonGraphic` +0x28, `_didCallLoadNextScene` +0x30, `_isSaidPazu`
   +0x31 (linhas 43–49); métodos LoadNextScene linha 53, MoveToTheNextScreen linha 55,
   `SetBannerSprite` linha 57, `SetLogoOrientation` linha 59, `Start` linha 61.
   `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs,
   linhas 25–39; getters com hint `//Length: 8` — hint, não corpo medido).

7. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

8. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token
   `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads
   StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início
   **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 32 instr. (censo), 404 B, arestas, 3 calls (censo) | `census.json` + `census.bin` | `632d5b49…` / `ab7e415d…` |
| Desassembly MoveNext linear, 101 instr. (esta rodada) | `move-next.asm.txt` | ver `_evidence.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `_evidence.json` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | `0c721ad7…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **Censo incompleto (jump table):** o conjunto alcançável do censo (32 instruções) cobre só
  o despacho e a cauda; o desassembly linear do mesmo `.bin` verificado encontra 101
  instruções — os 4 corpos de case estão presentes como bytes, mas fora do conjunto do censo
  porque o censo não seguiu o `br x10` em `0x1c938c0`. Detalhe em `divergences` no
  `result.json` e em `unassigned_case_bodies` (sem atribuição de estado).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.
- **U2** — Unidentified no-metadata call targets (0x1caea7c, 0x3cd11cc, 0x1c936ac) plus the identities of the classes initialized by 0x1b886e8. Nenhuma chamada ao guard helper 0x1b8885c existe nesta janela.
- **U3** — Unity scheduler semantics of the yields and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed/in-binary callees; in particular what 0x1caea7c does with its 8 arguments, what the yielded instruction objects wait on, and whether 0x1c936ac is LoadNextScene.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and game-level meanings: what the phase-2 call does, whether the 2.0/3.0 floats are wait durations, whether 0x1c936ac is LoadNextScene, and what _isSaidPazu gates in game terms.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
- **U12** — State-to-case-body mapping of the jump table (main gap): the 4 index bytes at 0xb3218c live in libil2cpp.so (.rodata), absent locally. The yield-next-state chain (1, 2, 3, completion, in entry order) is consistent with the sequential mapping but does NOT prove it.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9) e do mapeamento da jump table (U12).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
