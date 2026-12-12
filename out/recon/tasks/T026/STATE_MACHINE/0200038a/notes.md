# Notas — T026/STATE_MACHINE/0200038a (sub-lote 16 do lote 4, T026)

Máquina: `<CheckDeviceInfo>d__6`, typedef 904, token `0x0200038a`,
dono `PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (524 bytes, SHA `a84f0d6f73f8…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **131/131 endereços alcançáveis, 23/23 calls, arestas taken idênticas (17/17)** ao `census.json` (SHA `01e5bd8c61d6…`). Nenhuma instrução, call ou aresta extra no desassembly linear. Janela `0x1cf4368..0x1cf4574`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T13** construída sobre esse desassembly:

   - Entrada + guarda lazy-init (`0x1cf4368-0x1cf43cc`): prólogo `sp -= 0x50`; `x19 = x0`; flag byte em `[x20,#0xa2]` (`x20` = adrp `0x44fa000`); se setado, `tbnz` em `0x1cf4388` pula a guarda; senão 5 `BL 0x1b886e8` (classes de `[0x41af000+0x290]`, `[0x41ae000+0x550]`, `[0x41b2000+0x720]`, `[0x41b2000+0x728]`, `[0x41b2000+0x718]`) e flag setada.

   - Despacho (`0x1cf43d0-0x1cf43dc`): `state` em `0x1cf43d0`; `cmp #1` → estado 1 (`0x1cf44c0`, retomada); `cbnz -> 0x1cf4508` (qualquer outro estado, incl. -1, → `false`). Estado 0 cai em `0x1cf43e0`.

   - Estado 0, parte 1 (`0x1cf43e0-0x1cf444c`): `state=-1`; aloca a closure `<>c__DisplayClass6_0` (`BL 0x1b88970` em `0x1cf43f8`, `Object..ctor` em `0x1cf4404`) e guarda em `<>8__1` (+0x28) com write barrier; guard-helper antes do `GetString`; `KeychainManager.GetString` (`BL 0x1c9a5c8` em `0x1cf4444`, chave de `[0x41b2000+0x718]`) → hash armazenado em `x22`; `DeviceInfo.CreateSynced` (`BL 0x1cf3938` em `0x1cf444c`).

   - Estado 0, parte 2 (`0x1cf4450-0x1cf4498`): `CreateSynced` nulo → sumidouro; `JsonUtility.ToJson` (`BL 0x3d0e024` em `0x1cf4460`); `CalculateMD5Hash` (`BL 0x1caa940` em `0x1cf4468`); hash guardado em `<>8__1.currentHash` (+0x10) com write barrier; `String.IsNullOrEmpty` (`BL 0x31dffdc` em `0x1cf4488`) no hash armazenado; `tbz` em `0x1cf4498`: não-vazio → comparação; vazio → primeira gravação.

   - Primeira gravação (`0x1cf449c-0x1cf44bc`): guard-helper; `KeychainManager.SetString` (`BL 0x1c9a304` em `0x1cf44b8`, chave + hash atual); `b 0x1cf4508` → `return false` (conclusão: hash gravado pela primeira vez, sem envio à nuvem nesta rodada).

   - Comparação (`0x1cf44f4-0x1cf4504`): `String.op_Equality` (`BL 0x31d39e4` em `0x1cf4500`, hash atual × armazenado); `tbz` em `0x1cf4504`: diferentes → envio; iguais → `return false` (conclusão: device info inalterado).

   - Envio (`0x1cf4524-0x1cf456c`): `<>8__1.isDone = false` (`strb wzr` em `0x1cf452c`); aloca o delegate `Action<Response>` (`BL 0x1b88970` em `0x1cf453c`, helper de construtor `BL 0x28802a0` em `0x1cf4558`, alvo `<>8__1`, ponteiro de método de `[0x41b2000+0x720]`); `SendDeviceInfoToCloud` (`BL 0x1cf3c4c` em `0x1cf4568`, `x0 = <>4__this`, `x1 = DeviceInfo`, `x2 = delegate`); `b 0x1cf44c8` (entra na checagem de retomada).

   - Retomada, estado 1 (`0x1cf44c0-0x1cf4520`): `state=-1`; checa `<>8__1.isDone` (+0x18): verdadeiro → `return false` (envio concluído); falso → yield null (`Current = null` em `0x1cf44d8`, write barrier, estado 1 via `stur` em `0x1cf44ec`), `return true`. Cada retomada re-checa `isDone` uma vez por frame.

   - Conclusão / fora de faixa (`0x1cf4508`): `mov w0,wzr` → epílogo → `return false`. Alcançado pela primeira gravação, hash igual, `isDone` verdadeiro e estado fora de faixa.

   - Sumidouros: 6 `cbz` → `BL 0x1b88980` em `0x1cf4570` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` nas linhas 65 e 71 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `<CheckDeviceInfo>d__6` na linha 55, campos nas linhas 57-60 (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<>8__1` +0x28); display class `<>c__DisplayClass6_0` nas linhas 6-15 (`currentHash` +0x10 linha 8, `isDone` +0x18 linha 9, callback `<CheckDeviceInfo>b__0` linha 13); factory `CheckDeviceInfo` nas linhas 183-184 com `[IteratorStateMachine]`; `KEYCHAIN_KEY = "PazuCore_ChangeTracking"` na linha 177; `SendDeviceInfoToCloud(DeviceInfo, Action<Response>)` na linha 193. A chave usada em `GetString`/`SetString` vem do slot `[0x41b2000+0x718]` — consistente com `KEYCHAIN_KEY`, não provado (U10). O delegate do envio tem como único candidato no .cs o `<CheckDeviceInfo>b__0` — não provado (U4/U10).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 131 instr. (censo), 524 B, arestas, 23 calls (censo) | `census.json` + `census.bin` | `01e5bd8c61d6…` / `a84f0d6f73f8…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `0c76efca120c…` (capstone 5.0.7) |
| Cruzamento censo × desassembly (esta rodada) | `crosscheck.json` | `49e0589a7177…` |
| Classe/campos/factory/callback Cpp2IL | `owner.cs` | `7f2d4f6c978e…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f1964…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c1695398c0…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145d1b4…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2e099…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics nos 6 caminhos de null.
- **U2** — Helper de construtor de delegate 0x28802a0, guard helper 0x1b8885c e identidades das 5 classes do lazy-init.
- **U3** — Unity scheduler semantics do `yield return null` e StartCoroutine — sem duração de frame medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Bodies dos callees gerenciados (GetString, CreateSynced, ToJson, CalculateMD5Hash, IsNullOrEmpty, SetString, op_Equality, SendDeviceInfoToCloud) e do callback do envio (candidato `<CheckDeviceInfo>b__0`, não provado).
- **U5** — Full exception regions e complete method bodies (só MoveNext medido, dentro da janela).
- **U6** — Helper internals: 0x1b886e8, 0x1b88970, 0x1b88694, 0x1b8885c.
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale e cancellation — externos a esta máquina. Dispose NÃO pode ser afirmado como single RET aqui. Parar a coroutine com o envio em voo deixa o envio e o delegate no lugar.
- **U8** — Internal structure da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependency unknowns T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Static identities e string meanings: chave do keychain (consistente com KEYCHAIN_KEY, não provado), ponteiro de método do delegate (consistente com b__0, não provado), 5 classes do lazy-init sem nome.
- **U11** — Global async/event/coroutine coverage — este contrato cobre exatamente uma máquina.
- **U12** — Quem escreve `<>8__1.isDone = true` (condição de saída do loop de estado 1): único candidato é o callback b__0, corpo não medido; se nada o escrever, o loop de yield null é infinito (só para por stop externo).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c1695398c0…`, cópia local verificada da main HEAD `91983211`).
