# Notas — T026/STATE_MACHINE/02000453 (sub-lote 18 do lote 4, T026)

Máquina: `<DownloadDependenciesIfNeeded>d__38`, typedef 1105, token `0x02000453`,
dono `PazuCore.PazuCoreAddressables.AddressablesManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1364 bytes, SHA `072917d284776ab4f530dc361118eec7d8f04fd8e233846ac1c254e1117985f0`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **318/318 endereços alcançáveis, 58/58 calls, arestas taken idênticas (35/35)** ao `census.json` (SHA `4397642b7a772c692411e1509f0b978cf6dd492c309aea4f432aff44c7130746`). Janela `0x1d284c0..0x1d28a14`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Desassembly linear tem 341 instruções; 23 não estão no conjunto alcançável do censo (a jump table, ver divergências).

2. **Tabela de transições T0–T11** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d285ac`, `cmp #2` → estado 2 (`0x1d2861c`), `cmp #1` → estado 1 (`0x1d285e4`), `cbnz -> 0x1d285dc` (qualquer outro estado, incluindo -1 e -3 → `false`). Guarda lazy-init de 15 classes antes do despacho (`0x1d284f0-0x1d28598`).

   - Estado 0 (`0x1d285c8`): `state=-1`; `this` nulo → sumidouro; byte em `[this+0x22]` diferente de zero → `return false` imediato (já em execução); se zero, é setado para 1 (`0x1d2863c`). Depois constrói o `Enumerator<AddressablesFeatureBase>` em `<>7__wrap1` (+0x28, 24 bytes) a partir de uma coleção estática (slot `0x41ae000+0xdd8`) com helpers não identificados (`0x2b31534`, `0x2512808`, `0x2520358`, `0x2cf12b4`); `state=-3` em `0x1d2875c`.

   - Cabeça do loop (`0x1d28760`): `Enumerator.MoveNext` via helper não identificado `0x29c0b20`; `false` → conclusão (T8); `true` → `Current` vai para `<feature>5__3` (+0x40). Feature nula → sumidouro; byte em `[feature+0x74]` diferente de zero → yield estado 1 (T7). Senão `String.IsNullOrWhiteSpace(feature +0x28)`: verdadeiro → caminho de log (T4); falso → caminho de download (T5).

   - Caminho de log (`0x1d287d0`): chamada virtual indireta (`blr` em `0x1d287e8`, alvo desconhecido); `Enum.ToString` + `String.Concat` (3 args) + `PazuCore.Utils.SystemLogError`; volta à cabeça do loop. Sem yield.

   - Caminho de download (`0x1d28848`): aloca `List<string>`, adiciona a string `+0x28` (fast path ou grow `0x2cf071c`); `AddressablesUtils.DownloadDependencies(list)` em `0x1d288e0` (máquina do filho irmão 02000458); resultado vai para `Current` (+0x18), `state=2`, `return true`.

   - Estado 2 (`0x1d2861c`): `<feature>5__3 = null`; `state=-3`; volta à cabeça do loop. A conclusão da coroutine aninhada NÃO é verificada aqui — a retomada apenas continua o foreach.

   - Estado 1 (`0x1d285e4`): `state=-3`; feature nula → sumidouro; `[feature+0x74] == 0` → cabeça do loop; senão `Current = null`, `state=1`, `return true` (um frame por chamada enquanto o byte segurar).

   - Conclusão (`0x1d28828`): `<>m__Finally1` (`0x1d28a80`, corpo não medido); limpa `<>7__wrap1`; `this` nulo → sumidouro; limpa o flag `[this+0x22]`; `return false`. Estado fica -3; `Current` nunca é limpo.

   - Sumidouros: 9 `cbz` → `BL 0x1b88980` (`0x1d28920`-`0x1d28940`); efeitos desconhecidos (U1). NÃO há sumidouro de bounds nesta máquina: o `b.hs` em `0x1d288ac` vai para o grow da lista (`0x2cf071c`).

   - Região de despacho de exceção/finally (`0x1d28944..0x1d28a10`): jump table de 23 entradas (`b 0x1d289a4`, `0x1d28948..0x1d289a0`) NÃO alcançável pelo censo — não há `br` na janela; handler em `0x1d289a4` com teste de finally (`state+3` em {0,4,5} → estado em {-3,1,2} → `<>m__Finally1`); helpers `0x3f939e0`, `0x3f939f0`, `0x191506c`, `0x1c4d150`, `0x1914dc0`, `0x1b88978` não identificados; gatilho não provado (U5).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`<>m__Finally1`: **não medidos** nesta rodada (só stubs no .cs, linhas 61–77; getters com hint `//Length: 8` nas linhas 51/57 — hint, não corpo medido). A identidade de `<>m__Finally1` (token `0x06001ab9`, vaddr `0x1d28a80`) vem dos `metadata_targets` do censo; o corpo continua não medido.

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__38` nas linhas 40–79 (5 campos: `<>4__this` +0x20, `<>7__wrap1` +0x28, `<feature>5__3` +0x40), factory `DownloadDependenciesIfNeeded` nas linhas 218–219 com `[IteratorStateMachine]`; display class `<>c` (linhas 6–18) com `<>9__38_0` (o `b__38_0` da linha 16, usado por outro caminho, não por este MoveNext).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA `40c16953…` confere com a base do lote (main HEAD `91983211`).

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 318 instr. (censo), 1364 B, arestas, 58 calls (censo) | `census.json` + `census.bin` | `4397642b…` / `072917d2…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `106afdc4…` |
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

Uma observação, não um desacordo: a jump table de 23 entradas (`b 0x1d289a4`, `0x1d28948..0x1d289a0`) está presente no desassembly linear mas fora do conjunto alcançável do censo. O censo está consistente com o fluxo medido — não há nenhuma instrução `br` na janela que possa alcançar essas entradas; só o predecessor `0x1d28944` (`b 0x1d289a4`) é alcançável. Censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de nulo desta máquina.

- **U2** — Alvos de chamada sem metadados (0x2b31534, 0x2512808, 0x2520358, 0x2cf12b4, 0x29c0b20, 0x2cefee8, 0x2cf071c), o guard helper 0x1b8885c e as identidades das 15 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity (`yield return null`, `yield return DownloadDependencies(...)`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (IsNullOrWhiteSpace, Enum.ToString, String.Concat, SystemLogError, DownloadDependencies, <>m__Finally1) e do alvo virtual do `blr`; em particular se a coroutine aninhada precisa terminar antes da retomada.

- **U5** — Regiões de exceção completas e corpos completos; gatilho e semântica da região de despacho de exceção/finally (`0x1d28944..0x1d28a10`) e de seus 5 helpers; a jump table inalcançável.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b88978 (região de exceção).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como um único RET aqui. O flag `[this+0x22]` só é limpo no caminho normal de conclusão.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que o Dispose limpa, o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (bloqueador do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e significados de campos: qual coleção é enumerada, o que significam o flag `[this+0x22]`, o byte `[feature+0x74]` e a string `[feature+0x28]`, e o que dizem os statics do Concat.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
