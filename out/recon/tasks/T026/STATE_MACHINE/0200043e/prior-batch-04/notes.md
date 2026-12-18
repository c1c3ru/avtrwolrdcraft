# Notas — T026/STATE_MACHINE/0200043e (sub-lote 17 do lote 4, T026)

Máquina: `<PlayAnimation>d__8`, typedef 1084, token `0x0200043e`,
dono `PazuCore.AF.ActionBar.RateUsButton`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1900 bytes, SHA `0fe3eb9087898a37d56ac8a8276ddddb436feadc545c134bd8507c41df5a3821`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **475 instruções decodificadas linearmente** na janela `0x1d200e8..0x1d20854`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Um único `ret` em `0x1d2083c`. O censo alcança só **72/475** instruções (15/77 calls, 3/64 taken) porque não resolve o `br x10` indireto em `0x1d201e8` — divergência registrada abaixo, não contradição: todo endereço/call/aresta do censo está no desassembly.

2. **Despacho por jump table** — `ldr state` em `0x1d201c4`, `cmp #3`, `b.hi -> 0x1d20280` (estado > 3, unsigned, incluindo -1 → `false`); para estados 0..3: tabela em `0xb558ee` (`adrp x9,#0xb55000` + `add #0x8ee`), base `0x1d201ec`, entradas `uint8` (`ldrb w11,[x9,x8]`, `add x10,x10,x11,lsl #2`), `br x10` em `0x1d201e8`. A tabela (4 entradas × 1 byte = 4 bytes) está no `.rodata` do `libil2cpp.so` — fora do `.bin`, fora do repo. **O mapeamento estado→corpo é desconhecido (U12, bloqueante).** A entrada do 4º estado nem é identificada (único outro ponto de junção plausível: o `mov x1, xzr` morto em `0x1d20534`, inalcançável por fall-through).

3. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Três blocos de entrada identificados pelos stores `state=-1`:
     - **Bloco A** (`0x1d201ec`): opera `_shine` (+0x100, owner.cs line 44) via calls `0x3cd3ba4`/`0x3cd3c30` (segunda com `s0=-130.0f`, `s2=0.0f`) e `0x3cc84e4`; monta um array de 6 objetos (elementos: static, float 130.0f, static, byte 1, static, float 2.0f) com bounds check por elemento; chama `0x1e8e244`/`0x1e91c38`; yield estado 2 com `Current = WaitForSeconds(2.0f)`.
     - **Bloco B** (`0x1d20288`): só aloca/constrói `WaitForSeconds(1.0f)`; yield estado 1. Nenhum campo do dono é lido ou escrito neste caminho.
     - **Bloco C** (`0x1d202cc`): opera `_heart` (+0x108, owner.cs line 46) via `0x3cc84e4`; monta um array de 8 objetos (elementos: static, par Vector2-ish com float de `.rodata 0xb2f000+0xe30` escalado por 0.6f, static, float 0.5f, static, int 21, static, delegate); constrói um delegate (alvo presumido `RateUsButton.<PlayAnimation>b__8_0`, owner.cs line 51, NÃO provado); chama `0x1e8e244`/`0x1e931d0`; yield estado 3 com `Current = WaitForSeconds(1.0f)`.
   - Stubs de falha (`0x1d20840-0x1d20850`): bounds-check (`BL 0x1b88988`, 14 sites), virtual-call nulo (`BL 0x1b889a4`, 14 sites, com fall-through para `BL 0x1b8884c`), null (`BL 0x1b88980`, 7 sites); efeitos desconhecidos (U1).
   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25, 30, 33, 36, 39).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__8` nas linhas 6–41 (3 campos); `_shine` `RectTransform` +0x100 (linha 44), `_heart` `Graphic` +0x108 (linha 46); `<PlayAnimation>b__8_0` na linha 51; factory `PlayAnimation` nas linhas 65–66 com `[IteratorStateMachine]`. Esta máquina **não escreve nenhum campo do dono**: os dois arrays são locais de frame (x21/x22), preenchidos elemento a elemento com bounds checks e write barriers; `_shine` e `_heart` são só lidos.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 72 instr. alcançáveis (censo), 1900 B, 15 calls, 3 taken (censo) | `census.json` + `census.bin` | `9ee658e3…` / `0fe3eb90…` |
| Desassembly MoveNext, 475 instr., 77 calls, 64 taken (esta rodada) | `move-next.asm.txt` | `0fbffd6f…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `39024590…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Identidade `WaitForSeconds..ctor` vaddr `0x3cd11cc` (corroboração) | sibling child 0200042e's contract (linear-scope call at 0x1d1cce4, itself presumed, NOT proven) | `ebac57b4…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **Censo incompleto vs desassembly**: 72 instruções alcançáveis no censo contra 475 no desassembly (403 a mais na região de despacho); 15 calls no censo contra 77 no desassembly; 3 taken no censo contra 64 no desassembly. Limitação do censo (`bounded_flow_only`, `complete_body_proven=false`), não contradição: todo endereço/call/aresta do censo está no desassembly.
- **File offset**: o censo deste filho não traz `metadata_targets`, então o delta 0x4000 (vaddr − 0x4000 = file_offset) foi corroborado pelos censos verificados dos filhos irmãos 02000427 e 0200042a na mesma imagem, não fixado por este censo.

## Candidato a pending — motivo (U12)

O núcleo semântico desta máquina — qual estado (0..3) entra em qual corpo (A: shine + array → yield estado 2; B: WaitForSeconds(1.0) → yield estado 1; C: heart + array + delegate → yield estado 3) — depende de **4 bytes de jump table em `libil2cpp.so`** (`.rodata 0xb558ee`, 4 entradas `uint8`), fora do repo e fora do `.bin` do censo; a entrada do 4º estado nem é identificada. O contrato certifica o conjunto limitado de efeitos e toda a estrutura em nível de instrução, mas NÃO o mapeamento estado→corpo. **Revisão independente decide done vs pending; não marcar done só com este contrato.**

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink, 7 sites), 0x1b889a4 (virtual-call failure, 14 sites) e 0x1b88988 (bounds-check failure, 14 sites) — semântica exata nos caminhos de falha desta máquina.

- **U2** — Alvos de chamada sem metadados (62 dos 77 BLs estão fora do conjunto alcançável do censo), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity (`yield return WaitForSeconds`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (shine calls, 0x3cc84e4, 0x1e8e244/0x1e91c38/0x1e931d0, presumido WaitForSeconds..ctor, presumido alvo do delegate `b__8_0`); em particular o que as calls fazem e para que os arrays construídos são passados.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina; em particular como os stubs de falha se comportam e se existe landing pad.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init, ×16), 0x1b88970 (alocação, ×4), 0x1b88694 (write barrier, ×17), 0x1b88860 (virtual call, ×14), 0x1b88864 (boxed-value, ×6).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: o float de `.rodata 0xb2f000+0xe30` (valor Vector2-ish), o método do delegate construído, as classes dos statics inicializados preguiçosamente.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

- **U12** — Mapeamento da jump table: qual estado (0..3) entra em qual corpo; a entrada do 4º estado nem é identificada. **Bloqueante — candidato a pending.**
