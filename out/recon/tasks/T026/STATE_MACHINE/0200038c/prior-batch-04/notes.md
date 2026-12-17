# Notas — T026/STATE_MACHINE/0200038c (sub-lote 16 do lote 4, T026) — CONTRATO PARCIAL

Máquina: `<UpdateCloudIfNeeded>d__5`, typedef 906, token `0x0200038c`,
dono `PazuCore.PazuCloud.ChangeTracking.PazuCloudChangeTrackingManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## Status: parcial — jump table não resolvida (U13)

O censo alcançável cobre só a guarda de entrada, o despacho e o caminho fora de faixa/epílogo: **26/26 endereços, 1/1 call, 3/3 arestas taken**. O desassembly linear independente encontra **88 instruções** na janela; as **62 além do conjunto do censo são os 4 corpos de case + continuação compartilhada**, descritos sem atribuição de estado em `unassigned_case_bodies`. **Nenhum número de estado foi atribuído a nenhum corpo.** O filho permanece `pending`: a tabela (4 bytes em `0xb558b9`, em `libil2cpp.so`, ausente localmente) não foi forçada nem inventada.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (352 bytes, SHA `ed5455f4bef2…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo no conjunto alcançável: **26/26 endereços, 1/1 call, 3/3 arestas taken** ao `census.json` (SHA `023cc81d42dc…`); +62 instruções, +10 calls, +12 arestas taken só no linear (os corpos). Janela `0x1cf47e0..0x1cf4940`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Despacho certificado (T1–T3)**:

   - Entrada + guarda lazy-init (`0x1cf47e0-0x1cf4808`): `x19 = x0`; flag byte em `[x20,#0xa4]` (`x20` = adrp `0x44fa000`); se setado, `tbnz` em `0x1cf47f4` pula a guarda; senão 1 `BL 0x1b886e8` (classe de `[0x41ae000+0xf98]`) e flag setada.

   - Despacho (`0x1cf480c-0x1cf4830`): `state` em `0x1cf480c`; `cmp #3`; `b.hi -> 0x1cf4848` (estado > 3 sem sinal, incl. -1, → `false`); `<>4__this` em `0x1cf4818`; indireção por jump table — `x9 = 0xb558b9` (base, 4 entradas de 1 byte, em `libil2cpp.so`, AUSENTE); `x10 = 0x1cf4834 + (table[state] << 2)`; `br x10` em `0x1cf4830`.

