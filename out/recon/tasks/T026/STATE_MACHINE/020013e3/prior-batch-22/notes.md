# Notas — T026/STATE_MACHINE/020013e3 (filho 5/5 do lote 22)

Máquina: `<ShowPanel>d__19`, typedef 5089, token `0x020013e3`,
dono `PWC.QA.RTA.RTAPanelUIHandler`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — a exclusão NÃO SE SUSTENTA como registrada.**
A máquina aguarda `ResetWorldAsync_Internal`, que o registro irmão
020013e2 (mesmo lote, censo + desassembly verificados) prova chamar
`PazuCore.WindowManager` (código de jogo); e a própria máquina produz
um objeto por duas chamadas não identificadas, grava-o num campo e o
marca `DontDestroyOnLoad` — persistência de cena cujo objeto e
produtores são desconhecidos. Além disso, 24 dos 33 alvos BL seguem
sem identificação (`metadata_methods.jsonl` 404 no main). O filho
segue pending e precisa de re-decisão de escopo. Nenhum contrato
semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013e3.json` (36.989 bytes,
   SHA `035a9e814bbd2f13111eef2982475d5b343c61dcf1479642caa9f3a424683cf1`,
   verificado antes do uso; bate com a spec: 664 bytes, 156 instruções,
   `bounded_flow_only`): método MoveNext, `method_definition_index`
   28933, token `0x06007106`, rid 28934, slot 4, flags 481,
   `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, vaddr igual ao início da janela de inspeção,
   `body_status: UNKNOWN_not_recovered_by_inventory` (ressalva de
   leitura do inventário, ver Divergências). Janela de inspeção até o
   próximo início de metadados, `capped: false`,
   `complete_body_proven: false`, `semantic_completion: false`,
   `can_accept_machine: false`.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013e3.bin`
   (664 bytes, SHA `708836c388bf8f5baa62b47e7ca4a046535bbd5adad103964b47d436989d82d8`,
   verificado contra `inspection.sha256` antes de desmontar). Desmontado
   com capstone 5.0.7 (ARM64 little-endian): 166 instruções lineares,
   das quais 156 são as alcançáveis do censo. Contagem estrita conferida
   por programa: 13 taken, 1 RET (nunca contado como taken), 33 BL,
   0 BLR. Todos os 13 sítios taken conferem com instruções reais de
   desvio no capstone, e os 33 sítios/alvos BL conferem com a lista
   `calls` do censo. As 10 instruções lineares fora do conjunto
   alcançável decodificam como `b` para o início do caminho de exceção
   e nenhum arco do censo as atinge (ver U6). O último BL da janela cai
   fora dela, no `exclusive_stop` (ver listagem).
3. **Chamadas resolvidas vs. não resolvidas** — 9 de 33 BL têm
   `metadata_targets`: `UnityEngine.Object.op_Equality`,
   `UnityEngine.Object.DontDestroyOnLoad`,
   `RTAPanelUIHandler.ResetWorldAsync_Internal`,
   `RTAPanelUIHandler.ShowPanel_Internal`, `Task.GetAwaiter`,
   `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncVoidMethodBuilder.SetResult`,
   `AsyncVoidMethodBuilder.SetException`. Delta `file_offset`:
   0x4000 em 9/9 (medido a partir dos `metadata_targets` do próprio
   filho). Os outros 24 BL não têm alvo de metadados e não foram
   nomeados — entre eles dois alvos numa faixa de endereços diferente
   (0x25xxxxxx) que produzem o objeto de persistência de cena. O
   `file_offset` de MoveNext é o vaddr menos 0x4000, e os
   `file_offset`s dos 24 BL sem metadados usam o mesmo delta do próprio
   filho, marcados como derivados (não fixados por metadados) no
   `result.json`.
4. **Fluxo observado (só o que os bytes mostram)** — prólogo com seis
   guardas de inicialização estática; despacho de estado no campo em
   offset 0x0 (`cbz` para o caminho de retomada quando o estado é 0);
   caminho de entrada: checa se a instância ligada ao painel é nula
   (`op_Equality` com null); se não é nula, pula o await e vai direto
   a `ShowPanel_Internal`; se é nula, chama `ResetWorldAsync_Internal`
   e aguarda a `Task` (um único `await`: GetAwaiter / get_IsCompleted /
   GetResult); depois do await, duas chamadas não identificadas
   produzem um valor, que é gravado num campo (offset 8 do objeto
   ligado ao campo estático) e marcado `DontDestroyOnLoad`; então
   chama `ShowPanel_Internal`; escritas de estado 0 (suspensão), -1
   (retomada), -2 (conclusão); epílogo único com um só RET; caminho de
   exceção com SetException ou cauda de re-lançamento. Os offsets de
   campo do `.cs` (0x0 estado, 0x8 builder, 0x28 awaiter) batem com o
   endereçamento nos bytes. O struct não tem campo `<>4__this` (método
   estático) — e nenhum é carregado. Nenhuma tabela de estados
   semântica foi construída: 24 alvos e os produtores do objeto são
   desconhecidos.
5. **`.cs` do dono — EXISTE e foi lido** — mesmo arquivo já lido para
   os filhos 020013e1 e 020013e2 (`RTAPanelUIHandler.cs`, 3.552 bytes,
   117 linhas, SHA `32bc7a757380dc9089dc718bbaf439f3d75e0f883c86d54d2049d037e97afb0a`,
   SHA re-conferido nesta rodada): namespace `PWC.QA.RTA`; struct
   `[CompilerGenerated]` `<ShowPanel>d__19 : IAsyncStateMachine`
   (linhas 35–46) com campos `<>1__state` (int, 0x0), `<>t__builder`
   (AsyncVoidMethodBuilder, 0x8), `<>u__1` (TaskAwaiter, 0x28);
   `MoveNext()` vazio (linha 41); `SetStateMachine` com
   `[DebuggerHidden]` e vazio (linha 44); `ShowPanel()` público e
   estático, com `[AsyncStateMachine]` (linhas 101–102), corpo vazio
   no Cpp2IL; **nenhuma menção a `StartCoroutine`** (0 ocorrências) —
   é async void, não coroutine; **nenhum chamador de `ShowPanel`
   visível no arquivo**.
6. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`
   (SHA `c1c36dfa…`, igual à base verificada pelo coordenador): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.

