# Notas — T026/STATE_MACHINE/020013e2 (filho 4/5 do lote 22)

Máquina: `<ResetWorldAsync_Internal>d__21`, typedef 5088, token
`0x020013e2`, dono `PWC.QA.RTA.RTAPanelUIHandler`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — e o mais forte do lote: a exclusão NÃO SE SUSTENTA
como registrada.** Diferente dos irmãos, este filho tem evidência
positiva contra a exclusão: o MoveNext desmontado chama diretamente
`PazuCore.WindowManager.ShowClickBlocker` e `HideClickBlocker` (código
de jogo, fora de QA/lobby/automation) e aguarda
`PWC.QA.RTA.RTAGameUtils.ResetWorld`, cujo interior não foi examinado.
Além disso, 27 dos 39 alvos BL seguem sem identificação
(`metadata_methods.jsonl` 404 no main). O filho segue pending e precisa
de re-decisão de escopo — não de aceite do registro de exclusão.
Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013e2.json` (44.196 bytes,
   SHA `6515f836d11cdd2b51bc3b0916b5964bd28a19e37e2a0db97a08cf1d3c1c1097`,
   verificado antes do uso; bate com a spec: 776 bytes, 183 instruções,
   `bounded_flow_only`): método MoveNext, `method_definition_index`
   28931, token `0x06007104`, rid 28932, slot 4, flags 481,
   `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, vaddr igual ao início da janela de inspeção,
   `body_status: UNKNOWN_not_recovered_by_inventory` (ressalva de
   leitura do inventário, ver Divergências). Janela de inspeção até o
   próximo início de metadados, `capped: false`,
   `complete_body_proven: false`, `semantic_completion: false`,
   `can_accept_machine: false`. Ressalva: a lista `calls` do censo não
   está ordenada por sítio (15 entradas do meio da janela aparecem
   depois do último BL); ordenação apenas — as 39 entradas foram
   conferidas uma a uma contra o capstone.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013e2.bin`
   (776 bytes, SHA `549624593f5dd926cee1617c2f7644970d5da3c6dd4a93b6b4f119c743ae0ce8`,
   verificado contra `inspection.sha256` antes de desmontar). Desmontado
   com capstone 5.0.7 (ARM64 little-endian): 194 instruções lineares,
   das quais 183 são as alcançáveis do censo. Contagem estrita conferida
   por programa: 22 taken, 1 RET (nunca contado como taken), 39 BL,
   0 BLR. Todos os 22 sítios taken conferem com instruções reais de
   desvio no capstone, e os 39 sítios/alvos BL conferem com a lista
   `calls` do censo. As 11 instruções lineares fora do conjunto
   alcançável decodificam como `b` para o início do caminho de exceção
   e nenhum arco do censo as atinge (ver U6). O último BL da janela cai
   fora dela, no `exclusive_stop` (ver listagem).
3. **Chamadas resolvidas vs. não resolvidas** — 12 de 39 BL têm
   `metadata_targets`: `PazuCore.WindowManager.ShowClickBlocker`,
   `PazuCore.WindowManager.HideClickBlocker`,
   `PWC.QA.RTA.RTAGameUtils.ResetWorld`, `PWC.QA.RTA.RTAManager.Init`,
   `Task.GetAwaiter` (2x), `TaskAwaiter.get_IsCompleted` (2x),
   `TaskAwaiter.GetResult` (2x),
   `AsyncTaskMethodBuilder.SetResult`,
   `AsyncTaskMethodBuilder.SetException`. Delta `file_offset`:
   0x4000 em 12/12 (medido a partir dos `metadata_targets` do próprio
   filho). Os outros 27 BL não têm alvo de metadados e não foram
   nomeados. O `file_offset` de MoveNext é o vaddr menos 0x4000, e os
   `file_offset`s dos 27 BL sem metadados usam o mesmo delta do próprio
   filho, marcados como derivados (não fixados por metadados) no
   `result.json`.
4. **Fluxo observado (só o que os bytes mostram)** — prólogo com quatro
   guardas de inicialização estática; despacho de estado com DOIS
   valores de retomada (estado 0 -> primeiro `GetResult`; estado 1 ->
   segundo `GetResult`; qualquer outro valor -> entrada); caminho de
   entrada: carrega a instância do WindowManager de um campo estático
   por duas indireções, chama `ShowClickBlocker` (argumento float
   0.0), chama `RTAGameUtils.ResetWorld` e aguarda a `Task` (primeiro
   `await`); depois chama `RTAManager.Init` e aguarda a `Task`
   (segundo `await`); na conclusão chama `HideClickBlocker` e
   `AsyncTaskMethodBuilder.SetResult`. Escritas de estado 0 (suspensão
   do primeiro await), 1 (suspensão do segundo await), -1 (retomada),
   -2 (conclusão); epílogo único com um só RET; caminho de exceção
   com SetException ou cauda de re-lançamento. Os offsets de campo do
   `.cs` (0x0 estado, 0x8 builder, 0x20 awaiter) batem com o
   endereçamento nos bytes. O struct não tem campo `<>4__this` (método
   estático) — e nenhum é carregado: a instância do WindowManager vem
   de campo estático. Nenhuma tabela de estados semântica foi
   construída: 27 alvos e o interior dos dois métodos aguardados são
   desconhecidos.
5. **`.cs` do dono — EXISTE e foi lido** — mesmo arquivo já lido para o
   filho 020013e1 (`RTAPanelUIHandler.cs`, 3.552 bytes, 117 linhas, SHA
   `32bc7a757380dc9089dc718bbaf439f3d75e0f883c86d54d2049d037e97afb0a`,
   SHA re-conferido nesta rodada): namespace `PWC.QA.RTA`; struct
   `[CompilerGenerated]` `<ResetWorldAsync_Internal>d__21 :
   IAsyncStateMachine` (linhas 21–32) com campos `<>1__state` (int,
   0x0), `<>t__builder` (AsyncTaskMethodBuilder, 0x8), `<>u__1`
   (TaskAwaiter, 0x20); `MoveNext()` vazio (linha 27); `SetStateMachine`
   com `[DebuggerHidden]` e vazio (linha 30);
   `ResetWorldAsync_Internal()` privado e estático, com
   `[AsyncStateMachine]` (linhas 88–89), corpo vazio no Cpp2IL;
   **nenhuma menção a `StartCoroutine`** (0 ocorrências) — é método
   async que devolve `Task`, não coroutine. O chamador deste método
   não aparece no arquivo do dono; ele é o filho irmão 020013e1
   (`ResetWorld` aguarda este método — estabelecido pelo censo +
   desassembly daquele filho, neste mesmo lote).
6. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`
   (SHA `c1c36dfa…`, igual à base verificada pelo coordenador): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.

