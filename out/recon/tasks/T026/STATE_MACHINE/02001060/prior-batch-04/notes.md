# Notas — T026/STATE_MACHINE/02001060 (sub-lote 19 do lote 4, T026)

Máquina: `<SignUserWithCustomTokenWithAutoRefresh>d__31`, typedef 4190, token `0x02001060`,
dono `PWC.Multiplayer.MPRelayConnectionBase`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2096 bytes, SHA `{BIN_SHA[:12]}…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **487/487 endereços alcançáveis, 91/91 calls, arestas taken idênticas (68/68, strict; RET 0x20ddc28 separado)** ao `census.json` (SHA `{CENSUS_JSON_SHA[:12]}…`). Janela `0x20dd87c..0x20de0ac`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **O censo é um SUBCONJUNTO do desassembly linear**: 524 instruções lineares, 92 calls, 99 taken strict; 37 instruções fora do conjunto alcançável (tabela + bloco de entrada do handler). Sem `br`.

2. **Jump table ilegível — filho PARCIAL (pending_candidate, U12)**: a tabela de 28 entradas em `0x20dddd0..0x20dde3c` decodifica como `b 0x20dde40` idênticos (mais uma entrada mov/b em `0x20dde34/0x20dde38`), sem nenhum sítio de despacho dentro da janela (sem `br`, nenhum branch alveja qualquer palavra da tabela) e sem atribuição de caso; as entradas e o bloco de 9 instruções em `0x20ddfcc..0x20ddfec` só são alcançáveis por fora da janela (maquinário de despacho de exceções). A única aresta do censo para a região é o fallthrough `0x20dddc8 -> 0x20dddcc` (cadeia de sumidouros). Os corpos do handler (`0x20dde40..0x20de0a8`) ESTÃO no conjunto alcançável e são descritos (T13), mas o mapeamento região protegida → entrada → cláusula catch (w21 = 0x10/0x11/0x12) **não pode ser resolvido sem `libil2cpp.so`** (só no PC/Drive do usuário). Por isso este filho fica como **pending documentado**: o contrato cobre o grafo de estados normais + caudas + sumidouro, e descreve as entradas da tabela em `unassigned_case_bodies` **sem atribuir estados/regiões** — nada foi forçado. A tabela NÃO é o despacho de estados (estados -1/0/1/2 são despachados pela cadeia de `cmp` em `0x20dd934-0x20dd958`, toda no conjunto alcançável); ela é o despacho de exceções — precedente 02000272 (sub-lote 15).

3. **Tabela de transições T0–T14** construída sobre esse desassembly:

   - Despacho (direção re-medida, lição 3): `ldr state` em `0x20dd934`, `cbz w8 -> 0x20dda44` (estado 0 → RESUME, restaura awaiter, state=-1); fallthrough (state -1) é o caminho INICIAL (`0x20dda8c`). `cmp #1 -> 0x20dd974` (estado 1), `cmp #2 -> 0x20dd95c` (estado 2). Guarda lazy-init de 10 classes antes do despacho (`0x20dd8a8-0x20dd914`, byte `[x20,#0xb47]`).

   - Estados 0 e 1 compartilham o campo `<>u__1` (+0x28, ambos awaits `Task` não genéricos); estado 2 usa `<>u__2` (+0x30, `Task<CustomIDSignInData>`).

   - Caminho inicial (T5): `get_Instance` + chamada de interface (bool) → falso vai para T6 (`IsAndroidBuild`; não-Android → T7; Android → `GetGooglePlayIntegrityToken`, await A1, estado 1); verdadeiro → chamada de interface (Task) → await A0, estado 0, ou continuação inline em `0x20dda58` (T2).

   - T7: `SigninToPazuCloud` + await A2 (estado 2, `AwaitUnsafeOnCompleted` 0x24d01d0). T8: `GetResult` genérico (helper 0x2fc1164) → `isSuccess` falso → término (T11); verdadeiro → chamada de interface com accessToken+sessionToken → T9 (`get_Instance` + interface + `String.Concat` + `Debug.Log`) → T11 (`SetResult`, state=-2, RET `0x20ddc28`).

   - Handler (T13): três checagens `IsInstanceOf` selecionam cláusulas w21 = 0x10/0x11/0x12; cada corpo faz `LogException` e completa com `SetResult` (exceção engolida); sem cláusula → segunda cadeia → `SetException` (0x20de070). Entrada não mapeada (U12).

   - Sumidouro (T12): 10 `BL 0x1b88980` em cadeia (`0x20ddda4-0x20dddc8`); efeitos desconhecidos (U1).

   - `SetStateMachine`/`.ctor`: **não medidos** (só stubs no .cs, linhas 131–143; `SetStateMachine` linha 142 (precedida por um atributo `[DebuggerHidden]`); sem stub de `.ctor`). `get_Current`/`Reset`/`Dispose` NÃO existem nesta máquina async.

4. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__31` nas linhas 131–143 (5 campos: `<>1__state` +0x0, `<>t__builder` +0x8, `<>4__this` +0x20, `<>u__1` +0x28, `<>u__2` +0x30), factory `SignUserWithCustomTokenWithAutoRefresh` nas linhas 256–257 com `[AsyncStateMachine]`; `CustomIDSignInData` (isSuccess +0x10, accessToken +0x18, sessionToken +0x20) nas linhas 146–152.

5. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades Start/StopCoroutine como conhecidos-porém-externos; **não aplicável** a esta máquina `Task` (sem `StartCoroutine`); o wrapper de início **deste** filho não foi medido.

7. **file_offset** — MoveNext `0x20d987c` = vaddr `0x20dd87c` menos 0x4000, delta pinado pelos metadata_targets DO PRÓPRIO filho: `get_Instance` vaddr `0x3b699ec` → file_offset `0x3b659ec` e `SigninToPazuCloud` vaddr `0x20daf80` → file_offset `0x20d6f80` (censo). Não copiado de irmão; não provado por ELF header (libil2cpp.so ausente).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 487 instr. (censo) / 524 linear, 2096 B, arestas, 91 calls (censo) / 92 (linear) | `census.json` + `census.bin` | `{CENSUS_JSON_SHA[:12]}…` / `{BIN_SHA[:12]}…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `{ASM_SHA[:12]}…` (capstone 5.0.7) |
| Struct/campos/factory Cpp2IL | `owner.cs` | `{OWNER_SHA[:12]}…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `{SPEC_SHA[:12]}…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Censo (487) ⊂ desassembly linear (524): 37 instruções fora do conjunto alcançável — tabela de jump (28) + bloco de entrada do handler (9). calls[] e contagens taken reescritos contra o desassembly linear (92 calls, 99 taken strict), não herdados do censo (91/68). Ver `unassigned_case_bodies` e U12.
- Nenhuma outra divergência: offsets Cpp2IL == uso no MoveNext; metadados das 21 calls com metadata_targets == desassembly.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink, 10 sites) — semântica exata; se retornar, o fallthrough entra na região da jump table.
- **U2** — Helpers não identificados (genéricos GetAwaiter/GetResult/IsCompleted/AwaitUnsafeOnCompleted, falha de lookup de interface 0x1b7ba44, IsInstanceOf 0x1b88dac, helpers do handler 0x3f939e0/0x3f939f0/0x3f93aa0/0x3f93ab0/0x1c4d150/0x1914dc0), os 4 métodos de interface dos BLRs e as 10 classes do lazy-init.
- **U3** — Semântica do scheduler Task/.NET (timing, SynchronizationContext, observação do Task, destruição do host).
- **U4** — Corpos dos callees gerenciados e os métodos exatos por trás dos 4 BLRs; o registrador receptor (x0) nas chamadas `SigninToPazuCloud` (0x20dd998) e `GetGooglePlayIntegrityToken` (0x20ddcac) não é recarregado na janela após o call anterior — não provado só pelo .bin.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b8885c (class-init check), 0x1b886fc (class lookup).
- **U7** — Efeito do SetStateMachine, cancelamento/observação do Task, destruição do host e destino dos awaits pendentes. Dispose não existe aqui.
- **U8** — Estrutura interna da factory, .ctor e SetStateMachine além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: class pointers em x23/x24/x25, method pointers de AwaitUnsafeOnCompleted/GetResult/IsCompleted/GetAwaiter e as classes das cláusulas catch.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
- **U12** — Mapeamento da jump table / despacho de exceções (BLOQUEADOR, pending_candidate): qual região protegida entra por qual entrada da tabela/bloco, o que w1 significa na entrada do handler e se as tail calls finais retornam.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- Este filho é um **CONTRATO PARCIAL (pending_candidate, U12)**: não vira done só com este contrato; a revisão decide done vs pending.
- A função de início sozinha **não** certifica a Task async: agendamento, retomada, observação do Task e destruição do host vivem fora deste recorte.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
