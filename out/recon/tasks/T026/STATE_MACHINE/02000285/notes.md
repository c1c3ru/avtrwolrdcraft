# Notas — T026/STATE_MACHINE/02000285 (sub-lote 15 do lote 4, T026)

Máquina: `<PlayCatIdleAnimation>d__8`, typedef 643, token `0x02000285`,
dono `PazuCore.BottomCat`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (552 bytes, SHA
   `baa10cb8c551f9be5194375b15d7305ff0b567a49e529138f53cef55de6b9398`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado
   salvo em `move-next.asm.txt`. Cruzamento com o censo: **138/138 endereços
   alcançáveis, 22/22 calls, arestas taken idênticas (17/17, STRICT)** ao
   `census.json` (SHA `c04e7f626e94c98fd132252dfb492579503dd915d0450c6f33f6df345a56e1b8`).
   O censo conta 18 arestas não-fallthrough porque inclui a aresta RET em
   `0x1cc1f00`; aqui o RET é contado à parte, nunca como taken. Janela
   `0x1cc1ce0..0x1cc1f08`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cc1d34`, `cmp #1` → estado 1 (`0x1cc1de0`),
     `cbnz -> 0x1cc1dd8` (qualquer outro estado, incl. -1 → `return false`).
     Guarda lazy-init de 4 classes antes do despacho (`0x1cc1cfc-0x1cc1d28`,
     byte `[x20,#0xe44]`).

   - Estado 0, `_type == 2` (Hurray, enum em `owner.cs` linhas 43–48):
     `state=-1`; `_skeletonGraphic` buscado e checado duas vezes; callee
     não identificado `0x351b7a0` chamado duas vezes (`x1=xzr`);
     `0x34d7c1c` uma vez com a string do slot GOT `0x41b0000+0x748`;
     `GetAnimationName` (provável, `0x1cc1ab0`) uma vez com a string do slot
     `0x41b0000+0x750`; `0x34d7f98` uma vez com `w3=1` (loop). **Sem yield,
     sem escrita de Current: retorna `false` e a coroutine COMPLETA na
     primeira chamada.**

   - Estado 0, `_type != 2` (Loving=0 ou Thinking=1): `state=-1`;
     `b.ne -> 0x1cc1dec` (cauda compartilhada com o estado 1). Três rodadas
     de (`0x351b7a0`; `GetAnimationName` provável; `0x34d7c1c` /
     `0x34d7f98`) com strings dos slots GOT `0x41b0000+0x750`, `+0x740` e
     `+0x750`; a última chamada `0x34d7f98` (`0x1cc1eb8`) é precedida por
     `mov w20,#1`. Depois: helper de alocação `0x1b88970` (`0x1cc1ec8`),
     `fmov s0,#5.0` (`0x1cc1ecc`), callee `0x3cd11cc` (`0x1cc1ed8`) — forma
     compatível com `new WaitForSeconds(5.0f)`, NÃO provada. Current (+0x18)
     recebe o objeto (`str x21,[x19,#0x18]!` em `0x1cc1edc`, write barrier em
     `0x1cc1ee8`); estado = 1 (`stur w20,[x19,#-8]` em `0x1cc1eec`); retorna
     `true`.

   - Estado 1 (`0x1cc1de0`): `state=-1`; `<>4__this` checado; cai direto na
     cauda `0x1cc1dec` — **o `_type` NÃO é re-checado neste caminho**: o
     estado 1 sempre toma a cauda não-Hurray, produz o mesmo yield
     (WaitForSeconds de 5.0f) e volta ao estado 1. **Não há saída do estado
     1 dentro desta janela**: a máquina gira para sempre (re-animando a cada
     ~5s, dependente do scheduler) salvo parada pelo host ou falha de callee.

   - Sumidouros: 12 `cbz` → `BL 0x1b88980` em `0x1cc1f04` (última instrução
     da janela; nenhum RET depois dela na janela); efeitos desconhecidos
     (U1). Não há sumidouro de bounds nesta máquina (nenhum `b.hs`) e
     nenhuma invocação de delegate (`blr`).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada
     (só stubs no .cs, linhas 25, 30, 33, 36, 39; getters com hint
     `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 6–41
   (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20),
   factory `PlayCatIdleAnimation` nas linhas 68–69 com
   `[IteratorStateMachine]`; enum `Type` nas linhas 43–48
   (Loving=0, Thinking=1, Hurray=2); `_type` +0x20 (linha 51),
   `_skeletonGraphic` +0x28 (linha 53); `GetAnimationName(string)` na
   linha 64 — único método privado da classe que recebe uma string, base da
   identificação provável do alvo local `0x1cc1ab0` (não provada).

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
| MoveNext: 138 instr. (censo), 552 B, arestas, 22 calls (censo) | `census.json` + `census.bin` | `c04e7f62…` / `baa10cb8…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6a9fd697…` (capstone 5.0.7) |
| Classe/campos/factory/enum Cpp2IL | `owner.cs` | `e421183f…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | (ver `_evidence.json`) |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

Nota: `methods.move.file_offset` (`0x1cbdce0`) é **derivado** (vaddr − 0x4000,
mesmo deslocamento de imagem do filho-modelo 02000644), não metadado do
censo — o censo não traz `file_offset`. Todo o resto de `methods.move`
(method_definition_index 4771, token `0x060012a4`, vaddr `0x1cc1ce0`,
parameter_count 0) foi copiado verbatim do censo.

## Divergências encontradas

- Censo == desassembly em endereços, calls e arestas taken (RET contado à
  parte, como exige a regra do lote 4); offsets Cpp2IL == uso no MoveNext.
- Estado 1 **não** re-checa `_type`: cai direto na cauda `0x1cc1dec`, então
  uma máquina que entrou no estado 1 nunca mais alcança o caminho de
  conclusão Hurray — o ramo `_type==2` só é alcançável a partir do estado 0.
- Diferente do filho-modelo (02000644), esta máquina **não tem** sumidouro
  de bounds (nenhum `b.hs`), **não tem** invocação de delegate (`blr`) e o
  único valor de yield é um objeto com forma de WaitForSeconds — nunca null.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.
- **U2** — Alvos de chamada sem metadados (0x351b7a0, 0x34d7c1c, 0x34d7f98, 0x3cd11cc), o provável GetAnimationName em 0x1cc1ab0 (não provado), o conteúdo dos slots GOT 0x41b0000+0x740/+0x748/+0x750 e as identidades das classes inicializadas por 0x1b886e8.
- **U3** — Semântica do scheduler Unity para `yield return WaitForSeconds(5.0f)` e StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e despacho de StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (0x351b7a0, 0x34d7c1c, 0x34d7f98, 0x3cd11cc, GetAnimationName) — em particular o que 0x351b7a0 retorna, o que 0x34d7c1c/0x34d7f98 fazem com os nomes de animação e se 0x3cd11cc é mesmo o construtor de WaitForSeconds.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).
- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e despacho de cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa, o que get_Current retorna, se Reset lança e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).
- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final do ciclo de vida desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai, 'Parent prerequisite not accepted'); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, genéricos, contratos do scheduler) está fora deste recorte.
- **U10** — Identidades estáticas e significados dos floats: o conteúdo das três strings dos slots estáticos passadas a GetAnimationName, o que os 5.0f de espera denotam em termos de jogo e o significado em jogo dos valores do enum `_type` além dos nomes do owner.cs (Loving/Thinking/Hurray).
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
