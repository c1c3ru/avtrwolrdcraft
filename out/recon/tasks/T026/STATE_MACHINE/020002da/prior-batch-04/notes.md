# Notas — T026/STATE_MACHINE/020002da (sub-lote 16 do lote 4, T026)

Máquina: `<WaitForInit>d__16`, typedef 728, token `0x020002da`,
dono `PazuCore.EndSession.EndSessionCardsController`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1672 bytes, SHA `ee447a9ada853f7113b7e2d5dd99c173b356efba83c0711cc19d58102be53c63`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (418 instruções lineares). Cruzamento com o censo: **78/78 endereços alcançáveis, 17/17 calls, arestas taken idênticas (3/3, strict; o único RET em `0x1cd5d18` é contado separadamente, nunca como taken)** ao `census.json` (SHA `546f1145abebba110223a58ba9a636a27129b790c73bf9ec5d88628b57042434`). Janela `0x1cd56a8..0x1cd5d30`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T11** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 17 classes (`0x1cd56c8-0x1cd5790`, flag `[x20,#0xf03]`, base `0x44f9000`); `ldr state` em `0x1cd579c`, `cmp #5` → `b.hi 0x1cd57a4` para fora-de-faixa (`0x1cd5ae4`, `return false`); jump table de 6 bytes em `0xb321dd` (`0xb32000 + 0x1dd`), `br x10` em `0x1cd57c0` — **mapeamento estado→corpo NÃO resolvido (U12)**.

   - Corpo A (`0x1cd57c4`): `state=-1`; `BL 0x2b2b114` + `BL 0x3cd1334` constroem o objeto de yield; `Current` = objeto, próximo estado 1.

   - Corpo B (`0x1cd5834`): `state=-1`; `WaitForSeconds(0.5)` via `BL 0x3cd11cc`; `Current` = objeto, próximo estado 2 (store compartilhado em `0x1cd5a30`).

   - Corpo C (`0x1cd5874`): `state=-1`; checagem de byte estático: se setado, desvia para o join do corpo D (`0x1cd5994`); senão `BL 0x2b2b114` + `BL 0x3cd1334`; `Current` = objeto, próximo estado 3.

   - Corpo D (`0x1cd598c`): `state=-1`; `get_gameObject` + array de 6 slots preenchido com checks de tamanho (`b.ls` → sumidouro de bounds) e de cast (`BL 0x1b88860` → sumidouro de cast), cada slot com write barrier; `BL 0x1e8e244` + `BL 0x1e91c38`; yield `null`, próximo estado 4.

   - Corpo E (`0x1cd59f0`): `state=-1`; `WaitForSeconds` com float da `.rodata` em `0xb2febc` (valor desconhecido, U10); `Current` = objeto, próximo estado 5 (store compartilhado em `0x1cd5a30`).

   - Corpo F (`0x1cd5a38`): `state=-1`; cadeia de checagens; `BL 0x1cd2bac` retorna o enumerador; `StartCoroutine` (`BL 0x3ccbf8c`, identidade do `inputs/t026_scheduler.json`); `return false` — corpo de conclusão, nunca faz yield.

   - Sumidouros: 9 `cbz` → `BL 0x1b88980` em `0x1cd5d20` (nulo); 6 sites → `BL 0x1b88988` em `0x1cd5d1c` (bounds); 6 `cbz` após `BL 0x1b88860` → `BL 0x1b889a4` em `0x1cd5d24` (cast); stub final `mov x1,xzr` + `BL 0x1b8884c` em `0x1cd5d28-0x1cd5d2c`; efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado; mesmo arquivo do filho `020002d9`): classe `d__16` na linha 82 (3 campos: `<>4__this` +0x20; linhas 84-86), factory `WaitForInit` nas linhas 193-194 com `[IteratorStateMachine]`.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado. SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, 4.436.886 bytes.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos. Diferente dos demais filhos, **este** filho contém um call site medido de StartCoroutine (`BL 0x3ccbf8c` em `0x1cd5ae0`, corpo F) — a identidade vem do scheduler input; o corpo do callee não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 78 instr. (censo), 1672 B, arestas, 17 calls (censo) | `census.json` + `census.bin` | `546f1145…` / `ee447a9a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `307b8d1b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `claim.json` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Identidades get_transform/get_localPosition/get_gameObject/WaitForSeconds..ctor | contratos-irmãos revisados (02000199) + `inputs/t026_scheduler.json` | ver result.json |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **census_incomplete_jump_table** — o conjunto alcançável do censo (78 instruções) é INCOMPLETO para este filho: o desassembly linear do mesmo `.bin` verificado encontra 418 instruções. As 340 além do conjunto do censo são os 6 corpos de case do switch, não dados: começam com stores de `state=-1` (`0x1cd57c4`, `0x1cd5834`, `0x1cd5874`, `0x1cd598c`, `0x1cd59f0`, `0x1cd5a38`), contêm 55 chamadas BL adicionais e 46 arestas taken adicionais, e terminam no caminho de retorno compartilhado. O censo não conseguiu seguir o `BR` indireto em `0x1cd57c0` (seu registro de aresta tem target nulo).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers `0x1b88980` (sumidouro de falha de nulo), `0x1b88988` (bounds), `0x1b889a4` (cast) e `0x1b8884c` (stub final) — semântica exata nos caminhos de falha desta máquina.

