# Notas — T026/STATE_MACHINE/0200019e (sub-lote 14, grupo A, lote 4 do T026)

Máquina: `<LoadIcon>d__17`, typedef 412, token `0x0200019e`,
dono `PazuCore.MoreGamesButton`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (60.484 bytes, SHA
     `719cdac8e6583136a1be13d28f29cad61ae78e375ca8ac14e71d8de5271b712c`) —
     confere com a spec em `specs_sub-batch-14.json`.
   - `census.bin` (1.112 bytes, SHA
     `fa02fe0ac04d2171f6350c52f79b94b46a301bb7c758051fcb86bf6da18e4771`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.135 bytes, SHA
     `7c15cabd66960d8813341de6e19e6f98ac5b3c0bdf8dfb496fe58531dfdc3d2b`) —
     mesmo arquivo do filho 0200019d (mesmo dono), mesmo SHA.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `22b0cca6624bd61b64ec475301023d5d071c7d80bc615fa57590470d690863ad`). Cruzamento com o censo (ver `crosscheck.json`): **278/278 endereços alcançáveis, 44/44 calls,
   36/36 taken edges idênticos** — cobertura total, sem jump table, sem
   instruções fora do censo. Janela `0x23d40f4..0x23d454c`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`. Correção de ferramenta nesta rodada: o `crosscheck.py` excluía arestas de salto para trás (alvo < site); a aresta do censo `0x23d4544 → 0x23d451c` só foi encontrada após a correção. Os crosschecks dos filhos 02000199 e 0200019d foram regenerados com o script corrigido e os SHAs não mudaram.
3. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho linear por `cmp`: `cmp #1` → estado 1 (`0x23d4304`), `cbnz -> 0x23d4528` (qualquer outro estado → `false`). Guarda lazy-init de 12 classes antes do despacho (`0x23d4100-0x23d41a4`).

   - Estado 0 (`0x23d41bc`): `state=-1`; constrói a display class `<>c__DisplayClass17_0` (alocação + `Object..ctor`, `<>8__1` em `+0x28`, `<>4__this` da closure em `+0x10`); verifica a flag `[x8,#0x88]` da cadeia estática `[0x41ae000+0x780]`: se setada, cai direto no corpo do estado 1 (`0x23d432c`) **na mesma chamada** — a máquina pode completar sem yield; senão constrói o predicado `Func<Boolean>` (alocação + `BL 0x2b2b114`, cache em `[x0,#8]!`) e o `UnityEngine.WaitUntil` (`BL 0x3cd1334`, token `0x060007ec`, mdi 87108, pc 1), `Current = WaitUntil`, estado 1, `return true`.

   - Estado 1 (`0x23d4304`, junção `0x23d432c`): `state=-1`; `LibraryData.GetFeaturedGame` (`BL 0x1cfe568`, token `0x060017bb`, mdi 6074); jogo vai para `closure.game` (`+0x18`) e `owner._game` (`+0x68`); `TextureLoading.Show(owner.textureLoading +0x38)`; `Behaviour.set_enabled(owner.moreGamesImage +0x28, false)`; `RemoteAssetsManager.DownloadTextureIfNeeded(..., game+0x28, 0, 1, 0)`; constrói dois `System.Action` (um com o helper `BL 0x28802a0`, outro com `System.Action..ctor BL 0x32cd13c`); `RemoteAssetsManager.RequestTexture(manager, textureName, callback1, callback2, 0)`; `return false` — conclusão; o resultado da textura chega de forma assíncrona pelos callbacks `<LoadIcon>b__1`/`b__2` (linhas 27/29 da display class).

   - Erros: cadeia do jogo nula (`0x23d4350/0x23d4358`) → `SystemLogError` com a string `[0x41dd000+0xb30]` (`0x23d4510`); jogo nulo → `SystemLogError` com a string `[0x41b0000+0x620]` (`0x23d453c`); ambos retornam `false`. Sumidouro: 16 `cbz` → `BL 0x1b88980` em `0x23d4548` (última instrução da janela). Sem sumidouros de bounds/cast (sem array, sem cast check).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 92/94/97/100/103/106).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__17` nas linhas 72–107 (4 campos: `<>1__state` `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<>8__1` `+0x28`), display class `<>c__DisplayClass17_0` linhas 20–31 (`<>4__this` `+0x10` linha 22, `game` `+0x18` linha 23, `<LoadIcon>b__1` linha 27, `<LoadIcon>b__2` linha 29), classe `<>c` linhas 6–18 (predicado `<LoadIcon>b__17_0` linha 15, campo estático `<>9__17_0` linha 9), factory `LoadIcon()` com `[IteratorStateMachine]` nas linhas 150–151; campos do dono acessados: `moreGamesImage` `+0x28` (linha 115), `textureLoading` `+0x38` (linha 119), `_game` `+0x68` (linha 127).
5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, disposição `conditional_dependency_pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido. Verificado contra o arquivo local na rodada do filho 2 (tokens, vaddrs e literais conferem).
7. **Confirmação cruzada com o filho 02000199**: este censo prova, com `metadata_targets`, que `0x3cd1334` = `UnityEngine.WaitUntil..ctor` (token `0x060007ec`, mdi 87108, pc 1) — o mesmo callee usado no yield do estado 1 do contrato parcial de 02000199 (corpo A, `BL 0x3cd1334`), onde estava apenas como cross-reference. O objeto de yield lá é, portanto, um `WaitUntil` construído a partir de um delegado `Func<Boolean>` via `BL 0x2b2b114`, o mesmo par de helpers visto aqui em `0x23d42b0`/`0x23d42e4`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 278 instr. (censo), 1112 B, arestas, 44 calls (censo) | `census.json` + `census.bin` | `719cdac8…` / `fa02fe0a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `result.json` (capstone 5.0.7) |
| Cross-check 278/278, 44/44, 36/36 | `crosscheck.json` | `7e70faaf…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `7c15cabd…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, baixado da main) | `40c16953…` |
| Aceite do filho / escopo do sub-lote 14 | `specs_sub-batch-14.json` | `0c721ad7…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. O censo deste filho ainda confirma a identidade do callee de yield do filho 02000199 (ver item 7 acima). Bug de ferramenta corrigido nesta rodada (ver item 2).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.
- **U2** — Static identities: which managed statics the 13 GOT slots denote, what the [x8,#0x88] flag byte means, and what the featured-game source chain is.
- **U3** — Unity scheduler semantics of yielding the WaitUntil — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (Object..ctor, WaitUntil..ctor, GetFeaturedGame, TextureLoading.Show, Behaviour.set_enabled, DownloadTextureIfNeeded, RequestTexture, SystemLogError, Action..ctor, delegate helpers 0x2b2b114/0x28802a0); what GetFeaturedGame returns and when; what the two Action callbacks do on the texture result.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (16×), 0x1b88694 (7×), 0x1b8885c (5×), 0x1b88970 (5×), 0x28802a0, 0x2b2b114.
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The started texture request and its two callbacks are left pending on every exit path; whether anything cancels them is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior). The factory is invoked by the parent machine <Init>d__16 (0200019d state 0).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and string meanings: the two error-log strings, the texture-name slot game+0x28, and the flag byte [x8,#0x88] in game terms.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, espera aninhada, parada e destruição do host vivem fora deste recorte.
- Diferente do filho 02000199, **não há jump table aqui**: o despacho é linear por `cmp` e o censo cobre 100% da janela (278/278). Não há `unassigned_case_bodies`.
- Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- O registro do método no censo **não traz `image` nem `file_offset`**; o `file_offset` `0x23d00f4` foi derivado como `vaddr − 0x4000` (delta provado pelo censo do filho 0200019d). O token/mdi/vaddr da factory foram pinados pelos `metadata_targets` do censo do filho 0200019d.
- A certificação final depende de T024/T025 (U9).
- Gate mecânico pré-entrega rodado nesta rodada (ver `gate.py`): endereços citados conferidos contra o desassembly, linhas `.cs` conferidas como declarações, taken estrito 36/36 vs RET 1, ids U<n> únicos, metadados do censo verbatim.
