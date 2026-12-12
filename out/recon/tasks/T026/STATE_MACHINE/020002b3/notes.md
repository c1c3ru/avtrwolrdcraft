# Notas — T026/STATE_MACHINE/020002b3 (sub-lote 15 do lote 4, T026)

Máquina: `<GetGameModeIfPossible>d__34`, typedef 689, token `0x020002b3`,
dono `PazuCore.PazuGameMode.PazuGameModeManager`. Base: fila revisão 2124,
main HEAD `91983211`, filho em estado `pending`, disposição
`conditional_dependency_pending`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (592 bytes, SHA
   `c6c46827aebde8d4c3a7dd6049afc98a8ad4b0fc6cb3f9bafa821951a84f0c65`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado
   salvo em `move-next.asm.txt`. Cruzamento com o censo: **148/148 endereços
   alcançáveis, 23/23 calls, arestas taken idênticas (16/16, STRICT)** ao
   `census.json` (SHA `2f6dd4963a8b2619dccee81488d38aed6fe77d5f53f825d4f2144ff7755a73f7`).
   O censo conta 17 arestas não-fallthrough porque inclui a aresta RET em
   `0x1cc8e14`; aqui o RET é contado à parte, nunca como taken. Janela
   `0x1cc8be8..0x1cc8e38`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cc8c60`, `cmp #1` → estado 1 (`0x1cc8cd8`),
     `cbnz -> 0x1cc8e04` (qualquer outro estado, incl. -1 → `return false`).
     Guarda lazy-init de 7 classes antes do despacho (`0x1cc8c04-0x1cc8c54`,
     byte `[x20,#0xe92]`). Há ainda lazy-inits no meio do corpo (bytes
     `[x21,#0xf11]` em `0x1cc8d0c` e `[x21,#0xcd2]` em `0x1cc8d8c`).

   - Estado 0 (`0x1cc8c70`): `state=-1`. Display class alocada por
     `0x1b88970` (`0x1cc8c88`, classe GOT `0x41b0000+0xad8`, presumida
     `<>c__DisplayClass34_0`) e construída por `0x339a46c` (`0x1cc8c94`,
     `x1=xzr`); guardada em `<>8__1` (+0x28) com write barrier.
     `<>4__this` guardado no campo +0x18 da display class com write
     barrier. `<>4__this` checado (null → sumidouro). Flag do dono
     `_isGettingGameModeInProgress` (+0x29, owner.cs linha 76) lida em
     `0x1cc8cc4`: se já setada (`cbnz -> 0x1cc8e04`), a coroutine
     **COMPLETA imediatamente** (return false, sem request, sem yield); se
     livre, a flag é setada para 1 (`strb` em `0x1cc8cd0`; nunca limpa
     nesta janela) e o controle cai na cauda compartilhada (T4).

   - Estado 1 (`0x1cc8cd8`): `state=-1`; cai direto na cauda `0x1cc8ce0`. A
     flag de progresso (+0x29) **NÃO** é re-checada neste caminho: quem
     deu yield no estado 1 só re-executa o cheque do bool estático em T4.

   - Cauda compartilhada (`0x1cc8ce0`): um bool estático é lido via a
     classe do slot GOT `0x41ae000+0xf98` (byte em
     `[[classe]+0xb8]+0x20`, `0x1cc8ce8-0x1cc8d34`; forma compatível com o
     backing field estático `IsReceivcedGameMode`, owner.cs linha 67, NÃO
     provada), atrás de duas guardas pré-chamada (`0x1b8885c` em `0x1cc8cf4`
     e `0x1cc8d24`). Se o byte é 0 (`cbz -> 0x1cc8e18`): Current = null,
     estado = 1, retorna `true` (yield null, T5). Se diferente de zero:
     `op` (+0x10 da display class) recebe a string estática do slot GOT
     `0x41b0000+0xae0`; um objeto de request é alocado (`0x1b88970` em
     `0x1cc8d60`, classe GOT `0x41ad000+0x938`) e construído por `0x28f8fa8`
     (`0x1cc8d74`, argumento estático do slot GOT `0x41ad000+0x930`); um
     objeto com forma de delegate é alocado (`0x1b88970` em `0x1cc8dc4`,
     classe GOT `0x41ae000+0x6d8`) e construído por `0x28802a0` (`0x1cc8de0`,
     display class + ponteiro de método do slot GOT `0x41b0000+0xad0`,
     plausivelmente `<GetGameModeIfPossible>b__0`, NÃO provado); então o
     callee não identificado `0x1cde9e0` é chamado com 6 argumentos
     (`x21`, string `op`, objeto de request, delegate, `w4=1`, `x5=xzr`) em
     `0x1cc8e00`. O controle cai em `0x1cc8e04` (`mov w0,wzr`): a coroutine
     **COMPLETA (false) após disparar o request**; a resposta chega depois
     via o callback `b__0`, NÃO via esta coroutine (U4).

   - Yield null (`0x1cc8e18`): `str xzr,[x19,#0x18]!` (Current = null),
     write barrier em `0x1cc8e24`, `mov w0,#1`, `stur w0,[x19,#-8]`
     (estado = 1), `b 0x1cc8e08` (retorna `true`). Alcançado só a partir da
     cauda quando o bool estático está limpo. Sem timeout ou espera
     máxima: a máquina dá yield a cada frame até o flag virar (U3).

   - Sumidouros: 5 `cbz` → `BL 0x1b88980` em `0x1cc8e34` (última instrução
     da janela; nenhum RET depois dela na janela); efeitos desconhecidos
     (U1). Não há sumidouro de bounds nesta máquina (nenhum `b.ls`/`b.hs`).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada
     (só stubs no .cs, linhas 38, 43, 46, 49, 52; getters com hint
     `//Length: 8` nas linhas 28/34 — hint, não corpo medido). O callback de
     resposta `<GetGameModeIfPossible>b__0(string)` (linha 13) também não
     foi medido: só aparece como ponteiro de método (slot GOT
     `0x41b0000+0xad0`), nunca invocado nesta janela (U4).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__34` nas linhas
   18–54 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this`
   +0x20, `<>8__1` +0x28), factory `GetGameModeIfPossible` nas linhas
   152–153 com `[IteratorStateMachine]`; display class
   `<>c__DisplayClass34_0` nas linhas 6–15 (`op` +0x10, `<>4__this` +0x18,
   `b__0(string)` linha 13); campos do dono: `<IsReceivcedGameMode>`
   estático (linha 67), `<IsGameInReview>` +0x20, `<ShouldSendAnalyticsEvents>`
   +0x28, `_isGettingGameModeInProgress` +0x29 (linha 76).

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
| MoveNext: 148 instr. (censo), 592 B, arestas, 23 calls (censo) | `census.json` + `census.bin` | `2f6dd496…` / `c6c46827…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a3240646…` (capstone 5.0.7) |
| Classe/campos/factory/display class Cpp2IL | `owner.cs` | `300982c4…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | (ver `_evidence.json`) |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

Nota: `methods.move.file_offset` (`0x1cc4be8`) é **derivado** (vaddr − 0x4000,
mesmo deslocamento de imagem do filho-modelo 02000644), não metadado do
censo — o censo não traz `file_offset`. Todo o resto de `methods.move`
(method_definition_index 4923, token `0x0600133c`, vaddr `0x1cc8be8`,
parameter_count 0) foi copiado verbatim do censo.

## Divergências encontradas

- Censo == desassembly em endereços, calls e arestas taken (RET contado à
  parte, como exige a regra do lote 4); offsets Cpp2IL == uso no MoveNext.
- Esta máquina tem **apenas um** helper de falha (null 0x1b88980) e **nenhum**
  sumidouro de bounds, diferente do filho-modelo (02000644), que tem dois.
- A flag `_isGettingGameModeInProgress` (+0x29, owner.cs linha 76) é setada
  na primeira entrada do estado 0 e nunca limpa nesta janela: uma segunda
  entrada de estado 0 (uma segunda instância do iterador) completa
  imediatamente sem disparar nada.
- O request é disparado (`0x1cde9e0`) e a coroutine completa na mesma
  chamada; a resposta é tratada pelo callback `b__0` (owner.cs linha 13),
  que só aparece como ponteiro de método e nunca é invocado nesta janela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.
- **U2** — Alvos de chamada sem metadados (0x339a46c, 0x28f8fa8, 0x28802a0, 0x1cde9e0), o conteúdo dos slots GOT, as identidades das classes inicializadas por 0x1b886e8 e a semântica exata da guarda pré-chamada 0x1b8885c.
- **U3** — Semântica do scheduler Unity para `yield return null` e StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e despacho de StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (0x339a46c, 0x28f8fa8, 0x28802a0, 0x1cde9e0) e do callback de resposta `<GetGameModeIfPossible>b__0` — em particular que request 0x1cde9e0 dispara, o que são a string `op` e o objeto de request e o que o callback faz com o texto da resposta.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier) e 0x1b8885c (guarda pré-chamada).
- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e despacho de cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa, o que get_Current retorna, se Reset lança e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).
- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final do ciclo de vida desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai, 'Parent prerequisite not accepted'); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, genéricos, contratos do scheduler) está fora deste recorte.
- **U10** — Identidades estáticas e significados das strings: o conteúdo das strings estáticas (`op` do slot GOT 0x41b0000+0xae0; o argumento estático do slot GOT 0x41ad000+0x930), a identidade do bool estático lido na cauda (forma compatível com IsReceivcedGameMode, NÃO provada), o que é o valor `x21` (primeiro argumento de 0x1cde9e0) e o que o request denota em termos de jogo.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
