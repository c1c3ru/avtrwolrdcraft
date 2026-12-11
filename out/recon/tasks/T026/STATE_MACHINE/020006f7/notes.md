# Notas — T026/STATE_MACHINE/020006f7 (sub-lote 1 do lote 1, T026)

Máquina: `<OnRainIntensityChangeWithDelay>d__12`, typedef 1781, token `0x020006f7`,
dono `Game.Level.LevelParticleSpawnInArea`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1048 bytes, SHA `bc7cfcd5450b50ee1fdb077bb417861b49dfeca8b8a9d5efa6ed5c8b2b574820`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `b36bed50f023a71df3ca8c328cad8e46ed347f3c8fa086fd2f7ca474119feb5c`). **DIVERGÊNCIA D1 (censo severamente incompleto)**: o censo cobre só **44/262** instruções (17%) — ele para no dispatch por jump table (`br x10` em `0x1dcdd20`, kind `BR`, target `None`, `inside=False`); as 5 case blocks (218 instruções) não estão no censo. Calls: censo 4 (só os 4 init BLs do prólogo) vs **39 BL sites** no desassembly; taken edges: censo 2 vs **26** arcos diretos (mais o `br` indireto). O contrato foi construído a partir do desassembly do `.bin` SHA-verificado, não do censo. Janela `0x1dcdc94..0x1dce0ac`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho por **jump table**: `cmp state,#4; b.hi 0x1dce040` (estado > 4 → `false`); base `0xb5599a`, `adr 0x1dcdd24`, `ldrb [x9,x8]`, `add x10,x10,x11,lsl #2`, `br x10`. Os bytes da tabela (em `0xb5599a`) NÃO foram lidos (U10); os 5 blocos foram identificados pelos endereços de código (estado 0 = `0x1dcdd24`, 1 = `0x1dcdd70`, 2 = `0x1dcdea4`, 3 = `0x1dcdf40`, 4 = `0x1dcdfb4`) e a correspondência estado→bloco é confirmada pelos valores de estado escritos em cada yield.

   - Estado 0 (`0x1dcdd24`): `state=-1`; `WaitForSeconds(_intensityChangeDelay)`; `Current = wait`, `state = 1`, `true`.

   - Estado 1 (`0x1dcdd70`): `state=-1`; carrega o módulo de emissão de `_particleSystem` (BL `0x3d0ec9c`, não resolvido — U4); compara um int estático (tipo em GOT `0x41ad000+0x410`) com `_weatherType`. Igual: calcula `rate = (_area.y - _area.x) * float_estatico * _emissionRate`, divide por 15 se o nome contém o literal (GOT `0x41b8000+0x938`, conteúdo não lido — U10), seta `rateOverTime`, se `weatherType == 0` chama `0x3d0eb44` com `(int)rate` (saturação +Inf→INT_MIN); depois a cauda compartilhada (T7) → `false`. Diferente (`0x1dce060`): se `_intensityChangeDelay <= 0`, salta para DENTRO do bloco do estado 3 (`0x1dcdf48`, pulando o `state=-1`) — rate 0.0 + `WaitForSeconds(2.5)` → estado 4; senão `WaitForSeconds(delay * 0.5)` → estado 2.

   - Estado 2 (`0x1dcdea4`): `state=-1`; lê `rateOverTime`, divide o float por 2, seta de volta; `WaitForSeconds(delay * 0.5)` → estado 3.

   - Estado 3 (`0x1dcdf40`): `state=-1` (pulado na entrada via T3); rate 0.0; `WaitForSeconds(2.5)` → estado 4.

   - Estado 4 (`0x1dcdfb4`): `state=-1`; chama `0x3d0eb04` no `_particleSystem`; cauda compartilhada (T7) → `false`.

   - Cauda compartilhada (`0x1dcdfd0`): objeto estático (tipo GOT `0x41ad000+0x408`, campo `+0x10`); `0x1e1a060` (não resolvido — U4); resultado != 1 → `false`; senão chama `0x1dcd638` no `<>4__this` (método do dono não resolvido — U4) e `false`.

   - Sumidouro de nulo: **10** `cbz` → `BL 0x1b88980` em `0x1dce0a8` (última instrução da janela); efeito desconhecido (U1). Helpers `0x1b8885c` ×4 (U2), init `0x1b886e8` ×4 no prólogo + 1 na cauda.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 66–80; getters com hint `//Length: 8` nas linhas 56/62 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3746 bytes, SHA `5ebe0c203fd4ebf623b48317f1e62c4a4f8c046f27615e0732649529c9d6ca50`, re-verificado — mesmo arquivo do filho 020006f6): classe `d__12` nas linhas 45–80 (campos: `<>4__this` +0x20, `weatherType` +0x28, `<emissionModule>5__2` +0x30), factory `OnRainIntensityChangeWithDelay(WeatherType)` na linha 116. Campos do dono medidos nas linhas 85–94: `_weatherType` +0x20, `_shape` +0x28, `_particleSystem` +0x30, `_emissionRate` +0x38, `_area` Vector2 +0x3C, `_yHeight` +0x44, `_intensityChangeDelay` +0x48, `_inTransition` +0x4C.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **Resoluções via censo de filho irmão** — três endereços do libil2cpp.so foram identificados pelo censo de outro filho do mesmo binário e mesma base HEAD `9491571f` (o censo DESTE filho não tem metadados para eles — D1): `0x3cd11cc` WaitForSeconds..ctor (censo de 0200061c e 020006f6), `0x3cc84e4` Component.get_gameObject (censo de 020006f6), `0x31e41b0` String.Contains (censo de 0200061c). Os demais 10 alvos BL permanecem não resolvidos (U4) — nenhuma identidade foi adivinhada.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 44 instr., 1048 B, arestas, 4 calls | `census.json` + `census.bin` | `af70d98b…` / `bc7cfcd5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `b36bed50…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `5ebe0c20…` |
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

- **D1** — 

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitForSeconds yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target identities and side effects: the bodies/effects of the ten unresolved BL targets (probable identities — get_emission, GameObject.get_name, MinMaxCurve ctor/get_constant, EmissionModule get/set_rateOverTime, ParticleSystem.Emit, ParticleSystem.Stop/Clear, a static predicate invoke, an owner method — are inferences from call shapes ONLY, not certified), plus the identities of the static type/fields at GOT 0x41ad000+0x408 (float at +8, object at +0x10) and GOT 0x41ad000+0x410 (int at +0).

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Jump-table byte contents (the state->block mapping is inferred from code order and confirmed by the yield state values, but the table bytes themselves were not read); the String.Contains literal's content; the static float/int values and names.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.