## Listagem de desassembly (capstone 5.0.7, base no início da janela)

```
0x2200344 stp x30, x21, [sp, #0x10]
0x2200348 stp x20, x19, [sp, #0x20]
0x220034c adrp x20, #0x44fd000
0x2200350 ldrb w8, [x20, #0x5cb]
0x2200354 mov x19, x0
0x2200358 tbnz w8, #0, #0x2200394
0x220035c adrp x0, #0x41d3000
0x2200360 ldr x0, [x0, #0xae8]
0x2200364 bl #0x1b886e8
0x2200368 adrp x0, #0x41ca000
0x220036c ldr x0, [x0, #0xce0]
0x2200370 bl #0x1b886e8
0x2200374 adrp x0, #0x41d3000
0x2200378 ldr x0, [x0, #0xaf0]
0x220037c bl #0x1b886e8
0x2200380 adrp x0, #0x41ae000
0x2200384 ldr x0, [x0, #0x720]
0x2200388 bl #0x1b886e8
0x220038c mov w8, #1
0x2200390 strb w8, [x20, #0x5cb]
0x2200394 str xzr, [sp, #8]
0x2200398 adrp x21, #0x41ae000
0x220039c adrp x20, #0x41ca000
0x22003a0 ldr w8, [x19]
0x22003a4 ldr x21, [x21, #0x720]
0x22003a8 ldr x20, [x20, #0xce0]
0x22003ac cbz w8, #0x22003d0
0x22003b0 cmp w8, #1
0x22003b4 b.ne #0x22003e8
0x22003b8 ldr x8, [x19, #0x20]
0x22003bc mov w9, #-1
0x22003c0 str x8, [sp, #8]
0x22003c4 str xzr, [x19, #0x20]
0x22003c8 str w9, [x19]
0x22003cc b #0x2200478
0x22003d0 ldr x8, [x19, #0x20]
0x22003d4 mov w9, #-1
0x22003d8 str x8, [sp, #8]
0x22003dc str xzr, [x19, #0x20]
0x22003e0 str w9, [x19]
0x22003e4 b #0x2200444
0x22003e8 ldr x8, [x21]
0x22003ec ldr x8, [x8, #0xb8]
0x22003f0 ldr x0, [x8]
0x22003f4 cbz x0, #0x220056c
0x22003f8 fmov s0, wzr
0x22003fc mov x1, xzr
0x2200400 bl #0x1cb12dc
0x2200404 adrp x8, #0x41d3000
0x2200408 ldr x8, [x8, #0xaf0]
0x220040c ldr x0, [x8]
0x2200410 ldr w8, [x0, #0xe0]
0x2200414 cbnz w8, #0x220041c
0x2200418 bl #0x1b8885c
0x220041c mov x0, xzr
0x2200420 bl #0x2228fb8
0x2200424 cbz x0, #0x2200570
0x2200428 mov x1, xzr
0x220042c bl #0x33cbf2c
0x2200430 str x0, [sp, #8]
0x2200434 add x0, sp, #8
0x2200438 mov x1, xzr
0x220043c bl #0x3283b04
0x2200440 tbz w0, #0, #0x2200510
0x2200444 add x0, sp, #8
0x2200448 mov x1, xzr
0x220044c bl #0x3283bd0
0x2200450 mov x0, xzr
0x2200454 bl #0x2221e48
0x2200458 cbz x0, #0x2200568
0x220045c mov x1, xzr
0x2200460 bl #0x33cbf2c
0x2200464 str x0, [sp, #8]
0x2200468 add x0, sp, #8
0x220046c mov x1, xzr
0x2200470 bl #0x3283b04
0x2200474 tbz w0, #0, #0x22004c4
0x2200478 add x0, sp, #8
0x220047c mov x1, xzr
0x2200480 bl #0x3283bd0
0x2200484 ldr x8, [x21]
0x2200488 ldr x8, [x8, #0xb8]
0x220048c ldr x0, [x8]
0x2200490 cbz x0, #0x2200564
0x2200494 mov x1, xzr
0x2200498 bl #0x1cb12f8
0x220049c mov w8, #-2
0x22004a0 str w8, [x19], #8
0x22004a4 ldr x0, [x20]
0x22004a8 ldr w8, [x0, #0xe0]
0x22004ac cbnz w8, #0x22004b4
0x22004b0 bl #0x1b8885c
0x22004b4 mov x0, x19
0x22004b8 mov x1, xzr
0x22004bc bl #0x32849c0
0x22004c0 b #0x2200554
0x22004c4 mov w8, #1
0x22004c8 str w8, [x19]
0x22004cc ldr x8, [sp, #8]
0x22004d0 mov x0, x19
0x22004d4 str x8, [x0, #0x20]!
0x22004d8 mov x1, xzr
0x22004dc bl #0x1b88694
0x22004e0 ldr x0, [x20]
0x22004e4 ldr w8, [x0, #0xe0]
0x22004e8 cbnz w8, #0x22004f0
0x22004ec bl #0x1b8885c
0x22004f0 adrp x8, #0x41d3000
0x22004f4 ldr x8, [x8, #0xae8]
0x22004f8 add x0, x19, #8
0x22004fc ldr x3, [x8]
0x2200500 add x1, sp, #8
0x2200504 mov x2, x19
0x2200508 bl #0x24d13bc
0x220050c b #0x2200554
0x2200510 str wzr, [x19]
0x2200514 ldr x8, [sp, #8]
0x2200518 mov x0, x19
0x220051c str x8, [x0, #0x20]!
0x2200520 mov x1, xzr
0x2200524 bl #0x1b88694
0x2200528 ldr x0, [x20]
0x220052c ldr w8, [x0, #0xe0]
0x2200530 cbnz w8, #0x2200538
0x2200534 bl #0x1b8885c
0x2200538 adrp x8, #0x41d3000
0x220053c ldr x8, [x8, #0xae8]
0x2200540 add x0, x19, #8
0x2200544 ldr x3, [x8]
0x2200548 add x1, sp, #8
0x220054c mov x2, x19
0x2200550 bl #0x24d13bc
0x2200554 ldp x20, x19, [sp, #0x20]
0x2200558 ldp x30, x21, [sp, #0x10]
0x220055c add sp, sp, #0x30
0x2200560 ret 
0x2200564 bl #0x1b88980
0x2200568 bl #0x1b88980
0x220056c bl #0x1b88980
0x2200570 bl #0x1b88980
0x2200574 b #0x22005a4
0x2200578 b #0x22005a4
0x220057c b #0x22005a4
0x2200580 b #0x22005a4
0x2200584 b #0x22005a4
0x2200588 b #0x22005a4
0x220058c b #0x22005a4
0x2200590 b #0x22005a4
0x2200594 b #0x22005a4
0x2200598 b #0x22005a4
0x220059c b #0x22005a4
0x22005a0 b #0x22005a4
0x22005a4 mov x20, x0
0x22005a8 cmp w1, #1
0x22005ac b.ne #0x220063c
0x22005b0 mov x0, x20
0x22005b4 bl #0x3f939e0
0x22005b8 mov x20, x0
0x22005bc adrp x0, #0x41ae000
0x22005c0 ldr x0, [x0, #0xd8]
0x22005c4 bl #0x1b886fc
0x22005c8 ldr x8, [x20]
0x22005cc ldr x1, [x8]
0x22005d0 bl #0x1b88dac
0x22005d4 tbz w0, #0, #0x2200614
0x22005d8 ldr x20, [x20]
0x22005dc bl #0x3f939f0
0x22005e0 mov w8, #-2
0x22005e4 str w8, [x19], #8
0x22005e8 adrp x0, #0x41ca000
0x22005ec ldr x0, [x0, #0xce0]
0x22005f0 bl #0x1b886fc
0x22005f4 ldr w8, [x0, #0xe0]
0x22005f8 cbnz w8, #0x2200600
0x22005fc bl #0x1b8885c
0x2200600 mov x0, x19
0x2200604 mov x1, x20
0x2200608 mov x2, xzr
0x220060c bl #0x3284a64
0x2200610 b #0x2200554
0x2200614 mov w0, #8
0x2200618 bl #0x3f93aa0
0x220061c ldr x8, [x20]
0x2200620 str x8, [x0]
0x2200624 adrp x1, #0x3f99000
0x2200628 add x1, x1, #0xd88
0x220062c mov x2, xzr
0x2200630 bl #0x3f93ab0
0x2200634 mov x20, x0
0x2200638 bl #0x3f939f0
0x220063c mov x0, x20
0x2200640 bl #0x1c4d150
0x2200644 bl #0x1914dc0
```

