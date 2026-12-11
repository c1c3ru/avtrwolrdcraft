# Notas — T026/STATE_MACHINE/020006f9 (sub-lote 1 do lote 1, T026)

Máquina: `<OnRainIntensityChangeWithDelay>d__20`, typedef 1783, token `0x020006f9`,
dono `Game.Level.LevelParticleSpawnOnDropArea`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (988 bytes, SHA `7b5e374f67153c539596e91fa2ef05f49771cef17699e1b05456f06ec8c45fe2`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `9ba358f31fd10a434b36e2b8ac68b43395be4ba59ddba4f7aa453711e5764fac`). Cruzamento com o censo: **247/247 endereços alcançáveis, 39/39 calls, 37/37 taken edges idênticos** ao `census.json` (SHA `c8efa0eaec74c239329f8ea131f44a17dab4ff930138476ebf257ee51cdf1565`; o censo usa kind `taken` para todas as taken edges, mais uma RET de alvo nulo — contagens reconciliadas por pares (site,target), ignorando os rótulos de kind). Janela `0x1dd0280..0x1dd065c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1dd0300`, `cmp #1` → estado 1 (`0x1dd0360`), `cbnz -> 0x1dd0594` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1dd0314`): `state=-1`; `WaitForSeconds(_intensityChangeDelay)` (float de `+0x44`); `Current = wait`, `state = 1`, `true`.

   - Estado 1 (`0x1dd0360`): `state=-1`; `get_emission` (módulo guardado na PILHA em `[sp,#0xa8]` — esta máquina NÃO tem campo `<emissionModule>` hoisted); gates: objeto estático (`op_Implicit`), parent nulo (`op_Inequality`), nome do parent `Contains` dois literais (GOT `0x41b8000+0x960` e `+0x958`, conteúdos não lidos — U10); caminho do shape: `_shape` → `[shape,#0x38]` → comprimento em `+0x10`; `> 5` → só `Play`; `(1<<len) & 0x35 == 0` (len 1 ou 3) → T4; senão (len 0/2/4/5) compara `_weatherType` com o int estático: igual → `CalculateEmissionRateBasedOnPolygons` → `MinMaxCurve.op_Implicit` → `set_rateOverTime`; diferente → rate 0.0 → `set_rateOverTime`. Len 1: rate = float em `[shape-field,#0x14]` × float estático `[GOT 0x41ad000+0x408,#8]` (se clima igual) ou 0.0; len 3: nenhum rate é setado. Em todos os sub-caminhos: `ParticleSystem.Play` e `false`.

   - Sumidouro de nulo: **13** `cbz` → `BL 0x1b88980` em `0x1dd0658` (última instrução da janela); efeito desconhecido (U1). Helpers `0x1b8885c` ×7 (U2), init `0x1b886e8` ×8 (7 no prólogo + 1 no estado 1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3569 bytes, SHA `10c4b48b7cb24f3a0b3cf12f584a3608792a12beba1e989671828b40bc5271c1`, re-verificado): classe `d__20` nas linhas 6–41 (3 campos: `<>4__this` +0x20), factory `OnRainIntensityChangeWithDelay()` (sem argumentos) na linha 101. Campos do dono medidos nas linhas 44–54: `_weatherType` +0x20, `_shape` +0x28, `_particleSystem` +0x30, `_emissionRate` +0x38, `_worldIntensityChangeDelay` +0x3C, `_levelIntensityChangeDelay` +0x40, `_intensityChangeDelay` +0x44, `_isInit` +0x48.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **Nota de cruzamento com 020006f7** — o censo DESTE filho resolve com metadados quatro endereços que no filho 020006f7 (mesmo libil2cpp.so, mesma base HEAD `9491571f`) estavam sem metadado e foram registrados lá como não resolvidos (U4): `0x3d0ec9c` ParticleSystem.get_emission (token `0x06000019`, mdi 118880), `0x3cce6d0` Object.get_name (token `0x060007a9`, mdi 87041), `0x3d102dc` MinMaxCurve.op_Implicit (token `0x06000085`, mdi 118988), `0x3d0f668` EmissionModule.set_rateOverTime (token `0x06000041`, mdi 118920). Isso confirma as inferências de forma de chamada feitas em 020006f7, mas o contrato de 020006f7 já foi construído com U4 — a reconciliação fica para a fase de revisão.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 247 instr., 988 B, arestas, 39 calls | `census.json` + `census.bin` | `c8efa0ea…` / `7b5e374f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `9ba358f3…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `10c4b48b…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the bodies/effects of CalculateEmissionRateBasedOnPolygons, MinMaxCurve.op_Implicit, EmissionModule.set_rateOverTime and ParticleSystem.Play beyond the measured calls; the identity of the [shape,#0x38] object and its fields; the contents of the two String.Contains literals; the identities of the static type/fields used in the weather comparisons.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The String.Contains literals' contents; the static float/int values and names.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.