3. **Corpos de case (desassembly linear, SEM atribuição de estado)**:

   - Corpo A, entrada `0x1cf4834` (byte 0): `state=-1`; null check em `<>4__this`; lê `_isInProgress` (`[x20,#0x20]`, linha 179 do .cs); se != 0 → `return false` (já em progresso, `0x1cf4848`); se == 0 → seta `_isInProgress = true` (`0x1cf48c0-0x1cf48c4`) e cai na continuação compartilhada.

   - Corpo B, entrada `0x1cf4850` (byte 7): `state=-1`; `b 0x1cf48c8` — entra direto na continuação compartilhada, SEM setar `_isInProgress`.

   - Continuação compartilhada (`0x1cf48c8-0x1cf4914`, alcançada por A e B): guard-helper check; `CanUseCloud` (`BL 0x1cdcc60` em `0x1cf48e4`, `x0 = xzr`, pinado por dois censos irmãos — U14); `tbz` em `0x1cf48e8`: falso → yield null estado 1 (`0x1cf4918`); verdadeiro → `BL 0x1cf3b24` em `0x1cf48f4` (`x0 = <>4__this`, sem identificação) → `Current`, yield estado 2.

   - Corpo C, entrada `0x1cf485c` (byte 10): `state=-1`; null check; `BL 0x1cf3bb8` em `0x1cf486c` (`x0 = <>4__this`, sem identificação) → `Current`, yield estado 3.

   - Corpo D, entrada `0x1cf4888` (byte 21): `state=-1`; guard-helper check; `BL 0x1ceef84` em `0x1cf48ac` (`x0 = xzr`, sem identificação); null check; `_isInProgress = false` (`strb wzr` em `0x1cf48b8`); `return false` (conclusão).

   - Caudas de yield: `Current` = resultado de `BL 0x1cf3b24` (estado 2), resultado de `BL 0x1cf3bb8` (estado 3), null (estado 1); cada uma com write barrier. Estados de saída medidos; o estado de ENTRADA de cada corpo é desconhecido (U13).

   - Sumidouros: 4 `cbz` → `BL 0x1b88980` em `0x1cf493c` (última instrução da janela); efeito desconhecido (U1). O `cbz` em `0x1cf4844` NÃO é sumidouro: ele testa `_isInProgress` e desvia para `0x1cf48c0`.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` nas linhas 142 e 148 — hint, não corpo medido). A máquina NÃO tem campo `<>8__1` (só 3 campos: estado, current, `<>4__this`).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `<UpdateCloudIfNeeded>d__5` na linha 133, campos nas linhas 135-137 (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20); `_isInProgress` (+0x20 no dono) na linha 179; factory `UpdateCloudIfNeeded` nas linhas 197-198 com `[IteratorStateMachine]`. As máquinas irmãs `<CheckDeviceInfo>d__6` (linhas 55-91) e `<CheckDownload>d__7` (linhas 94-130) estão no mesmo arquivo.

5. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 26 instr. alcançáveis (censo), 352 B, 1 call (censo); 88 instr. lineares | `census.json` + `census.bin` | `023cc81d42dc…` / `ed5455f4bef2…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f54f9c662e07…` (capstone 5.0.7) |
| Cruzamento censo × desassembly (esta rodada) | `crosscheck.json` | `5b51b940236a…` |
| Classe/campos/factory/_isInProgress Cpp2IL | `owner.cs` | `7f2d4f6c978e…` |
| CanUseCloud 0x1cdcc60 (pinagem de irmãos) | `batch-04/sub-batch-14/0200020d/census.json` + `batch-04/sub-batch-16/02000391/census.json` | ver `result.json` (U14) |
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

Nenhuma no conjunto alcançável: censo == desassembly em endereços, calls e arestas (26/26, 1/1, 3/3); offsets Cpp2IL == uso no MoveNext. O conjunto do censo é INCOMPLETO por construção (jump table): +62 instruções lineares são os corpos, não uma divergência.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics nos 4 caminhos de null dos corpos.
- **U2** — Callees sem identificação (0x1cf3bb8, 0x1ceef84, 0x1cf3b24), guard helper 0x1b8885c e identidade da classe do lazy-init.
- **U3** — Unity scheduler semantics do `yield return null`, dos resultados yieldados (possíveis enumeradores aninhados) e StartCoroutine.
- **U4** — Bodies dos callees dos corpos (0x1cf3bb8, 0x1ceef84, 0x1cf3b24, CanUseCloud); em particular o que os dois BLs retornam (yieldados como Current, estados 2 e 3).
- **U5** — Full exception regions e complete method bodies (só MoveNext medido, dentro da janela).
- **U6** — Helper internals: 0x1b886e8, 0x1b88694, 0x1b8885c. Nenhum allocation helper é chamado nesta janela (a máquina não tem `<>8__1`).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale e cancellation — externos a esta máquina. Dispose NÃO pode ser afirmado como single RET aqui. Um stop externo entre o set e o clear de `_isInProgress` deixa a flag setada.
- **U8** — Internal structure da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependency unknowns T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Static identities: classe do lazy-init sem nome.
- **U11** — Global async/event/coroutine coverage — este contrato cobre exatamente uma máquina.
- **U12** — Helper 0x1b8885c (semântica do pré-call guard).
- **U13** — STATE-TO-BODY MAPPING UNRESOLVED (gap-chave): qual corpo roda para cada estado 0..3 NÃO é certificado. Consequências: ciclo de vida por estado, ordenação set/clear de `_isInProgress` e sequência de yields não podem ser ordenados por estado. Resolução: ler os 4 bytes em `0xb558b9` no `libil2cpp.so` e computar `alvo = 0x1cf4834 + (tabela[estado] << 2)`.
- **U14** — Identidades dos callees dos corpos NÃO estão no censo deste filho. CanUseCloud é cross-reference de irmãos (não re-provado aqui); 0x1cf3bb8, 0x1ceef84 e 0x1cf3b24 são endereços crus, sem identidade.
- **U15** — Alcance exato da continuação compartilhada `0x1cf48c8` e das caudas de yield por estado (depende de U13).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela, e o filho permanece `pending` até a resolução de U13.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9) e da jump table (U13).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c1695398c0…`, cópia local verificada da main HEAD `91983211`).