## A checagem central, item a item

- **(a) Callees alcançam código de jogo? — SIM, PROVADO.** 12/39
  resolvidos, e dois deles são código de jogo:
  `PazuCore.WindowManager.ShowClickBlocker` e `HideClickBlocker`.
  `PazuCore` está fora de QA/lobby/automation. A checagem responde
  CONTRA a exclusão. Os outros 27 alvos seguem sem nome (ver U1),
  então o conjunto completo de dependências continua desconhecido.
- **(b) Acionada por código de jogo ou só pelo harness de QA? — PARCIAL.**
  O acionamento é o filho irmão 020013e1 (`ResetWorld`, painel de QA,
  aguarda este método). Nenhum outro chamador visível. O acionamento
  é QA; a implementação não é só QA.
- **(c) Tipos/campos compartilhados com sistemas de jogo? — SIM.**
  A máquina aciona diretamente uma instância de
  `PazuCore.WindowManager` (UI do jogo, overlay de bloqueio de
  clique) e aguarda trabalho de `RTAGameUtils` (utilitário de jogo do
  QA). Compartilhamento com sistemas de jogo é fato medido, não
  hipótese; ver U2/U3 para o que falta detalhar.
- **(d) O motivo de exclusão bate com bytes + `.cs`? — NÃO.** O motivo
  registrado pressupõe escopo só-QA; os bytes mostram chamadas diretas
  a código de jogo. A exclusão está revista e **não se sustenta como
  registrada**; precisa de re-decisão de escopo.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, 183 instr., 39 calls) | `out/recon/t026-flow-census/020013e2.json` | `6515f836…` |