## Listagem de desassembly (capstone 5.0.7, base no início da janela)

```
0x22006b4 stp x22, x21, [sp, #0x10]
0x22006b8 stp x20, x19, [sp, #0x20]
0x22006bc adrp x20, #0x44fd000
0x22006c0 ldrb w8, [x20, #0x5cd]
0x22006c4 mov x19, x0
0x22006c8 tbnz w8, #0, #0x220071c
0x22006cc adrp x0, #0x41d3000
0x22006d0 ldr x0, [x0, #0xaf8]
0x22006d4 bl #0x1b886e8
0x22006d8 adrp x0, #0x41d3000
0x22006dc ldr x0, [x0, #0xb00]
0x22006e0 bl #0x1b886e8
0x22006e4 adrp x0, #0x41ac000
0x22006e8 ldr x0, [x0, #0xbb8]
0x22006ec bl #0x1b886e8
0x22006f0 adrp x0, #0x41d3000
0x22006f4 ldr x0, [x0, #0xa70]
0x22006f8 bl #0x1b886e8
0x22006fc adrp x0, #0x41d3000
0x2200700 ldr x0, [x0, #0xb08]
0x2200704 bl #0x1b886e8
0x2200708 adrp x0, #0x41d3000
0x220070c ldr x0, [x0, #0xb10]
0x2200710 bl #0x1b886e8
0x2200714 mov w8, #1
0x2200718 strb w8, [x20, #0x5cd]
0x220071c str xzr, [sp, #8]
0x2200720 adrp x21, #0x41d3000
0x2200724 adrp x22, #0x41ac000
0x2200728 ldr w8, [x19]
0x220072c ldr x21, [x21, #0xa70]
0x2200730 ldr x22, [x22, #0xbb8]
0x2200734 cbz w8, #0x22007c4
0x2200738 ldr x8, [x21]
0x220073c ldr x0, [x22]
0x2200740 ldr x8, [x8, #0xb8]
0x2200744 ldr w9, [x0, #0xe0]
0x2200748 ldr x20, [x8]
0x220074c cbnz w9, #0x2200754
0x2200750 bl #0x1b8885c
0x2200754 mov x0, x20
0x2200758 mov x1, xzr
0x220075c mov x2, xzr
0x2200760 bl #0x3ccb8d8
0x2200764 tbz w0, #0, #0x2200850
0x2200768 bl #0x21ffe9c
0x220076c cbz x0, #0x220088c
0x2200770 mov x1, xzr
0x2200774 bl #0x33cbf2c
0x2200778 str x0, [sp, #8]
0x220077c add x0, sp, #8
0x2200780 mov x1, xzr
0x2200784 bl #0x3283b04
0x2200788 tbnz w0, #0, #0x22007d8
0x220078c str wzr, [x19]
0x2200790 ldr x8, [sp, #8]
0x2200794 mov x0, x19
0x2200798 str x8, [x0, #0x28]!
0x220079c mov x1, xzr
0x22007a0 bl #0x1b88694
0x22007a4 adrp x8, #0x41d3000
0x22007a8 ldr x8, [x8, #0xaf8]
0x22007ac add x0, x19, #8
0x22007b0 ldr x3, [x8]
0x22007b4 add x1, sp, #8
0x22007b8 mov x2, x19
0x22007bc bl #0x24e2280
0x22007c0 b #0x2200878
0x22007c4 ldr x8, [x19, #0x28]
0x22007c8 mov w9, #-1
0x22007cc str x8, [sp, #8]
0x22007d0 str xzr, [x19, #0x28]
0x22007d4 str w9, [x19]
0x22007d8 add x0, sp, #8
0x22007dc mov x1, xzr
0x22007e0 bl #0x3283bd0
0x22007e4 adrp x8, #0x41d3000
0x22007e8 adrp x9, #0x41d3000
0x22007ec ldr x8, [x8, #0xb10]
0x22007f0 ldr x9, [x9, #0xb08]
0x22007f4 ldr x0, [x8]
0x22007f8 ldr x1, [x9]
0x22007fc bl #0x25d6298
0x2200800 mov x20, x0
0x2200804 ldr x0, [x22]
0x2200808 ldr w8, [x0, #0xe0]
0x220080c cbnz w8, #0x2200814
0x2200810 bl #0x1b8885c
0x2200814 adrp x8, #0x41d3000
0x2200818 ldr x8, [x8, #0xb00]
0x220081c ldr x1, [x8]
0x2200820 mov x0, x20
0x2200824 bl #0x25bb278
0x2200828 mov x1, x0
0x220082c ldr x8, [x21]
0x2200830 ldr x0, [x8, #0xb8]
0x2200834 str x1, [x0, #8]!
0x2200838 bl #0x1b88694
0x220083c ldr x8, [x21]
0x2200840 ldr x8, [x8, #0xb8]
0x2200844 ldr x0, [x8, #8]
0x2200848 mov x1, xzr
0x220084c bl #0x3ccf280
0x2200850 ldr x8, [x21]
0x2200854 ldr x8, [x8, #0xb8]
0x2200858 ldr x0, [x8]
0x220085c cbz x0, #0x2200888
0x2200860 bl #0x21ffd1c
0x2200864 mov w8, #-2
0x2200868 str w8, [x19], #8
0x220086c mov x0, x19
0x2200870 mov x1, xzr
0x2200874 bl #0x3284328
0x2200878 ldp x20, x19, [sp, #0x20]
0x220087c ldp x22, x21, [sp, #0x10]
0x2200880 ldr x30, [sp], #0x30
0x2200884 ret 
0x2200888 bl #0x1b88980
0x220088c bl #0x1b88980
0x2200890 b #0x22008bc
0x2200894 b #0x22008bc
0x2200898 b #0x22008bc
0x220089c b #0x22008bc
0x22008a0 b #0x22008bc
0x22008a4 b #0x22008bc
0x22008a8 b #0x22008bc
0x22008ac b #0x22008bc
0x22008b0 b #0x22008bc
0x22008b4 b #0x22008bc
0x22008b8 b #0x22008bc
0x22008bc mov x20, x0
0x22008c0 cmp w1, #1
0x22008c4 b.ne #0x220093c
0x22008c8 mov x0, x20
0x22008cc bl #0x3f939e0
0x22008d0 mov x20, x0
0x22008d4 adrp x0, #0x41ae000
0x22008d8 ldr x0, [x0, #0xd8]
0x22008dc bl #0x1b886fc
0x22008e0 ldr x8, [x20]
0x22008e4 ldr x1, [x8]
0x22008e8 bl #0x1b88dac
0x22008ec tbz w0, #0, #0x2200914
0x22008f0 ldr x20, [x20]
0x22008f4 bl #0x3f939f0
0x22008f8 mov w8, #-2
0x22008fc str w8, [x19], #8
0x2200900 mov x0, x19
0x2200904 mov x1, x20
0x2200908 mov x2, xzr
0x220090c bl #0x3284498
0x2200910 b #0x2200878
0x2200914 mov w0, #8
0x2200918 bl #0x3f93aa0
0x220091c ldr x8, [x20]
0x2200920 str x8, [x0]
0x2200924 adrp x1, #0x3f99000
0x2200928 add x1, x1, #0xd88
0x220092c mov x2, xzr
0x2200930 bl #0x3f93ab0
0x2200934 mov x20, x0
0x2200938 bl #0x3f939f0
0x220093c mov x0, x20
0x2200940 bl #0x1c4d150
0x2200944 bl #0x1914dc0
```

