# Notas — T026/STATE_MACHINE/020001e3 (sub-lote 14 do lote 4, T026)

Máquina: `<Start>d__14`, typedef 481, token `0x020001e3`,
dono `PazuCore.AndroidKeycainManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1260 bytes, SHA `bb67fdf5e2310c9492961b3e8941d164a08f0eae9346102322acbf1eea5725cb`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **315/315 endereços alcançáveis, 62/62 calls, arestas taken idênticas (40/40), RET idêntico (1/1)** ao `census.json` (SHA `dcfb993287e083fb101039ae8450080463647d20254572857ebfbe08049cbaee`). Janela `0x1c8f378..0x1c8f864`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Nenhuma divergência** de endereços, calls ou arestas.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1c8f430`, `cmp #1` → estado 1 (`0x1c8f720`), `cbnz -> 0x1c8f754` (qualquer outro estado → `false`). Guarda lazy-init de 12 classes antes do despacho (`0x1c8f3a0-0x1c8f424`), executada só na primeira chamada (byte `[0x44f9000+0xc0d]`, testado em `0x1c8f394`, marcado em `0x1c8f42c`).

   - Estado 0, HaveData (`0x1c8f444`): `state=-1`; `GetKeychainApiInstance` em `0x1c8f454` → `<keychainApiInstance>5__2` (+0x28); `PlayerPrefs.GetInt` em `0x1c8f480` + `Convert.ToBoolean` em `0x1c8f4ac` → `_haveData` (+0x38 do manager) em `0x1c8f4b4`. Se falso → enumeração de pacotes (`0x1c8f5cc`); se verdadeiro → chamadas Java (`0x1c8f4bc`): helper `0x2630c48` em `0x1c8f538`, resultado zero → `_haveData=false`, `PlayerPrefs.SetInt(key, 0)` em `0x1c8f550`, `AndroidJavaObject.Call` em `0x1c8f5c0`; re-leitura de `_haveData` em `0x1c8f5c4` — set → finish (`0x1c8f794`), clear → enumeração.

   - Estado 0, enumeração (`0x1c8f5cc`): segunda guarda de classe única (slot `0x178`); `GetPazuAppsOnDeviceNotThis` em `0x1c8f604` → `<>7__wrap2` (+0x30, array de pacotes); índice `<>7__wrap3` (+0x38) = 0 em `0x1c8f620`.

   - Loop por pacote (`0x1c8f624`, compartilhado entre estado 0 e estado 1): bounds check (`b.ge` → finish; `b.hs` → sumidouro); elemento `array[i]` em `0x1c8f63c-0x1c8f648`; `_getDataResult=false` em `0x1c8f64c`; array de 1 argumento com o pacote; `AndroidJavaObject.Call` em `0x1c8f6b4`; delegate do predicado + `WaitUntil` (`0x1c8f6b8-0x1c8f700`); `Current = WaitUntil` em `0x1c8f704`, `state=1` em `0x1c8f718`, `return true`. Um pacote por chamada de `MoveNext`.

   - Estado 1 (`0x1c8f720`): `state=-1`; `_haveData` set → finish; `temporaryGetPackage` não-nulo/não-vazio (`IsNullOrEmpty` em `0x1c8f73c`) → finish; senão índice++ em `0x1c8f74c` e volta ao loop (`0x1c8f624`) para o próximo pacote. `_getDataResult` **nunca é lido** nesta janela — o predicado do `WaitUntil` (`b__14_0`, owner.cs:75) não foi medido.

   - Finish (`0x1c8f75c`): `<>7__wrap2 = null` em `0x1c8f75c`; `IsNullOrEmpty(temporaryGetPackage)` em `0x1c8f774` — nulo/vazio → `PlayerPrefs.SetInt(key, 1)` em `0x1c8f790`; `KeychainManager.ClearCache` em `0x1c8f7ac` (alvo `0x1c8f864`, fora da janela); `<IsReady> = true` em `0x1c8f7b8`; `return false`. O caminho other-state (`0x1c8f754`) retorna `false` sem nenhuma limpeza.

   - Sumidouros: 8 `cbz` → `BL 0x1b88980` (6 para `0x1c8f7d0`, 1 para `0x1c8f7d4`, 1 para `0x1c8f7dc`); 2 → `BL 0x1b88988` (`0x1c8f7d8`, `0x1c8f7e0`); 1 → `BL 0x1b889a4` (seguido de `BL 0x1b8884c`). Efeitos desconhecidos (U1). Se um sumidouro retornar, o fluxo cai na continuação de invocação de delegate em `0x1c8f7f4` (helpers `0x3f939e0`/`0x3f939f0`, com checagem de tipo `0x1b88dac`), que volta para `0x1c8f744` (índice++) em caso de sucesso, ou termina em tail calls (`0x1c8f858-0x1c8f860`) sem `ret` na janela.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 28–42; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__14` nas linhas 6–42 (6 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<keychainApiInstance>5__2` +0x28, `<>7__wrap2` +0x30, `<>7__wrap3` +0x38), factory `Start` nas linhas 107–108 com `[IteratorStateMachine]`; predicado `<Start>b__14_0` na linha 75; campos do manager: `_keychainApiInstance` +0x20 (linha 49), `_getDataResult` +0x28 (50), `<IsReady>` +0x29 (52), `temporaryGetPackage` +0x30 (53), `_haveData` +0x38 (54); constante `HAVE_DATA = "v2_PazuCore_AndroidKeychain_HaveData"` (linha 48).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 315 instr. (censo), 1260 B, arestas, 62 calls (censo) | `census.json` + `census.bin` | `dcfb9932…` / `bb67fdf5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ce08a936…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. (A diferença de fallthrough é só modelagem: o censo lista os dois desfechos de cada branch condicional.)

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink), 0x1b88988 (bounds-failure sink), 0x1b889a4 e 0x1b8884c — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified no-metadata call targets (Java-call helper 0x2630c48, delegate-ctor 0x2b2b114, helpers 0x3f93xxx, tail calls, helpers de array/string/JNI) and the guard helper 0x1b8885c, plus the identities of the classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return WaitUntil` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (GetKeychainApiInstance, PlayerPrefs.GetInt/SetInt, AndroidJavaObject.Call, GetPazuAppsOnDeviceNotThis, ClearCache, WaitUntil..ctor) and of the b__14_0 predicate; in particular what the Java calls do, what sets _getDataResult/temporaryGetPackage, and whether the WaitUntil predicate is b__14_0.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init, 12+1 calls), 0x1b88970 (allocation, 2 calls) and 0x1b88694 (write barrier, 7 calls).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here. On the other-state terminal path nothing is cleaned up; whether anything cleans it up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and GOT slot meanings: which string/class each of the 31 adrp static slots holds, including the PlayerPrefs key (candidate: HAVE_DATA, owner.cs:48) and the three Java method-name strings.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- Dois pontos merecem atenção na revisão: (1) o `SetInt(key, 1)` no finish roda **só quando** `temporaryGetPackage` é nulo/vazio — o significado do flag (sucesso vs. "checagem feita") não foi estabelecido; (2) a continuação de invocação de delegate em `0x1c8f7f4` só é alcançada por fallthrough a partir do bloco de sumidouros, então sua execução depende do retorno (não provado) dos helpers de sumidouro.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
