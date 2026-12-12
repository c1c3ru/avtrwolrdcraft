# Notas — T026/STATE_MACHINE/0200045a (sub-lote 18 do lote 4, T026)

Máquina: `<TryLoadAssetAsync>d__4`, typedef 1112, token `0x0200045a`,
dono `PazuCore.PazuCoreAddressables.AddressablesUtils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (836 bytes, SHA `6a9d031b2801819ec416698e40a5c1e5705fba00cc7ecee75fdedfd3c672452c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **208/208 endereços alcançáveis, 31/31 calls, arestas taken idênticas (26/26)** ao `census.json` (SHA `0801f2fed49ce464a03be167d10371e11f3389eb4b55290087f8e37ccd03ba97`). Janela `0x1d29d90..0x1d2a0d4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Desassembly linear tem 209 instruções; 1 não está no conjunto alcançável do censo (um branch morto, ver divergências).

2. **Tabela de transições T0–T9** construída sobre esse desassembly. Esta máquina é gêmea da 02000459 (mesmo formato: timeout com deltaTime, sumidouro de nulo, um catch handler no conjunto alcançável, branch morto fora dele), com três diferenças medidas:

   - Despacho: `ldr state` em `0x1d29de8`, `cmp #2` → estado 2 (`0x1d29ed8`), `cmp #1` → estado 1 (`0x1d29e34`), `cbnz -> 0x1d2a088` (qualquer outro estado, incluindo -1 → `false`). Guarda lazy-init de **4** classes antes do despacho (`0x1d29db8-0x1d29ddc`, byte em `0x44fa000+0x2c0`) — a 02000459 tem 3.

   - Estado 0 (`0x1d29e00`): `timeout` (+0x20) é comparado com um float estático (`0xb2f000+0xdfc`); se menor, `timeout := 3.0f` (`0x40400000`); `state=-1`; `<handle>5__2` (+0x38, 24 bytes) e `<timer>5__3` (+0x50) zerados; cai no caminho compartilhado.

   - Caminho compartilhado (`0x1d29e3c`): lê um objeto estático (slot `0x41ae000+0xdd8`), checa flags de class-init via guard `0x1b8885c`, lê um objeto aninhado em `[[static+0xb8]]` — nulo → sumidouro `bl 0x1b88980` (`0x1d29fb8`) + handler (T8). Byte `+0x21` != 0 → caminho do timer (T4); byte `+0x21` == 0 e byte `+0x20` != 0 → caminho de início (T5); byte `+0x20` == 0 → caminho do timer (T4).

   - Caminho do timer A (`0x1d29e9c`): `<timer>5__3 += Time.get_deltaTime` (`0x3cd1b3c`, identidade pinada pelo censo: `UnityEngine.Time.get_deltaTime`, token `0x06000819`); `timer >= timeout` → conclusão (T7); senão `Current = null`, `state=1`, `return true`.

   - Caminho de início (`0x1d29ee4`): callee **não identificado** `0x2564b28` em `0x1d29f1c` (`x0 = key`, `x1 = [static 0x41b4000+0x110]`, `x8 = sp`) → handle de 24 bytes em `<handle>5__2`, `timer=0`, cai na checagem de conclusão. **Diferente da 02000459, esta call NÃO tem `metadata_targets` no censo** — a leitura mais consistente com o nome da factory (`TryLoadAssetAsync`) e o retorno de 24 bytes é `Addressables.LoadAssetAsync<GameObject>`, mas a identidade NÃO é provada (U2/U4).

   - Estado 2 (`0x1d29ed8` → `0x1d29f48`): `state=-1`; helper não identificado `0x306b404` em `0x1d29f5c` sobre o handle; resultado != 0 → conclusão (T7); senão caminho do timer B (mesmo acúmulo de deltaTime): `timer >= timeout` → conclusão; senão `Current = null`, `state=2`, `return true`.

   - Conclusão (`0x1d29fa4` / `0x1d2a054` → `0x1d2a064`): `onCompleteAction` (+0x28) nulo → `return false`; senão invoca o delegate (`blr x10`) com uma cópia do handle na pilha e retorna `false`. `Current` nunca é limpo; o handle nunca é yieldado — só entregue no callback.

   - Handler (`0x1d29fb8..0x1d2a0d0`, DENTRO do conjunto alcançável do censo — via a hipótese do censo de que todas as calls retornam): filtro `w1 == 1`, type check `0x1b88dac`, caminho de rethrow (`0x3f93aa0`/`0x3f93ab0` com string em `0x3f99000+0xd88`), senão chamada virtual, `String.Concat` + `SystemLogError`, e queda no caminho de conclusão (callback + `return false`) — NÃO volta ao loop. O slot de class-load do handler aqui é `0x41b4000+0x118` (na 02000459 é `+0x100`). Gatilho de entrada (unwinding vs. fall-through), tipo de exceção e helpers não provados (U5). Cauda compartilhada `0x1c4d150`/`0x1914dc0`.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 122/127/130/133/136; getters com hint `//Length: 8` nas linhas 112/118 — hint, não corpo medido). Esta máquina não tem `<>m__Finally1`.

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__4` nas linhas 99–138 (7 campos: `timeout` +0x20, `onCompleteAction` +0x28, `key` +0x30, `<handle>5__2` +0x38, `<timer>5__3` +0x50), factory `TryLoadAssetAsync(key, onCompleteAction, timeout)` nas linhas 194–195 com `[IteratorStateMachine]`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 208 instr. (censo), 836 B, arestas, 31 calls (censo) | `census.json` + `census.bin` | `0801f2fe…` / `6a9d031b…` |
| Desassembly MoveNext (esta rodada, 209 instr. lineares) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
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

Uma observação, não um desacordo: 1 instrução (`0x1d29fc0: b 0x1d29fc4`) está presente no desassembly linear mas fora do conjunto alcançável do censo. É código morto — nenhuma branch a tem como alvo e a instrução anterior (`0x1d29fbc: b 0x1d29fc4`) é um branch incondicional para o mesmo destino — então o censo a omite corretamente. Censo == desassembly em endereços, calls e arestas no conjunto alcançável; offsets Cpp2IL == uso no MoveNext. O handler de exceção **está** no conjunto alcançável do censo (via a hipótese de que a call do sumidouro retorna).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Tratamento de nulo — o sumidouro de null-failure EXISTE (`bl 0x1b88980`), mas o que ele faz (throw vs. abort vs. return) não é provado; `key` e `onCompleteAction` não têm checagem de nulo na janela medida.

- **U2** — Alvos de chamada sem metadados (0x2564b28, 0x306b404, guard 0x1b8885c) e identidades das classes de 0x1b886e8/0x1b886fc.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados; se o Unity retoma a máquina a cada frame até o handle completar ou o timeout disparar NÃO é provado por esta janela.

- **U4** — Corpos dos callees gerenciados (callee de load 0x2564b28 — identidade NÃO provada, leitura mais consistente `Addressables.LoadAssetAsync<GameObject>`; get_deltaTime; Concat; SystemLogError) e do helper 0x306b404 (leitura mais consistente: checagem de conclusão do handle — NÃO provada).

- **U5** — Regiões de exceção completas e corpos completos; o handler está no conjunto alcançável, mas `exception_edges_recovered=false` — gatilho de entrada por unwinding, tipo de exceção filtrado e semântica dos helpers não provados; nenhuma tabela de exceção foi recuperada.

- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88980, 0x1b886fc, 0x1b88dac e os helpers 0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1c4d150, 0x1914dc0.

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como um único RET aqui.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que o Dispose limpa, o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (bloqueador do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e significados de campos: o objeto estático (slot 0x41ae000+0xdd8), o objeto aninhado e seus bytes +0x20/+0x21, o float estático do clamp de timeout, a identidade do callee 0x2564b28 e as strings de log do handler.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
