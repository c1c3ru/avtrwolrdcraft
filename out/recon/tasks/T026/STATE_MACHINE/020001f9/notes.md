# Notas — T026/STATE_MACHINE/020001f9 (sub-lote 14, grupo C, lote 4 do T026)

Máquina: `<SaveSharedTextureAsync>d__38`, typedef 503, token `0x020001f9`,
dono `PazuCore.FileManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone,
nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (SHA `ec339b81fae41b35428a39801fcdb23e0a85c4f19c779e98f910ee51a8a3a6da`) —
     confere com a spec em `specs_sub-batch-14.json` (o campo `bytes` da spec, 612, é o
     tamanho do `.bin`, mesma convenção do modelo).
   - `census.bin` (612 bytes, SHA
     `5b2815478eb30c7e1c97ac7aa08de2e0ea6ddcd984e03c75a9c47e884bf19d5e`) — confere com
     `inspection.sha256` do censo e com o `bytes` da spec.
   - `owner.cs` (SHA `572b92899266715e17d4e300f890d023ac4e2c035db8d001173fd43fb3c75fb4`) —
     `FileManager.cs`, baixado da main.

2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em `move-next.asm.txt`
   (SHA `3e73faacc57a63b13706bcc6f498bfc885bccc8231ffc4e7a67147917b150523`, desassembly linear
   da janela inteira, 153 instruções). Cruzamento com o censo (ver `_evidence.json`):
   **153/153 endereços alcançáveis, 30/30 calls, 18/18 taken edges idênticas (strict taken;
   o RET em `0x1c983fc` é contado separadamente, nunca como taken)**. Janela
   `0x1c982f0..0x1c98554`, status `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.

3. **Despacho direto, sem jump table (diferença dos irmãos 020001ef/020001f1).** `ldr state` em
   `0x1c9834c`, `cmp w8,#1`, `b.eq 0x1c98398` (estado 1), `cbnz 0x1c983f0` (qualquer outro
   estado, incluindo -1, retorna `false`). Estados 0 e 1 totalmente atribuídos; não há
   `unassigned_case_bodies` neste filho.

4. **Fluxo medido (estados 0 e 1):**
   - Estado 0: `state=-1`; `textureBytes` nulo ou textura já existente
     (`SharedTextureExists`, `0x1c98378`) → `Concat` + `SystemLogError` → `return false`.
   - Estado 0, textura inexistente: `GetSharedTexturePathFromName` → `<path>5__2` (+0x38);
     `IsAndroidBuild` falso → `File.WriteAllBytes` síncrono e junção ao código do estado 1
     na mesma chamada (retorna `false`); Android → `SaveTextureBytesAsync` (coroutine
     aninhada) em `Current`, próximo estado 1, `return true` (único yield).
   - Estado 1: `state=-1`; helper não identificado `0x28e12d0` (dicionário
     `_cachedFileExistsCheck` +0x60, path, static) → `return false` (conclusão).

5. **Região trailing pós-sink (achado principal).** O conjunto alcançável do censo inclui
   `0x1c9849c..0x1c98550` (46 instruções, 13 calls), alcançável só por fallthrough do
   `BL 0x1b88980` em `0x1c98498` sob a hipótese do censo de que todas as chamadas podem
   retornar. A região reatribui `x19` (`mov x19,x0` em `0x1c984a0`), não contém `ret` e
   termina no próximo início de metadados (`0x1c98554`) — é muito provavelmente o início do
   próximo método, não MoveNext. Suas chamadas estão listadas em `calls[]`, mas NÃO são
   atribuídas ao ciclo de vida desta máquina e nenhuma transição é construída a partir dela
   (ver `divergences` no `result.json`).

6. **Metadados do censo.** Ao contrário dos irmãos, este censo traz `metadata_targets` para
   9 chamadas: `SharedTextureExists` (0x06000f32), `String.Concat` (0x0600023e),
   `SystemLogError` (0x0600120c), `GetSharedTexturePathFromName` (0x06000f35),
   `IsAndroidBuild` (0x060011c2), `SaveTextureBytesAsync` (0x06000e8e), `WriteAllBytes`
   (0x06002735), `SystemLogException` (0x0600120d, na região trailing) — copiados verbatim
   para `calls[].target` no `result.json`. Todos os `metadata_targets` desta janela têm
   `file_offset == vaddr - 0x4000`, o que fundamenta o `file_offset` derivado de MoveNext
   (`0x1c942f0`) registrado em `methods.move`.

7. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__38` nas linhas 53–91 (6 campos:
   `<>1__state` +0x10, `<>2__current` +0x18, `textureBytes` +0x20, `textureName` +0x28,
   `<>4__this` +0x30, `<path>5__2` +0x38); factory `SaveSharedTextureAsync` nas linhas
   330–331 com `[IteratorStateMachine]`; `_cachedFileExistsCheck` (+0x60) linha 247;
   `GetSharedTexturePathFromName` linha 298; `SharedTextureExists` linha 344.
   `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs,
   linhas 75–89; getters com hint `//Length: 8` — hint, não corpo medido).

8. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

9. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token
   `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads
   StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início
   **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 153 instr. (censo), 612 B, arestas, 30 calls (censo) | `census.json` + `census.bin` | `ec339b81…` / `5b281547…` |
| Desassembly MoveNext linear, 153 instr. (esta rodada) | `move-next.asm.txt` | `3e73faac…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `572b9289…` |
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

- **Região trailing incluída pelo censo:** o conjunto alcançável do censo (153 instruções)
  inclui `0x1c9849c..0x1c98550` (46 instruções), que só é alcançável por fallthrough do
  sumidouro de null — muito provavelmente o início do próximo método, não MoveNext. Detalhe
  em `divergences` no `result.json`; nenhuma transição é construída a partir dela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine (does it throw, return, or never return; the fallthrough into the trailing region is unproven).
- **U2** — Unidentified no-metadata call target 0x28e12d0 (dictionary, path, static) plus the identities of the classes initialized by 0x1b886e8. Nenhuma chamada ao guard helper 0x1b8885c existe nesta janela.
- **U3** — Unity scheduler semantics of the single yield (nested coroutine) and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (SharedTextureExists, GetSharedTexturePathFromName, IsAndroidBuild, SaveTextureBytesAsync, WriteAllBytes, Concat, SystemLogError) and of helper 0x28e12d0; in particular what 0x28e12d0 does to the _cachedFileExistsCheck dictionary.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window; the trailing region is excluded).
- **U6** — Helper internals: 0x1b886e8 (lazy class init, 6 calls) and 0x1b88694 (write barrier, 2 calls); trailing-region helpers 0x1b886fc and 0x1b88dac are likewise unidentified. Nenhuma chamada ao allocation helper 0x1b88970 existe na janela de MoveNext.
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and effects: the error-message static strings, the AndroidFileManager instance identity, and what 0x28e12d0 does to the file-exists cache after a save.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
- **Sem U12** — não há jump table neste filho: o dispatch é direto e os estados 0 e 1 estão totalmente atribuídos.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