| Bytes da janela + desassembly capstone | `out/recon/t026-flow-census/020013e2.bin` | `54962459…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `.../RTA/RTAPanelUIHandler.cs` | `32bc7a75…` |
| Acionador é o irmão 020013e1 | `batch-22/020013e1/result.json` (deste lote) | — |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 22 | `batch-20-24/specs_batch-22.json` | (entrada do filho) |
| Base HEAD/revisão; .so presente em `il2cpp_in/` | `batch-20-24/BASE_NOTE.md` | — |

SHAs dos inputs externos: `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`, 200; 404 no caminho antigo `out/recon/il2cpp/`),
`global-metadata.dat` `1ea14cf5…` (404, confirmado),
`metadata_methods.jsonl` `7d6a73ce…` (404, confirmado).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade de 27 dos 39 alvos BL. Resolve com
  `metadata_methods.jsonl`. (Não muda o sentido de (a) — que já está
  respondido contra a exclusão — mas o conjunto completo de
  dependências continua desconhecido.)
- **U2** — o que `RTAGameUtils.ResetWorld` e `RTAManager.Init` fazem
  por dentro (o que o reset/inicialização tocam no mundo). Resolve
  com censo/desassembly desses dois métodos.
- **U3** — qual instância de WindowManager, o que é o overlay de
  bloqueio de clique, o que significa o argumento 0.0, e o que acontece
  com o overlay nos caminhos de erro (o `HideClickBlocker` só aparece
  no caminho de sucesso — observado, não interpretado). Resolve com
  `global-metadata.dat` + registros do WindowManager.
- **U4 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U5** — comportamento completo de lifecycle (dois awaits, estados
  0/1/-1/-2, término/erro/cancelamento além dos ramos observados,
  SetStateMachine). Resolve com U1/U2/U3 + janelas irmãs.
- **U6** — onze `b` idênticos inalcançáveis entre as entradas de
  `throw` e o caminho de exceção (padding ou artefato; inalcançáveis
  de qualquer forma).
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar este filho

1. Re-decisão de escopo pelo coordenador/revisor: o comportamento de
   click-blocker (`PazuCore.WindowManager`) e `RTAGameUtils.ResetWorld`
   pertencem ao escopo exigido ou a uma exclusão justificada nova?
   O registro de exclusão atual não pode ser aceito como está.
2. `metadata_methods.jsonl` (404 no main) para nomear os 27 alvos BL.
3. `global-metadata.dat` (404 no main) para a instância do
   WindowManager e tipos declarantes.
4. Censo/desassembly de `RTAGameUtils.ResetWorld` e `RTAManager.Init`.
5. Reconciliação/aceite de T024 e T025 (e exame de T022/T023).
6. Revisão independente deste registro parcial antes de qualquer done.
7. Ligação com o registro do irmão 020013e1: o U2 dele ("o que
   `ResetWorldAsync_Internal` faz") está respondido em substância por
   este registro (ShowClickBlocker -> await ResetWorld -> await Init
   -> HideClickBlocker). O arquivo do irmão NÃO foi modificado; a
   ligação cabe ao revisor/coordenador.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz "404 on main"
   em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é de fato 404,
   mas o `.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so`
   (200 no main, commit d59ef7f3, SHA `b63661fa…`, conforme BASE_NOTE).
   Não muda o veredito: o `.so` sozinho não nomeia alvos BL nem o
   interior de `RTAGameUtils.ResetWorld`/`RTAManager.Init` (isso exige
   os dois arquivos de metadados, ambos 404). O `.so` não foi baixado
   nesta rodada (sem jump table neste filho) e não foi usado.
2. **Ressalva de leitura do censo (não uma contradição)**:
   `method.body_status` é `UNKNOWN_not_recovered_by_inventory` embora
   o vaddr exista e a janela desmonte. O campo descreve o estado de
   recuperação do inventário, não a existência de bytes; a janela
   existe, é fixada por SHA e foi desmontada aqui de forma independente.
3. **Ordem da lista `calls` do censo**: 15 BL do meio da janela
   aparecem depois do último BL. Só ordenação; as 39 entradas foram
   conferidas por sítio e alvo contra o capstone.
4. **DIVERGÊNCIA SUBSTANTIVA — exclusão registrada vs. bytes**: o motivo
   de exclusão pressupõe escopo só-QA, mas o censo (alvos de metadados)
   e o desassembly independente concordam que a máquina chama
   `PazuCore.WindowManager.ShowClickBlocker` e `HideClickBlocker` —
   código de jogo fora de QA/lobby/automation. É por isso que o
   veredito é partial com re-decisão de escopo exigida, e não um aceite
   do registro de exclusão.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro revê a exclusão
  (parcial), não certifica lifecycle. A evidência contra a exclusão
  (`PazuCore.WindowManager`) é medida — dois alvos de metadados do
  censo + confirmação no desassembly independente — mas o conjunto
  completo de dependências continua desconhecido (U1/U2/U3).
- O `file_offset` de MoveNext e dos 27 BL sem metadados usa o delta
  0x4000 medido nos 12 `metadata_targets` **do próprio filho**; os 27
  estão marcados como derivados, não fixados por metadados, no
  `result.json`.
- O arquivo `RTAPanelUIHandler.cs` serve também aos filhos 020013e1 e
  020013e3 deste lote (mesmo SHA); cada registro cita só a sua máquina.
