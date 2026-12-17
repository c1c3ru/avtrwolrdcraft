# Notas — T026/STATE_MACHINE/020002d9 (sub-lote 16 do lote 4, T026)

Máquina: `<AutoScroll>d__17`, typedef 727, token `0x020002d9`,
dono `PazuCore.EndSession.EndSessionCardsController`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (796 bytes, SHA `74b91d5da6612ac82fc29c125845de96823cbac3331b036226149cfa19c6ad5b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (199 instruções lineares). Cruzamento com o censo: **47/47 endereços alcançáveis, 6/6 calls, arestas taken idênticas (2/2, strict; o único RET em `0x1cd5654` é contado separadamente, nunca como taken)** ao `census.json` (SHA `a22631ce6c3c37b3fb5d05e36355e7cf7986e4aa3fa746d0673fc0ab5d63c47f`). Janela `0x1cd5340..0x1cd565c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 6 classes (`0x1cd5364-0x1cd53a8`, flag `[x20,#0xf02]`, base `0x44f9000`); `ldr state` em `0x1cd53b8`, `cmp #3` → `b.hi 0x1cd53c0` para fora-de-faixa (`0x1cd563c`, `return false`); jump table de 4 bytes em `0xb321d9` (`0xb32000 + 0x1d9`), `br x10` em `0x1cd53dc` — **mapeamento estado→corpo NÃO resolvido (U12)**.

   - Corpo A (`0x1cd53e0`, cabeça do loop): `state=-1`; `timer >= interval` (`fcmp` + `b.pl` em `0x1cd53f0`) → corpo B; senão cadeia de checagem (5 chamadas não identificadas: `0x3d0c368`, `0x3f313b0` ×2, `0x3ccab90` ×2, `0x25751c8`) com 4 `tbz` → corpo C e 2 `cbz` → sumidouro nulo; yield `null`, `timer=0`, próximo estado 1 (`0x1cd54c0-0x1cd54dc`).

   - Corpo B (`0x1cd54e0`, ramo de scroll): `timer=0`; `BL 0x1fbe9c8` + `BL 0x265f780` (retorna int; `-1` → yield); senão wrap do índice (`sdiv`/`msub`/`csel`) + `BL 0x1fbee3c`; yield `null`, próximo estado 3 (`0x1cd5554-0x1cd559c`).

   - Corpo C (`0x1cd556c`, acúmulo do timer): `timer +=` float retornado por `BL 0x3cd1b3c`; yield `null`, próximo estado 2 (`0x1cd5580-0x1cd559c`).

   - Corpo D (`0x1cd55a0`, cálculo do intervalo): `state=-1`; guarda lazy-init da classe `[0x41ae000+0xea0]`; cadeia estática `[x8]->[x8,#0xb8]->[x8]`; `interval = (float)[x8,#0x28] / 1000.0f` (`0x447a0000`); `interval <= 0.0` → `BL 0x1ca5714` + `return false`; senão `timer=0` e `b 0x1cd53e8` (entra no corpo A).

   - Sumidouro: 8 `cbz` → `BL 0x1b88980` em `0x1cd5658` (última instrução da janela); efeitos desconhecidos (U1). 4 `tbz` convergem no corpo C (`0x1cd556c`).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__17` na linha 42 (5 campos: `<>4__this` +0x20, `<interval>5__2` +0x28, `<timer>5__3` +0x2C; linhas 44-48), factory `AutoScroll` nas linhas 162-163 com `[IteratorStateMachine]`; a classe vizinha `<WaitForInit>d__16` (filho `020002da` deste mesmo sub-lote) está no mesmo arquivo.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado. SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, 4.436.886 bytes.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 47 instr. (censo), 796 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `a22631ce…` / `74b91d5d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `41bd17e6…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `claim.json` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **census_incomplete_jump_table** — o conjunto alcançável do censo (47 instruções) é INCOMPLETO para este filho: o desassembly linear do mesmo `.bin` verificado encontra 199 instruções. As 152 além do conjunto do censo são os 4 corpos de case do switch, não dados: começam com stores de `state=-1` (`0x1cd53e4`, `0x1cd55a4`), contêm 20 chamadas BL adicionais e 26 arestas taken adicionais, e terminam no caminho de retorno compartilhado. O censo não conseguiu seguir o `BR` indireto em `0x1cd53dc` (seu registro de aresta tem target nulo).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper `0x1b88980` (sumidouro de falha de nulo) — semântica exata nos caminhos de nulo desta máquina.

- **U2** — Alvos de chamada sem metadados (`0x3d0c368`, `0x3f313b0`, `0x3ccab90`, `0x25751c8`, `0x1fbe9c8`, `0x265f780`, `0x1fbee3c`, `0x3cd1b3c`, `0x1ca5714`), o helper de guarda `0x1b8885c` e as identidades das 7 classes inicializadas por `0x1b886e8`.

- **U3** — Semântica do scheduler Unity dos `yield return null` e do StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees (o que `0x3d0c368` testa, o que `0x25751c8` escreve em `[sp,#8]`, o que `0x265f780` retorna, o que `0x1fbee3c` faz com o índice, o que `0x1ca5714` reporta).

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b886e8` (lazy class init), `0x1b8885c` (guarda pré-chamada) e `0x1b88694` (write barrier).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como noop aqui.

- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que `get_Current` retorna, se Reset lança, e como a coroutine é iniciada (call site do StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e constantes: quais classes os 7 slots lazy-init nomeiam; o que as cadeias estáticas denotam; o que os campos `[x8,#0xb8]`/`[x8,#0x20]`/`[x8,#0x28]` do corpo D são; e o que o divisor `1000.0f` (`0x447a0000`) denota em termos de jogo (ms→s é plausível, NÃO provado).

- **U11** — Cobertura global async/evento/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

- **U12** — Mapeamento estado→corpo NÃO resolvido: qual dos estados 0–3 mapeia para cada um dos 4 corpos (entradas `0x1cd53e0`, `0x1cd54e0`, `0x1cd556c`, `0x1cd55a0`). Nenhum número de estado é atribuído a nenhum corpo neste contrato.

## Adjudicação da revisão independente — accept-partial (U12)

Revisão independente de 2026-12-12 (`batch-04/review/review_sub-batch-16.json`,
base main HEAD `91983211`, rev 2124): **medições confirmadas** — 47 census-reachable instructions, 6 calls, 2 taken + 1 RET (re-medidos com capstone 5.0.7; 0
divergências no fluxo alcançável); linear disassembly 199 instructions, 26 calls, 28 taken edges. Veredito:
**REJECT quanto a done** — a atribuição estado→corpo da jump table
(U12) é bloqueadora de done: o dispatch (`cmp #3, b.hi, ldrb, br x10` em `0x1cd53dc`) passa por uma tabela de 4 bytes em `0xb321d9`
(`.rodata` do `libil2cpp.so`, ausente localmente) e os 4 corpos são descritos
sem atribuição de estado; nenhuma transição afirma `from`/`to`. A tabela de
transições por estado, portanto, não está pinada e o ciclo de vida não está
certificado. **Parcial documentado NÃO vira done.** A atribuição é impossível
sem `libil2cpp.so` (ausente do repo; só no PC/Drive do usuário) — ler os 4
bytes da tabela em `0xb321d9` ou um trace de runtime do dispatch. Até lá o
filho permanece **pending**. Nenhuma medição, transição ou unknown precisa de
retrabalho.

## Ressalvas para a revisão

- **CONTRATO PARCIAL.** Este contrato passou por revisão independente (2026-12-12, review_sub-batch-16) e foi adjudicado como parcial documentado (accept-partial): **não marque este filho `done`** — a atribuição estado→corpo da jump table (U12) é bloqueadora de done; só um revisor com `libil2cpp.so` pode resolver U12.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9); o mapeamento estado→corpo depende dos 4 bytes da jump table em `libil2cpp.so` (U12), ausente localmente.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
