# Notas — T026/STATE_MACHINE/020001e1 (sub-lote 14 do lote 4, T026)

Máquina: `<SaveTextureBytesAsync>d__24`, typedef 479, token `0x020001e1`,
dono `PazuCore.AndroidFileManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2824 bytes, SHA `6d09c9c873ab2aa65043b014a3ee60a0de3524c4bf81f95f45cce09093cf2ae9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **605/605 endereços alcançáveis, 119/119 calls, arestas taken idênticas (75/75), RET idêntico (1/1)** ao `census.json` (SHA `64a3f4df2444b9173f33ed7f086434ae5bb74252d08eff9b7b99c8aed76b288f`). Janela `0x1c8dc60..0x1c8e768`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Divergência D1**: o desassembly linear tem **706 instruções** — 101 a mais que o censo (ver item 4).

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1c8ddd8`, `cmp #1` → estado 1 (`0x1c8de5c`), `cbnz -> 0x1c8e328` (qualquer outro estado → `false`). Guarda lazy-init de 27 classes antes do despacho (`0x1c8dc90-0x1c8ddc8`), executada só na primeira chamada (byte `[0x44f9000+0xc02]`, testado em `0x1c8dc84`, marcado em `0x1c8ddd0`).

   - Estado 0, caminho local (`0x1c8ddec`): `state=-1`; `<>4__this` nulo → sumidouro; `CreateTexturePathFromName` em `0x1c8de04`; `_savingFilesAppsPackage == Application.get_identifier()` → `File.WriteAllBytes` em `0x1c8de54` → `return false` na mesma chamada, sem yield.

   - Estado 0, caminho externo (`0x1c8de88`): aloca `<>8__1` (+0x38); `Path.GetFileName` em `0x1c8ded8` e o resultado **sobrescreve** `textureName` (+0x28); `TryGetValue`-shaped em `0x1c8df08` — hit → `return false` (já salvando); miss → aloca `AndroidFileSaver`, `Dictionary.Add`-shaped em `0x1c8df68`, `AndroidJavaClass` + array de 3 argumentos (fileName, string concatenada, `sbyte[]` convertido via `0x1c8e0ac`/`0x1c8e0d8`), chamada Java estática em `0x1c8e130`, resultado em `saver.saver` (+0x10), `AndroidJavaObject.Call` em `0x1c8e1c4`.

   - Estado 0, yield (`0x1c8e1c8`): tag `w22=0xb`, busca em tabela de interface (`0x1c8e1d0-0x1c8e214`) → `blr` em `0x1c8e360`; criação do delegate do predicado (`0x1c8e374-0x1c8e3a0`, ponteiro de método do slot estático `[0x41ae000+0x4a0]`); `WaitUntil` alocado em `0x1c8e3b0`, `.ctor` em `0x1c8e3c0`; `Current = WaitUntil` em `0x1c8e3c4`, `state=1` em `0x1c8e3d8`, `return true`.

   - Estado 1 (`0x1c8de5c`): `state=-1`; `<>8__1`/`androidFileSaver` nulos → sumidouro; `isSucceeded` (+0x18) lido em `0x1c8de78` — 0 → caminho de erro (`0x1c8e218`: array de 5 strings, `String.Concat(string[])`, `Utils.SystemLogError`); depois limpeza (`0x1c8e2fc`): `Dictionary.Remove`-shaped em `0x1c8e314`, `<>8__1 = null` em `0x1c8e320`, `return false`. `isSavingFinished` (+0x19) **nunca é lido** nesta janela — o predicado do `WaitUntil` (`b__0`, owner.cs:43) não foi medido.

   - Sumidouros: 19 `cbz` → `BL 0x1b88980` (14 para `0x1c8e718`, 1 para `0x1c8e3e0`, 4 para `0x1c8e3f8/0x1c8e3fc/0x1c8e400/0x1c8e404`); 13 → `BL 0x1b88988` (3 para `0x1c8e3e4/0x1c8e3e8/0x1c8e3ec`, 10 para `0x1c8e598`); 3 → `BL 0x1b889a4` (seguidos de `BL 0x1b8884c`); 1 → `BL 0x1b88978` (via `cbnz x24` em `0x1c8e364`). Efeitos desconhecidos (U1). O bloco de sumidouros termina em `b #0x1c8e5e4` (`0x1c8e42c`).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 113–127; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__24` nas linhas 91–128 (6 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `textureName` +0x28, `fileBytes` +0x30, `<>8__1` +0x38), factory `SaveTextureBytesAsync` nas linhas 244–245 com `[IteratorStateMachine]`; `<>c__DisplayClass24_0` nas linhas 37–43 (`androidFileSaver` +0x10, `b__0` linha 43); `AndroidFileSaver` nas linhas 131–135 (`saver` +0x10, `isSucceeded` +0x18, `isSavingFinished` +0x19).

4. **Divergência D1 (a principal desta rodada)** — o `.bin` contém **101 instruções fora do conjunto alcançável do censo**: uma jump table de 8 instruções `b` em `0x1c8e430-0x1c8e44c` (7 → `0x1c8e5e4`, 1 → `0x1c8e5cc`), o bloco de entrada em `0x1c8e450-0x1c8e594`, 4 entradas `b` em `0x1c8e5c0-0x1c8e5e0` e `0x1c8e754-0x1c8e758`. São 19 calls e 24 arestas taken a mais no desassembly. **Não existe nenhum `br`/`adr` (salto computado) nas 706 instruções**, e nenhum branch direto da janela aponta para a tabela — portanto o mecanismo de entrada na tabela **não foi provado**. A entrada `0x1c8e5e4` é alcançada pelo fluxo medido (`b` em `0x1c8e42c`); as entradas `0x1c8e450` e `0x1c8e5cc`, só pela tabela. A região contém o store `isSavingFinished=true` (`strb` em `0x1c8e710`) seguido de `b #0x1c8e374` (de volta à criação do `WaitUntil`), um caminho de log de erro (`0x1c8e67c-0x1c8e6f8`) e termina em tail calls (`0x1c8e760`/`0x1c8e764`) sem `ret` na janela. Se é código frio do próprio `MoveNext` ou corpo de um método adjacente dentro da janela, **não foi provado** (U12).

5. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 605 instr. (censo), 2824 B, arestas, 119 calls (censo); 706 instr. / 138 calls (desassembly) | `census.json` + `census.bin` | `64a3f4df…` / `6d09c9c8…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a24e26e6…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f1b676c7…` |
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

- **D1** — desassembly linear (706 instruções) vs censo alcançável (605): 101 instruções, 19 calls e 24 arestas taken a mais, todas na região fora-de-linha `0x1c8e430-0x1c8e768` (jump table + blocos de invocação de delegate). Todos os 119 calls, as 75 arestas taken e o RET do censo conferem exatamente. A diferença de fallthrough é só modelagem (o censo lista os dois desfechos de cada branch condicional).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink), 0x1b88988 (bounds-failure sink), 0x1b88978, 0x1b889a4, 0x1b8884c — exact semantics on the null/bounds/error paths in this machine.

- **U2** — Unidentified no-metadata call targets (Dictionary-shaped helpers, conversão de array, chamada Java estática, delegate-ctor, helpers 0x3f93xxx, tail calls) and the guard helper 0x1b8885c, plus the identities of the classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return WaitUntil` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (CreateTexturePathFromName, File.WriteAllBytes, AndroidJavaObject.Call, WaitUntil..ctor, SystemLogError, etc.) and of the b__0 predicate; in particular what the interface blr targets do, what sets isSucceeded/isSavingFinished, and whether the WaitUntil predicate is b__0.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init, 27 calls), 0x1b88970 (allocation, 6 calls) and 0x1b88694 (write barrier, 20 calls).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here. The queue entry, the AndroidJavaObject and the Java-side save are left in place on the terminal paths; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and GOT slot meanings: which string/class each of the 65 adrp static slots holds, and what the concatenated strings say in game terms.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — The 101-instruction out-of-line region (jump table + invoke blocks): how it is entered, whether it belongs to MoveNext or to an adjacent method laid out inside the inspection window, and which callback it implements.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- A divergência D1 é o ponto principal para a revisão: a região fora-de-linha está medida como bytes (com o store `isSavingFinished=true` e o salto de volta para `0x1c8e374`), mas seu mecanismo de entrada e sua identidade não foram provados — o contrato não afirma que ela pertence ao `MoveNext`.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