- **U2** — Alvos de chamada sem metadados (`0x2b2b114`, `0x3cd1334`, `0x1fbe9c8`, `0x3ccab90`, `0x24f0700`, `0x1e8e244`, `0x1e91c38`, `0x1cd2bac`), o helper de guarda `0x1b8885c` e as identidades das 18 classes inicializadas por `0x1b886e8`.

- **U3** — Semântica do scheduler Unity dos valores de `yield return` e do StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees (o que os objetos `0x3cd1334` aguardam, o que `0x1cd2bac` retorna, o que `0x1e8e244`/`0x1e91c38` fazem com o array de 6 slots e o gameObject).

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b886e8`, `0x1b8885c`, `0x1b88694`, `0x1b88970`, `0x1b887cc`, `0x1b88860`, `0x1b88864`.

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como noop aqui.

- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que `get_Current` retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e constantes: quais classes os 18 slots lazy-init nomeiam; o que as cadeias estáticas denotam; a duração do WaitForSeconds do corpo E (float da `.rodata` em `0xb2febc`); o que o `1.2f` boxeado, o wait de `0.5s` e o conteúdo do array de 6 slots denotam em termos de jogo.

- **U11** — Cobertura global async/evento/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

- **U12** — Mapeamento estado→corpo NÃO resolvido: qual dos estados 0–5 mapeia para cada um dos 6 corpos (entradas `0x1cd57c4`, `0x1cd5834`, `0x1cd5874`, `0x1cd598c`, `0x1cd59f0`, `0x1cd5a38`). Nenhum número de estado é atribuído a nenhum corpo neste contrato.

## Adjudicação da revisão independente — accept-partial (U12)

Revisão independente de 2026-12-12 (`batch-04/review/review_sub-batch-16.json`,
base main HEAD `91983211`, rev 2124): **medições confirmadas** — 78 census-reachable instructions, 17 calls, 3 taken + 1 RET (re-medidos com capstone 5.0.7; 0
divergências no fluxo alcançável); linear disassembly 418 instructions, 72 calls, 49 taken edges. Veredito:
**REJECT quanto a done** — a atribuição estado→corpo da jump table
(U12) é bloqueadora de done: o dispatch (`cmp #5, b.hi, ldrb, br x10` em `0x1cd57c0`) passa por uma tabela de 6 bytes em `0xb321dd`
(`.rodata` do `libil2cpp.so`, ausente localmente) e os 6 corpos são descritos
sem atribuição de estado; nenhuma transição afirma `from`/`to`. A tabela de
transições por estado, portanto, não está pinada e o ciclo de vida não está
certificado. **Parcial documentado NÃO vira done.** A atribuição é impossível
sem `libil2cpp.so` (ausente do repo; só no PC/Drive do usuário) — ler os 6
bytes da tabela em `0xb321dd` ou um trace de runtime do dispatch. Até lá o
filho permanece **pending**. Nenhuma medição, transição ou unknown precisa de
retrabalho.

## Ressalvas para a revisão

- **CONTRATO PARCIAL.** Este contrato passou por revisão independente (2026-12-12, review_sub-batch-16) e foi adjudicado como parcial documentado (accept-partial): **não marque este filho `done`** — a atribuição estado→corpo da jump table (U12) é bloqueadora de done; só um revisor com `libil2cpp.so` pode resolver U12.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte. O corpo F inicia outra coroutine via StartCoroutine medido aqui — a coroutine iniciada roda fora desta janela (U3/U4).
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9); o mapeamento estado→corpo depende dos 6 bytes da jump table em `libil2cpp.so` (U12), ausente localmente.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
