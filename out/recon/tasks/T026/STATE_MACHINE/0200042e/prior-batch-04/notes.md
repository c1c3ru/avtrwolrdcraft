# Notas — T026/STATE_MACHINE/0200042e (sub-lote 17 do lote 4, T026)

Máquina: `<Start>d__16`, typedef 1068, token `0x0200042e`,
dono `PazuCore.AF.Feed.FeedView`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2280 bytes, SHA `7933355bf242e9e6e5e3ad39bde6d822535a2adbcf3eef66a104b56aaa3581eb`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **570 instruções decodificadas linearmente** na janela `0x1d1c66c..0x1d1cf54`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Um único `ret` em `0x1d1cef0`. O censo alcança só **96/570** instruções (20/102 calls, 2/112 taken) porque não resolve o `br x10` indireto em `0x1d1c7c4` — divergência registrada abaixo, não contradição: todo endereço/call/aresta do censo está no desassembly.

2. **Despacho por jump table** — `ldr state` em `0x1d1c7a4`, `cmp #4`, `b.hi -> 0x1d1ced0` (estado > 4, unsigned, incluindo -1 e -3 → `false`); para estados 0..4: tabela em `0xb558e4` (`adrp x9,#0xb55000` + `add #0x8e4`), base `0x1d1c7c8`, entradas `uint16` (`ldrh w11,[x9,x8,lsl #1]`, `add x10,x10,x11,lsl #2`), `br x10` em `0x1d1c7c4`. A tabela (5 entradas × 2 bytes = 10 bytes) está no `.rodata` do `libil2cpp.so` — fora do `.bin`, fora do repo. **O mapeamento estado→corpo é desconhecido (U12, bloqueante).**

3. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Três blocos de entrada identificados pelos stores `state=-1`:
     - **Bloco A** (`0x1d1c7c8`): chama `0x1d1bfbc`, carrega `_feedItemModels` (+0x80), monta o loop de itens (enumerador em `[sp,#0x50]`, MoveNext presumido `0x29c0b20`), escolhe prefab portrait/landscape por tipo, constrói views e anexa a `_feedItems` (+0x78, com grow via `0x2cf071c` quando cheio), alterna `_landscapeRightContent` (+0x88); no fim do loop, monta o enumerador `<>7__wrap1` (+0x28), marca `state=-3` (transiente), e ou chama o presumido `<>m__Finally1` (`0x1d1cf54`) e termina (`false`), ou dá yield estado 4 com `Current = WaitForSeconds` novo (duração = float de `.rodata 0xb2fdfc`, ilegível).
     - **Bloco B** (`0x1d1c894`): chama o feature `0x1d18d54`; `Current=null`; yield estado 1 (retorno true) ou estado 3 (retorno false).
     - **Bloco C** (`0x1d1c904`): lê/constrói o delegate em cache (campo +8; alvo presumido `<>c.<Start>b__16_0`, owner.cs line 16, NÃO provado), aloca e constrói `WaitWhile`; `Current = WaitWhile`; yield estado 2.
   - Sumidouro: 24 `cbz` → 24 stubs de `BL 0x1b88980` em `0x1d1cd3c-0x1d1cda0`; efeitos desconhecidos (U1). Se o helper retornar, o fall-through cai em 48 trampolines (`b 0x1d1ce20`/`b 0x1d1ce70`) e na região dispose/finally (`0x1d1ce70-0x1d1cf50`); nenhum branch direto alcança os trampolines.
   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 54, 61, 64, 67, 70).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__16` nas linhas 34–72 (4 campos, incluindo `<>7__wrap1` +0x28 na linha 39); classe `<>c` nas linhas 6–22 com `<>9__16_0` (linha 9) e `<Start>b__16_0` (linha 16); `<>m__Finally1` na linha 56; campos `_feedLayoutPortraitItemPrefab` +0x48 (linha 117), `_feedLayoutLayoutLandscapeItemPrefab` +0x50 (linha 119), `_scrollRect` +0x58 (linha 121), `_feedItems` +0x78 (linha 123), `_feedItemModels` +0x80 (linha 124), `_landscapeRightContent` +0x88 (linha 125); factory `Start` nas linhas 173–174 com `[IteratorStateMachine]`.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 96 instr. alcançáveis (censo), 2280 B, 20 calls, 2 taken (censo) | `census.json` + `census.bin` | `ebac57b4…` / `7933355b…` |
| Desassembly MoveNext, 570 instr., 102 calls, 112 taken (esta rodada) | `move-next.asm.txt` | `11d833d4…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c955d253…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Identidade `WaitWhile..ctor` vaddr `0x3cd1388` (corroboração) | censo verificado do filho irmão 02000427 | `ad0d0e7c…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- **Censo incompleto vs desassembly**: 96 instruções alcançáveis no censo contra 570 no desassembly (474 a mais na região de despacho); 20 calls no censo contra 102 no desassembly; 2 taken no censo contra 112 no desassembly. Limitação do censo (`bounded_flow_only`, `complete_body_proven=false`), não contradição: todo endereço/call/aresta do censo está no desassembly.
- **File offset**: o censo deste filho não traz `metadata_targets`, então o delta 0x4000 (vaddr − 0x4000 = file_offset) foi corroborado pelos censos verificados dos filhos irmãos 02000427 e 0200042a na mesma imagem, não fixado por este censo.

## Candidato a pending — motivo (U12)

O núcleo semântico desta máquina — qual estado (0..4) entra em qual corpo (A: loop de itens → yield estado 4 ou término; B: feature call → yield estado 1 ou 3; C: WaitWhile → yield estado 2) — depende de **10 bytes de jump table em `libil2cpp.so`** (`.rodata 0xb558e4`, 5 entradas `uint16`), fora do repo e fora do `.bin` do censo. O contrato certifica o conjunto limitado de efeitos e toda a estrutura em nível de instrução, mas NÃO o mapeamento estado→corpo. **Revisão independente decide done vs pending; não marcar done só com este contrato.**

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink, 24 stubs) — semântica exata, incluindo se retorna (um retorno cairia nos trampolines/dispose).

- **U2** — Alvos de chamada sem metadados (82 dos 102 BLs), o guard helper 0x1b8885c, as identidades das classes inicializadas por 0x1b886e8 e o helper 0x1b88978.

- **U3** — Semântica do scheduler Unity (`yield return WaitWhile`/`WaitForSeconds`/`null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (0x1d1bfbc, feature call, WaitWhile..ctor, presumido WaitForSeconds..ctor, presumidos enumerator MoveNext/Dispose e <>m__Finally1, predicado `b__16_0`, item builders); em particular o que o predicado testa e quanto dura o WaitForSeconds.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina; em particular como a região trampolines/dispose é entrada e se existe landing pad.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: duração do WaitForSeconds (float em 0xb2fdfc), método do delegate construído, classes dos statics inicializados preguiçosamente, objeto do feature call.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

- **U12** — Mapeamento da jump table: qual estado (0..4) entra em qual corpo. **Bloqueante — candidato a pending.**