## A checagem central, item a item

- **(a) Callees alcançam código de jogo? — SIM, por via transitória
  provada, e possivelmente direta.** Transitório: a máquina aguarda
  `ResetWorldAsync_Internal`, que o registro irmão 020013e2 prova
  chamar `PazuCore.WindowManager` (código de jogo). Direto: 24/33
  alvos sem nome, incluindo os dois produtores do objeto de
  persistência de cena. Sem `metadata_methods.jsonl` o conjunto
  completo continua desconhecido. A checagem responde CONTRA a
  exclusão.
- **(b) Acionada por código de jogo ou só pelo harness de QA? — PARCIAL.**
  `ShowPanel()` é pública e estática no handler do painel de QA;
  nenhum chamador aparece no arquivo do dono. O acionamento não está
  estabelecido; ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? — SIM, em
  parte.** A máquina escreve estado compartilhado de cena (grava um
  objeto num campo e o marca `DontDestroyOnLoad`), mas o tipo e a
  identidade do objeto e de seus produtores são desconhecidos; ver U2.
- **(d) O motivo de exclusão bate com bytes + `.cs`? — NÃO.** O motivo
  registrado pressupõe escopo só-QA; os bytes mostram alcance
  transitório a código de jogo e persistência de cena por objeto não
  identificado. A exclusão está revista e **não se sustenta como
  registrada**; precisa de re-decisão de escopo.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, 156 instr., 33 calls) | `out/recon/t026-flow-census/020013e3.json` | `035a9e81…` |
