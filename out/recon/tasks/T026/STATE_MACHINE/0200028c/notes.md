# Notas — T026/STATE_MACHINE/0200028c (sub-lote 15 do lote 4, T026)

Máquina: `<WindowCloseAnim>d__8`, typedef 650, token `0x0200028c`,
dono `PazuCore.PazuNotification`. Base: fila revisão 2124, main HEAD
`91983211`, filho em estado `pending`, disposição
`conditional_dependency_pending`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (916 bytes, SHA
   `62bada1d947207131c0ae738b4dceb3d53a53302008537d91bd039509c398fd0`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado
   salvo em `move-next.asm.txt`. Cruzamento com o censo: **229/229 endereços
   alcançáveis, 40/40 calls, arestas taken idênticas (31/31, STRICT)** ao
   `census.json` (SHA `8fc2ccd55c10d01b42fa503df134e3c7edb8185dad53b54c2a36d9132a2c8ab4`).
   O censo conta 32 arestas não-fallthrough porque inclui a aresta RET em
   `0x1cc52f0`; aqui o RET é contado à parte, nunca como taken. Janela
   `0x1cc4f74..0x1cc5308`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cc5020`, `cmp #1` → estado 1 (`0x1cc5088`),
     `cbnz -> 0x1cc50b0` (qualquer outro estado, incl. -1 → `return false`).
     Guarda lazy-init de 11 classes antes do despacho (`0x1cc4f94-0x1cc5014`,
     byte `[x20,#0xe5a]`).

   - Estado 0 (`0x1cc5034`): `state=-1`; `window` (+0x20 do dono) carregado
     em `x21`. Um array de 6 elementos é alocado por `0x1b887cc` (`0x1cc5054`,
     classe do slot GOT `0x41ae000+0x18`, contagem 6 — forma de array NÃO
     provada) em `x22`; elementos em +0x20..+0x48, cada um precedido de
     cheque de comprimento contra `[x22,#0x18]` (`cmp #1..#5`, `b.ls` →
     sumidouro de bounds) e de cheque de tipo via `0x1b88860` (`cbz` →
     sumidouro de cast), com write barrier após cada escrita. Valores:
     [0] valor de slot estático (GOT `0x41ae000+0x80`, ou null); [1] float
     1.0f boxeado (`0x1b88864` em `0x1cc50ec`, `0x3f800000`); [2] valor de
     slot estático (GOT `0x41ae000+0x38`, ou null); [3] float 0.5f boxeado
     (`0x1b88864` em `0x1cc5184`, `0x3f000000`); [4] valor de slot estático
     (GOT `0x41b0000+0x7c8`, ou null); [5] valor de slot estático (GOT
     `0x41b0000+0x820`, ou null). Depois: guarda pré-chamada (`0x1b8885c` em
     `0x1cc525c`, pulada quando `[classe +0xe0] != 0`), callee não
     identificado `0x1e8e244` (array, null) e callee não identificado
     `0x1e931d0` (window, resultado anterior, null). Então uma alocação com
     forma de delegate (`0x1b88970` em `0x1cc5288`, classe GOT
     `0x41ae000+0x408`) construída por `0x2b2b114` (`0x1cc52a4`, this +
     ponteiro de método do slot GOT `0x41b0000+0x818`, plausivelmente
     `<WindowCloseAnim>b__8_0`, NÃO provado); uma segunda alocação
     (`0x1b88970` em `0x1cc52b4`, classe GOT `0x41ae000+0x828`) passada a
     `0x3cd1388` (`0x1cc52c4`, delegate, null) — o par tem forma de
     `new Func<bool>(this, b__8_0)` + `new WaitUntil(func)`, NÃO provada.
     Current (+0x18) recebe o objeto (`str x20,[x19,#0x18]!` em `0x1cc52c8`,
     write barrier em `0x1cc52d4`); estado = 1 (`mov w0,#1` em `0x1cc52d8`;
     `stur w0,[x19,#-8]` em `0x1cc52dc`); retorna `true`.

   - Estado 1 (`0x1cc5088`): `state=-1`; `<>4__this` checado; callee não
     identificado `0x3cc84e4` (this, null) em `0x1cc509c` — forma compatível
     com `Component.get_gameObject`, NÃO provada — resultado checado;
     callee não identificado `0x3ccad98` (resultado anterior, `w1=0`,
     `x2=xzr`) em `0x1cc50ac` — forma compatível com
     `GameObject.SetActive(false)`, NÃO provada. Cai em `0x1cc50b0`
     (`mov w0,wzr`) e retorna `false`: **a coroutine COMPLETA nesta
     chamada, sem yield**.

   - Sumidouros: **três** helpers distintos, cada um um `BL` na cauda da
     janela: bounds `0x1b88988` em `0x1cc52f4` (6 sites: 5 `b.ls` de
     comprimento de array + 1 `cbz` de comprimento 0 em `0x1cc50c0`); null
     `0x1b88980` em `0x1cc52f8` (4 `cbz`); cast `0x1b889a4` em `0x1cc52fc`
     (6 `cbz` após os cheques `0x1b88860`). Efeitos desconhecidos (U1).
     **Nota:** o bloco de cast cai por fallthrough em `0x1cc5300`
     (`mov x1,xzr`; `BL 0x1b8884c` em `0x1cc5304`, última instrução da
     janela) — ou seja, SE `0x1b889a4` retornar, a execução alcança uma
     quarta chamada de helper, também de semântica desconhecida.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada
     (só stubs no .cs, linhas 25, 30, 33, 36, 39; getters com hint
     `//Length: 8` nas linhas 15/21 — hint, não corpo medido). O predicado
     gerado pelo compilador `<WindowCloseAnim>b__8_0` (linha 52) também não
     foi medido: é a condição presumida do WaitUntil, sem corpo em
     evidência (U4).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 6–41
   (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20),
   factory `WindowCloseAnim` nas linhas 60–61 com `[IteratorStateMachine]`;
   predicado `<WindowCloseAnim>b__8_0()` na linha 52; campos do dono
   `window` +0x20 (linha 44), `massage` +0x28, `startScale` +0x30,
   `_autoCloseCoroutine` +0x40.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** —
   registro do filho: estado `pending`, dependências `T022/T023/T024/T025`,
   0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper
   StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall
   `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como
   conhecidos-porém-externos; o wrapper de início **deste** filho não foi
   medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 229 instr. (censo), 916 B, arestas, 40 calls (censo) | `census.json` + `census.bin` | `8fc2ccd5…` / `62bada1d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `2c45ab59…` (capstone 5.0.7) |
| Classe/campos/factory/predicado Cpp2IL | `owner.cs` | `db071ec3…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | (ver `_evidence.json`) |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

Nota: `methods.move.file_offset` (`0x1cc0f74`) é **derivado** (vaddr − 0x4000,
mesmo deslocamento de imagem do filho-modelo 02000644), não metadado do
censo — o censo não traz `file_offset`. Todo o resto de `methods.move`
(method_definition_index 4817, token `0x060012d2`, vaddr `0x1cc4f74`,
parameter_count 0) foi copiado verbatim do censo.

## Divergências encontradas

- Censo == desassembly em endereços, calls e arestas taken (RET contado à
  parte, como exige a regra do lote 4); offsets Cpp2IL == uso no MoveNext.
- Esta máquina tem **três** helpers de falha (null 0x1b88980, bounds
  0x1b88988, cast 0x1b889a4), diferente do filho-modelo (02000644), que tem
  dois — e o bloco de cast cai por fallthrough numa quarta chamada de helper
  (`BL 0x1b8884c` em `0x1cc5304`), alcançável só se `0x1b889a4` retornar.
- O valor de yield é um objeto com forma de WaitUntil construído a partir
  de um delegate cujo alvo é plausivelmente o predicado gerado pelo
  compilador `<WindowCloseAnim>b__8_0` (owner.cs linha 52); o corpo do
  predicado não foi medido, então a espera não tem duração limitada por
  esta evidência.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null), 0x1b88988 (bounds) e 0x1b889a4 (cast) — semântica exata nos caminhos de falha — mais 0x1b8884c, alcançável só por fallthrough do bloco de cast.
- **U2** — Alvos de chamada sem metadados (alocação de array 0x1b887cc, cheque de cast 0x1b88860, box 0x1b88864, guarda pré-chamada 0x1b8885c, helper de fallthrough 0x1b8884c), as identidades das classes inicializadas por 0x1b886e8 e o conteúdo dos slots GOT (valores estáticos e ponteiro de método).
- **U3** — Semântica do scheduler Unity para `yield return WaitUntil(...)` e StartCoroutine — sem duração de frame medida; ordem de retomada, timing de avaliação do predicado, pausa/timescale, destruição do host e despacho de StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (0x1e8e244, 0x1e931d0, 0x3cc84e4, 0x3ccad98, 0x2b2b114, 0x3cd1388) e do predicado `<WindowCloseAnim>b__8_0` — em particular o que as duas chamadas do estado 0 fazem com o array e a window, o que as chamadas do estado 1 desativam e qual condição o WaitUntil aguarda.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).
- **U6** — Internos dos helpers: 0x1b886e8, 0x1b88970, 0x1b88694, 0x1b887cc, 0x1b88860, 0x1b88864, 0x1b8885c e 0x1b8884c.
- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e despacho de cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa, o que get_Current retorna, se Reset lança e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).
- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final do ciclo de vida desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai, 'Parent prerequisite not accepted'); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, genéricos, contratos do scheduler) está fora deste recorte.
- **U10** — Identidades estáticas e significados dos floats: o conteúdo dos quatro valores de slot estático do array, o que os floats boxeados 1.0f e 0.5f denotam e o que o array de 6 elementos e as duas chamadas do estado 0 denotam em termos de jogo.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
