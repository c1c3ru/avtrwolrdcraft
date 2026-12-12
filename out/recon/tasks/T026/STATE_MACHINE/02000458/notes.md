# Notas — T026/STATE_MACHINE/02000458 (sub-lote 18 do lote 4, T026)

Máquina: `<DownloadDependencies>d__1`, typedef 1110, token `0x02000458`,
dono `PazuCore.PazuCoreAddressables.AddressablesUtils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (940 bytes, SHA `cf6ff1f6dec3860c0b71707d8c37fe744af049a9b2e590cc9fe1545c8f09f5aa`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **129/129 endereços alcançáveis, 14/14 calls, arestas taken idênticas (12/12)** ao `census.json` (SHA `dba90f2cf4aadb7df3cfe6d0b336932cf2fe5b44151c1ca70595c99c406a5cb8`). Janela `0x1d29610..0x1d299bc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Desassembly linear tem 235 instruções; 106 não estão no conjunto alcançável do censo (dois catch handlers, ver divergências).

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d29668`, `cmp #2` → estado 2 (`0x1d297b0`), `cmp #1` → estado 1 (`0x1d29730`), `cbnz -> 0x1d297a8` (qualquer outro estado, incluindo -1 → `false`). Guarda lazy-init de 4 classes antes do despacho (`0x1d29638-0x1d2965c`).

   - Estado 0 (`0x1d29680`): zera `<getDownloadSize>5__3` (+0x30, 24 bytes), `state=-1`, `<isError>5__2` (+0x28) = false; `Addressables.GetDownloadSizeAsync(labels)` em `0x1d296c0` → handle em `+0x30`; teste de `<isError>5__2` em `0x1d296ec` (morto no caminho normal — o byte acabou de ser limpo; vivo só para o re-entrada do handler B); box do handle (`0x1b88864`) → `Current`, `state=1`, `return true`.

   - Estado 1 (`0x1d29730`): `state=-1`; helper não identificado `0x306a140` em `0x1d29748` sobre o handle de tamanho; resultado < 1 → `return false` (leitura mais consistente com `AsyncOperationHandle<Int64>`: tamanho 0 = nada a baixar, NÃO provada); senão `Addressables.DownloadDependenciesAsync(labels, 1, 1, 0)` em `0x1d2978c`; `<isError>5__2` setado → `return false`; senão box do handle → `Current`, `state=2`, `return true`.

   - Estado 2 (`0x1d297b0`): `state=-1`, `return false` imediato — sem re-checar o handle.

   - Catch handlers (`0x1d29814..0x1d299b8`, 106 instruções, FORA do conjunto alcançável do censo — arestas de exceção não recuperadas; medidos a partir do desassembly linear): jump table de 2 entradas; handler A (0x1d2981c) e handler B (0x1d298ec) com o mesmo formato — filtro `w1 == 1`, type check `0x1b88dac`, caminho de rethrow (`0x3f93aa0`/`0x3f93ab0`), senão `<isError>5__2 = true`, chamada virtual, `String.Concat` + `PazuCore.Utils.SystemLogError`; handler A volta ao teste de `<isError>5__2` do estado 1 (`0x1d297a0`), handler B ao do estado 0 (`0x1d296e8`); cauda compartilhada `0x1c4d150`/`0x1914dc0`. Gatilho de entrada, tipo de exceção e helpers não provados (U5).

   - NÃO há sumidouro de null-failure neste filho: nenhuma chamada a `0x1b88980` no conjunto alcançável; o único `cbz` alcançável é o teste de `<isError>5__2` em `0x1d297a4`.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 38–52; getters com hint `//Length: 8` nas linhas 28/34 — hint, não corpo medido). Esta máquina não tem `<>m__Finally1`.

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__1` nas linhas 17–54 (5 campos: `labels` +0x20, `<isError>5__2` +0x28, `<getDownloadSize>5__3` +0x30), factory `DownloadDependencies(List<String> labels)` nas linhas 184–185 com `[IteratorStateMachine]`. Esta factory é a callee invocada pelo filho irmão 02000453 (o T5 dele chama esta máquina em `0x1d28a14`).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 129 instr. (censo), 940 B, arestas, 14 calls (censo) | `census.json` + `census.bin` | `dba90f2c…` / `cf6ff1f6…` |
| Desassembly MoveNext (esta rodada, 235 instr. lineares) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `53f14307…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Uma observação, não um desacordo: 106 instruções (`0x1d29814..0x1d299b8`) estão presentes no desassembly linear mas fora do conjunto alcançável do censo. O censo está consistente com o fluxo medido — `exception_edges_recovered=false` e nenhuma aresta de exceção no fluxo alcançável aponta para a região; o conteúdo é código de tratamento de exceção (dois catch handlers + cauda). Censo == desassembly em endereços, calls e arestas no conjunto alcançável; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Tratamento de nulo — NÃO há sumidouro de null-failure no fluxo alcançável (nenhuma chamada a 0x1b88980, nenhum `cbz`-para-sumidouro); o comportamento com `labels` nulo ou static nulo é desconhecido.

- **U2** — Alvos de chamada sem metadados (0x306a140, 0x1b88864 ×2), o guard helper 0x1b8885c e as identidades das 4 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity (`yield return <AsyncOperationHandle>`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados. Em particular, se o Unity espera o handle completar antes de retomar os estados 1/2 NÃO é provado por esta janela (a máquina nunca testa IsDone).

- **U4** — Corpos dos callees gerenciados (GetDownloadSizeAsync, DownloadDependenciesAsync) e do helper 0x306a140; em particular se a comparação < 1 é o tamanho do download, um status ou outra coisa.

- **U5** — Regiões de exceção completas e corpos completos; os dois catch handlers foram parcialmente recuperados do desassembly linear, mas gatilho, tipo de exceção filtrado e semântica dos helpers não provados; nenhuma tabela de exceção foi recuperada.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier), 0x1b88864 (box helper) e, na região inalcançável, 0x1b886fc e 0x1b88dac.

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como um único RET aqui.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que o Dispose limpa, o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (bloqueador do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e significados de campos: quais statics os slots guardam, o que é o resultado de 0x306a140, e o que dizem as strings de log dos catch handlers.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