| Bytes da janela + desassembly capstone | `out/recon/t026-flow-census/020013e3.bin` | `708836c3…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `.../RTA/RTAPanelUIHandler.cs` | `32bc7a75…` |
| `ResetWorldAsync_Internal` chama `PazuCore.WindowManager` | `batch-22/020013e2/result.json` (deste lote) | — |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 22 | `batch-20-24/specs_batch-22.json` | (entrada do filho) |
| Base HEAD/revisão; .so presente em `il2cpp_in/` | `batch-20-24/BASE_NOTE.md` | — |

SHAs dos inputs externos: `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`, 200; 404 no caminho antigo `out/recon/il2cpp/`),
`global-metadata.dat` `1ea14cf5…` (404, confirmado),
`metadata_methods.jsonl` `7d6a73ce…` (404, confirmado).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade de 24 dos 33 alvos BL. Resolve com
  `metadata_methods.jsonl`.
- **U2** — o que as chamadas em 0x25xxxxxx produzem (que objeto é
  persistido, de onde vêm os argumentos de campo estático, o que o
  campo em offset 8 guarda). Resolve com `metadata_methods.jsonl` +
  `global-metadata.dat`.
- **U3** — prova de acionamento: `ShowPanel()` pública e estática, sem
  chamador visível no arquivo do dono. Resolve com resolução de
  call-sites.
- **U4 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U5** — comportamento completo de lifecycle (ramo de null-check,
  término/erro/cancelamento além dos ramos observados,
  SetStateMachine). Resolve com U1/U2 + janelas irmãs.
- **U6** — dez `b` idênticos inalcançáveis entre as entradas de
  `throw` e o caminho de exceção (padding ou artefato; inalcançáveis
  de qualquer forma).
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar este filho

1. Re-decisão de escopo pelo coordenador/revisor: o alcance a
   `PazuCore.WindowManager` (via o await) e a persistência de cena
   (`DontDestroyOnLoad`) pertencem ao escopo exigido ou a uma exclusão
   justificada nova? O registro de exclusão atual não pode ser aceito
   como está.
2. `metadata_methods.jsonl` (404 no main) para nomear os 24 alvos BL,
   em especial os dois produtores do objeto.
3. `global-metadata.dat` (404 no main) para os campos estáticos, o
   campo em offset 8 e tipos declarantes.
4. Censo/desassembly de `ShowPanel_Internal` (o que mostrar o painel
   faz).
5. Reconciliação/aceite de T024 e T025 (e exame de T022/T023).
6. Revisão independente deste registro parcial antes de qualquer done.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz "404 on main"
   em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é de fato 404,
   mas o `.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so`
   (200 no main, commit d59ef7f3, SHA `b63661fa…`, conforme BASE_NOTE).
   Não muda o veredito: o `.so` sozinho não nomeia alvos BL nem os
   produtores do objeto (isso exige os dois arquivos de metadados,
   ambos 404). O `.so` não foi baixado nesta rodada (sem jump table
   neste filho) e não foi usado.
2. **Ressalva de leitura do censo (não uma contradição)**:
   `method.body_status` é `UNKNOWN_not_recovered_by_inventory` embora
   o vaddr exista e a janela desmonte. O campo descreve o estado de
   recuperação do inventário, não a existência de bytes; a janela
   existe, é fixada por SHA e foi desmontada aqui de forma independente.
3. **DIVERGÊNCIA SUBSTANTIVA — exclusão registrada vs. bytes**: a
   máquina aguarda `ResetWorldAsync_Internal`, que o registro irmão
   020013e2 prova chamar `PazuCore.WindowManager` (código de jogo);
   e a própria máquina dá persistência de cena a um objeto produzido
   por chamadas não identificadas. É por isso que o veredito é partial
   com re-decisão de escopo exigida, e não um aceite do registro de
   exclusão.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro revê a exclusão
  (parcial), não certifica lifecycle. O elo transitório com
  `PazuCore.WindowManager` combina o censo deste filho (método
  aguardado identificado) com o registro irmão 020013e2 (chamadas
  daquele método medidas); está marcado como inferência entre
  registros no `result.json`.
- O `file_offset` de MoveNext e dos 24 BL sem metadados usa o delta
  0x4000 medido nos 9 `metadata_targets` **do próprio filho**; os 24
  estão marcados como derivados, não fixados por metadados, no
  `result.json`.
- O arquivo `RTAPanelUIHandler.cs` serve também aos filhos 020013e1 e
  020013e2 deste lote (mesmo SHA); cada registro cita só a sua máquina.
